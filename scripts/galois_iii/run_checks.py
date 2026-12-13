"""Replay the Galois III inputs in a temporary directory.

The default suite includes every new finite bridge and the separate Stern
bridge.  --include-prior-odd also repeats the retained odd-Jones proof bridge;
that earlier theorem has its own existing Atlas verification gate.
"""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-prior-odd", action="store_true")
    parser.add_argument("--check-inputs-only", action="store_true")
    args = parser.parse_args()
    subprocess.run([sys.executable, str(HERE / "prepare_chapters.py"),
                    "--check-integrity"], check=True)
    manifest = json.loads((HERE / "input-manifest.json").read_text())
    for name, record in manifest.items():
        data = (HERE / name).read_bytes()
        assert len(data) == record["bytes"], name
        assert hashlib.sha256(data).hexdigest() == record["sha256"], name
    print(f"Verified {len(manifest)} original input hashes.", flush=True)
    if args.check_inputs_only:
        return
    checks = [
        ["verification/tutte/verify_uniform_tutte.py"],
        ["verification/arithmetic/verify_perron_field_input.py"],
        ["verification/arithmetic/verify_perron_small.py"],
        ["verification/arithmetic/verify_perron_eight.py"],
        ["verification/arithmetic/verify_even_five.py"],
        ["verification/prime_leading_and_jones/verify_prime_leading_b2.py"],
        ["verification/prime_leading_and_jones/verify_offset11.py"],
        ["verification/carlitz/verify_carlitz3.py", "--output", "carlitz3-replay.json"],
        ["verification/carlitz/verify_carlitz4.py"],
        ["verification/carlitz/verify_carlitz4_raw.py"],
        ["programs/verify_classifier.py"],
        ["programs/prime_leading_b2_group.py", "--diagnostics"],
        ["verify_editorial_boundaries.py"],
    ]
    if args.include_prior_odd:
        checks.append(["verification/prime_leading_and_jones/verify_jones_five_odd.py"])
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="atlas-galois-iii-") as directory:
        work = Path(directory)
        for folder in ("verification", "programs"):
            shutil.copytree(HERE / folder, work / folder,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        shutil.copy2(HERE / "verify_editorial_boundaries.py", work)
        for arguments in checks:
            print("REPLAY", " ".join(arguments), flush=True)
            subprocess.run([sys.executable, "-u", *arguments], cwd=work, check=True)
    print(f"PASS: {len(checks)} replay targets in "
          f"{time.monotonic()-started:.1f} seconds.", flush=True)


if __name__ == "__main__":
    main()
