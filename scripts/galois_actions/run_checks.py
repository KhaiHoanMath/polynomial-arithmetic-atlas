"""Run the eleven finite verifiers, the calculator tests and independent checks.

Run in an ordinary Python 3.10+ interpreter with a C++17 compiler. No package
installation is needed. Only inputs with verified digests enter the temporary
working directory. Each test must terminate successfully.
"""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic

ROOT = Path(__file__).resolve().parent
MANIFEST = "0d113023e93eba87119fea4cc409395865756ae18b5e33b223155fb7350bc8d0"
TRANSCRIPT = "923931c301abaae4dd7ee6e0818d1ef7417f18c3083696aa462ed85f21edfe41"


def stage(destination):
    records = (ROOT / "SHA256SUMS").read_bytes().replace(b"\r\n", b"\n")
    if sha256(records).hexdigest() != MANIFEST:
        raise ValueError("Changed Galois action input manifest")
    for line in records.decode("ascii").splitlines():
        expected, name = line.split("  ", 1)
        source = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        if sha256(source).hexdigest() != expected:
            # Seven source files had one extra empty line at the end.
            source += b"\n"
            if sha256(source).hexdigest() != expected:
                raise ValueError(f"Input differs from the supplied file: {name}")
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source)
    for name in ("check_examples.py", "check_lucas_norms.py"):
        (destination / name).write_bytes((ROOT / name).read_bytes())


def compare_transcript(text):
    # verification.txt contains one elapsed time. All numeric proof data,
    # including the exceptional cases, remain part of the comparison.
    normalized, changes = re.subn(
        r"(?m)^All checks passed in [0-9]+(?:\.[0-9]+)? seconds\.$",
        "All checks passed in <time> seconds.", text.strip(),
    )
    if changes != 1 or sha256(normalized.encode("utf-8")).hexdigest() != TRANSCRIPT:
        raise ValueError("Unexpected coverage or results in the certificate replay")


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O or -OO")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", default=1, type=int, help="parallel certificate processes")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    env = os.environ.copy()
    for key in ("PYTHONOPTIMIZE", "PYTHONPATH", "PYTHONSAFEPATH"):
        env.pop(key, None)
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0", PYTHONNOUSERSITE="1")
    start = monotonic()
    with TemporaryDirectory(prefix="galois-actions-") as tmp:
        stage(Path(tmp))
        print("Verified all 14 supplied program digests.", flush=True)
        for script, opts in [("examples/test_trinomial.py", []),
                             ("check_examples.py", []),
                             ("check_lucas_norms.py", []),
                             ("verify.py", ["--jobs", str(args.jobs)])]:
            result = subprocess.run(
                [sys.executable, "-B", "-s", script, *opts], cwd=tmp, env=env,
                stdout=subprocess.PIPE, text=True,
            )
            print(result.stdout, end="", flush=True)
            result.check_returncode()
            if script == "verify.py":
                compare_transcript(result.stdout)
            elif not result.stdout.strip():
                raise ValueError(f"No checks reported by {script}")
    print(f"All replay results matched. Elapsed time {monotonic()-start:.1f} seconds.")


if __name__ == "__main__":
    main()
