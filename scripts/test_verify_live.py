"""Network-free regression checks for publication verification and HTTP 429."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from email.utils import format_datetime
import importlib.util
import io
from pathlib import Path
import threading
import time
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError

spec = importlib.util.spec_from_file_location(
    "verify_live", Path(__file__).with_name("verify-live.py"))
verify = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verify)


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        self.now += seconds


class Response:
    status = 200

    def __init__(self, body):
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self):
        return self.body


class PublicationChecks(unittest.TestCase):
    def test_each_request_permit_is_spaced(self):
        clock = FakeClock()
        pacer = verify.RequestPacer(clock=clock, sleep=clock.sleep)
        granted = []
        for _ in range(8):
            pacer.take()
            granted.append(clock.now)
        self.assertEqual(granted, [i / 4 for i in range(8)])

    def test_parallel_workers_cannot_burst(self):
        pacer = verify.RequestPacer(interval=0.02)
        start = threading.Barrier(6)

        def request():
            start.wait()
            pacer.take()
            return time.monotonic()

        with ThreadPoolExecutor(max_workers=6) as pool:
            timestamps = sorted(pool.map(lambda _: request(), range(6)))
        self.assertGreaterEqual(timestamps[-1] - timestamps[0], 0.095)

    def test_waiting_worker_observes_a_new_shared_cooldown(self):
        clock = FakeClock()
        pacer = verify.RequestPacer(clock=clock, sleep=clock.sleep)
        pacer.take()
        interrupted = False

        def sleep(seconds):
            nonlocal interrupted
            if not interrupted:
                interrupted = True
                pacer.postpone(12)
            clock.sleep(seconds)

        pacer.sleep = sleep
        pacer.take()
        self.assertGreaterEqual(clock.now, 12)

    def test_shorter_cooldown_does_not_release_other_workers(self):
        clock = FakeClock()
        pacer = verify.RequestPacer(clock=clock, sleep=clock.sleep)
        pacer.postpone(40)
        clock.sleep(5)
        pacer.postpone(2)
        pacer.take()
        self.assertGreaterEqual(clock.now, 40)

    def test_retry_after_seconds_date_and_fallback(self):
        self.assertEqual(verify.retry_after({"Retry-After": "1200"}, 0), 1200)
        self.assertEqual(verify.retry_after({"Retry-After": "0"}, 0), 0)
        now = 1_600_000_000
        date = format_datetime(datetime.fromtimestamp(now + 17, timezone.utc),
                               usegmt=True)
        with patch.object(verify.time, "time", return_value=now):
            self.assertEqual(verify.retry_after({"Retry-After": date}, 0), 17)
            obsolete = datetime.fromtimestamp(now + 17, timezone.utc).strftime(
                "%a %b %d %H:%M:%S %Y")
            self.assertEqual(verify.retry_after({"Retry-After": obsolete}, 0), 17)
        for value in (None, "invalid", "-1", "nan", "inf"):
            with self.subTest(value=value):
                headers = {} if value is None else {"Retry-After": value}
                self.assertEqual(verify.retry_after(headers, 1), 120)

    def test_rate_limited_request_is_retried_after_shared_pause(self):
        error = HTTPError("https://example.invalid/", 429, "rate limit",
                          {"Retry-After": "12"}, io.BytesIO())
        pacer = Mock()
        with patch.object(verify, "PACER", pacer), \
             patch.object(verify, "urlopen", side_effect=[error, Response(b"same")]), \
             patch.object(verify.sys, "stderr", io.StringIO()):
            self.assertIsNone(verify.check(("page.html", b"same")))
        self.assertEqual(pacer.take.call_count, 2)
        pacer.postpone.assert_called_once_with(12)
        self.assertTrue(error.fp.closed)

    def test_only_404_confirms_an_excluded_path(self):
        with patch.object(verify, "PACER", Mock()), \
             patch.object(verify.time, "sleep"), \
             patch.object(verify.sys, "stderr", io.StringIO()):
            error = HTTPError("https://example.invalid/", 404, "missing", {}, None)
            with patch.object(verify, "urlopen", side_effect=error):
                self.assertIsNone(verify.check(("source.py", None)))
            errors = [HTTPError("https://example.invalid/", 429, "limited", {}, None)
                      for _ in range(5)]
            with patch.object(verify, "urlopen", side_effect=errors):
                self.assertIn("HTTP 429", verify.check(("source.py", None)))
            with patch.object(verify, "urlopen", return_value=Response(b"leaked")):
                self.assertIn("returned HTTP 200", verify.check(("source.py", None)))

    def test_changed_published_bytes_still_fail(self):
        with patch.object(verify, "PACER", Mock()), \
             patch.object(verify.time, "sleep"), \
             patch.object(verify, "urlopen", return_value=Response(b"different")):
            self.assertIn("differs from the build", verify.check(("page.html", b"same")))


if __name__ == "__main__":
    unittest.main()
