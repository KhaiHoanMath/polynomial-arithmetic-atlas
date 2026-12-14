#!/usr/bin/env python3
# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
"""Compare deployed pages and display assets; check withdrawn export paths."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from threading import Lock
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen
import os
import json
import math
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
BASE = "https://khaihoanmath.github.io/polynomial-arithmetic-atlas/"
REVISION = os.environ.get("GITHUB_SHA", "release-check")
REMOVED = [
    "articles/chern-flow-packets.html",
    "articles/finite-matroid-chern-certificates.html",
    "articles/mixed-content-splitting.html",
    "articles/rectangular-level-interpolation.html",
    "articles/quadratic-character-compensation.html",
    "articles/shifted-prime-transfer.html",
    "scripts/research_hook_schur_flow.py",
    "scripts/research_cubic_period_reconstruction.py",
    "downloads/polynomial_arithmetic_atlas_handbook.pdf",
    "downloads/polynomial_arithmetic_atlas_handbook.tex",
    "handbook.html",
    "downloads/polynomial-atlas-offline.zip",
    "downloads/polynomial-atlas-source.zip",
    "downloads/atlas_references.bib",
    "downloads/atlas_references.json",
    "downloads/atlas_references.csv",
    "downloads/atlas_content.json",
    "downloads/atlas_certificates.py",
    "downloads/review_certificates.py",
    "downloads/polynomial_bibliography.pdf",
    "content/references.json",
    "content/articles/random.json",
    "scripts/build.mjs",
    "author-only/bibliography/atlas_references.bib",
    "named-polynomials/named-polynomial-catalogue.pdf",
    "named-polynomials/named-polynomial-proofs.pdf",
    "named-polynomials/families.csv",
    "named-polynomials/families.json",
    "named-polynomials/contributions.json",
    "named-polynomials/named-polynomial-verification.zip",
    "content/named-updates/2026-12-07/entries.json",
    "content/named-updates/2026-12-07/pade.html",
    "content/named-updates/2026-12-07/sparse.html",
    "content/named-updates/2026-12-07/geometric.html",
    "content/named-updates/2026-12-07/geometric-certificates.json",
    "scripts/named-polynomial-updates.mjs",
    "scripts/check_carlitz_irreducibility.py",
    "scripts/check_carlitz_galois.py",
    "scripts/check_perturbed_carlitz.py",
    "scripts/check_carlitz_middle.py",
    "scripts/check_perturbed_blocks.py",
    "scripts/check_perturbed_small.py",
    "scripts/research_pade_certificates.py",
    "scripts/research_sparse_certificates.py",
    "scripts/verify_small_symmetric_families.py",
]
# Diagrams remain embedded in the articles; their standalone exports are withdrawn.
for source in sorted((ROOT / "content/diagrams").glob("*.json")):
    REMOVED.extend("assets/diagrams/" + diagram["id"] + ".svg"
                   for diagram in json.loads(source.read_text()))

# Research inputs belong to the repository, never to the website publication.
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "content/named-updates").rglob("*"))
               if source.is_file())
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts").glob("research_*.py")))
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts/borisov_complete").rglob("*"))
               if source.is_file() and "__pycache__" not in source.parts)
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts/five_families").rglob("*"))
               if source.is_file() and "__pycache__" not in source.parts)
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts/selected_families").rglob("*"))
               if source.is_file() and "__pycache__" not in source.parts)
REMOVED.append("scripts/selected-family-editions.mjs")
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts/continuation_families").rglob("*"))
               if source.is_file() and "__pycache__" not in source.parts)
REMOVED.append("scripts/continuation-editions.mjs")
for directory in ("scripts/completed_families", "scripts/whole_families", "scripts/further_families", "scripts/uniform_families",
                  "scripts/family_groups", "scripts/family_classifications", "scripts/galois_actions", "scripts/galois_ii",
                  "scripts/factorization_20261214", "scripts/littlewood_20261214",
                  "literature/manuscripts"):
    REMOVED.extend(source.relative_to(ROOT).as_posix()
                   for source in sorted((ROOT / directory).rglob("*"))
                   if source.is_file() and "__pycache__" not in source.parts and "runs" not in source.parts)
REMOVED.extend(("scripts/galois-ii.mjs", "scripts/galois-ii-chapters.json", "content/galois-ii-audit.json",
                "content/family-organization-ii.json", "content/family-highlights.json", "content/family-organization-classifications.json",
                "content/family-collections.json", "scripts/render-galois-actions.py",
                "content/family-organization-factorization-20261214.json",
                "content/family-organization-actions.json", "scripts/galois-action-chapters.json",
                "scripts/classification-chapters.json", "scripts/family-typography.mjs",
                "content/family-typography.json", "scripts/check_taylor_extensions.py",
                "scripts/check_legendre_extensions.py",
                "scripts/completed-family-editions.mjs",
                "scripts/whole-family-editions.mjs",
                "scripts/whole-family-chapters.json",
                "scripts/render-whole-family-manuscripts.py",
                "scripts/further-family-editions.mjs",
                "scripts/further-family-chapters.json",
                "scripts/render-further-family-manuscripts.py",
                "scripts/uniform-family-editions.mjs",
                "scripts/uniform-family-chapters.json",
                "scripts/render-uniform-family-manuscripts.py"))
REMOVED = list(dict.fromkeys(REMOVED))


class RequestPacer:
    """Bound aggregate request frequency and share a server-requested pause."""

    def __init__(self, interval=0.25, clock=None, sleep=None):
        self.interval = interval
        self.clock = clock or time.monotonic
        self.sleep = sleep or time.sleep
        self.lock = Lock()
        self.next_request = 0.0
        self.not_before = 0.0

    def take(self):
        while True:
            with self.lock:
                now = self.clock()
                delay = max(self.next_request, self.not_before) - now
                if delay <= 0:
                    self.next_request = now + self.interval
                    return
            # Recheck the shared deadline: another in-flight request may have
            # received a Retry-After response while this worker was waiting.
            self.sleep(min(delay, 1.0))

    def postpone(self, seconds):
        with self.lock:
            self.not_before = max(self.not_before, self.clock() + seconds)


PACER = RequestPacer()


def retry_after(headers, attempt):
    """Honor either Retry-After form; use a shared backoff if it is absent."""
    value = headers.get("Retry-After") if headers else None
    if value:
        try:
            seconds = float(value)
            if math.isfinite(seconds) and seconds >= 0:
                return seconds
        except ValueError:
            try:
                date = parsedate_to_datetime(value)
                if date.tzinfo is None:
                    date = date.replace(tzinfo=timezone.utc)
                return max(0.0, date.timestamp() - time.time())
            except (TypeError, ValueError, OverflowError):
                pass
    return min(60 * 2 ** attempt, 300)


def check(item):
    relative, expected = item
    url = urljoin(BASE, relative) + "?release=" + REVISION
    reason = ""
    for attempt in range(5):
        PACER.take()
        try:
            request = Request(url, headers={"Cache-Control": "no-cache"})
            with urlopen(request, timeout=20) as response:
                actual = response.read()
                if expected is None:
                    reason = "withdrawn file returned HTTP " + str(response.status)
                elif actual == expected:
                    return None
                else:
                    reason = "deployed file differs from the build"
        except HTTPError as error:
            if expected is None and error.code == 404:
                error.close()
                return None
            reason = "HTTP " + str(error.code)
            if error.code == 429:
                delay = retry_after(error.headers, attempt)
                PACER.postpone(delay)
                print(f"Rate limit: pausing all requests for {delay:.1f}s.",
                      file=sys.stderr, flush=True)
                error.close()
                continue
            error.close()
        except (URLError, TimeoutError, OSError) as error:
            reason = str(error)
        if attempt < 4:
            time.sleep(5)
    return relative + ": " + reason

def main():
    pages = [(p.relative_to(DIST).as_posix(), p.read_bytes())
             for p in sorted(DIST.rglob("*.html"))]
    display_assets = [(path.relative_to(DIST).as_posix(), path.read_bytes())
                      for path in sorted((DIST / "assets").rglob("*"))
                      if path.is_file()]
    if not pages:
        raise SystemExit("No built HTML to verify.")
    tasks = pages + display_assets + [(path, None) for path in REMOVED]
    failures = []
    print(f"Checking {len(pages)} pages, {len(display_assets)} display assets "
          f"and {len(REMOVED)} excluded paths; at most four requests per second.",
          flush=True)
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(check, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), 1):
            result = future.result()
            if result:
                failures.append(result)
            if completed % 100 == 0 or completed == len(tasks):
                print(f"Checked {completed}/{len(tasks)} URLs; "
                      f"{len(failures)} unresolved failures.", flush=True)
    if failures:
        print("\n".join(sorted(failures)), file=sys.stderr)
        raise SystemExit(1)
    print(f"Verified {len(pages)} live HTML pages byte for byte; "
          f"all {len(display_assets)} display assets match; "
          f"{len(REMOVED)} withdrawn or private file paths returned 404.")

if __name__ == "__main__":
    main()
