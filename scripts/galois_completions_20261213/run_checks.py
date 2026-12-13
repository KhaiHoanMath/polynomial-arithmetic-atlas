#!/usr/bin/env python3
"""Replay the attached completion certificates without changing source files.

Finite proof inputs are distinguished from finite diagnostics in CHECKS and in
README.md. The written proofs, rather than these checks, establish the unbounded
theorems. Every supplied file is checked against its original SHA-256 digest and
materialized in a temporary directory before a program is run.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

BASE = Path(__file__).resolve().parent
CHECKS = (
    ("diagnostic", "check_arithmetic_chebyshev.py"),
    ("diagnostic", "check_low_degree_boundaries.py"),
    ("diagnostic", "check_adjacent_classical.py"),
    ("diagnostic", "audit_adjacent_classical.py"),
    ("diagnostic", "audit_meixner_power_obstruction.py"),
    ("finite proof input", "verify_uniform_small_degrees.py"),
    ("finite proof input", "replay_extended_certificates.py"),
    ("finite proof input", "verify_nonexceptional_small_degrees.py"),
    ("finite proof input", "verify_yamamura_small_primes.py"),
    ("finite proof input", "verify_yamamura_harmonic_primes.py"),
)


def source_files() -> dict[str, bytes]:
    """Verify storage bytes and original bytes, including compressed certificates."""
    manifest = json.loads((BASE / "verification-manifest.json").read_text())
    contents = {}
    for item in manifest["files"]:
        relative = Path(item["path"])
        storage = Path(item.get("storage_path", item["path"]))
        if (relative.is_absolute() or storage.is_absolute()
                or ".." in relative.parts or ".." in storage.parts):
            raise ValueError(f"Nonlocal source path: {relative}")
        if str(relative) in contents:
            raise ValueError(f"Duplicate manifest entry: {relative}")
        raw = (BASE / storage).read_bytes()
        expected_storage = item.get("storage_sha256", item["sha256"])
        if hashlib.sha256(raw).hexdigest() != expected_storage:
            raise ValueError(f"Stored source hash mismatch: {storage}")
        data = gzip.decompress(raw) if storage.suffix == ".gz" else raw
        if len(data) != item["size"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise ValueError(f"Original source hash mismatch: {relative}")
        contents[str(relative)] = data
    required = {f"verification/{name}" for _, name in CHECKS}
    required.add("verification/extended_square_certificates.json")
    if not required.issubset(contents):
        raise ValueError(f"Missing verification sources: {sorted(required - contents.keys())}")
    return contents


def run_program(command: list[str], cwd: Path, verbose: bool) -> tuple[float, str]:
    started = time.monotonic()
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    # The source programs use assert for exact mathematical checks.
    env.pop("PYTHONOPTIMIZE", None)
    result = subprocess.run(command, cwd=cwd, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f"{' '.join(command)} failed:\n{result.stdout}")
    return time.monotonic() - started, result.stdout if verbose else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-sources", action="store_true",
                        help="check all original source hashes without running computations")
    parser.add_argument("--jobs", type=int, default=2,
                        help="number of independent checks to run together (default: 2)")
    parser.add_argument("--verbose", action="store_true", help="print each checker's complete output")
    parser.add_argument("--regenerate-extended", action="store_true",
                        help="also regenerate the degree 14,16,18,20 Meixner certificates in SymPy")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    if sys.flags.optimize:
        parser.error("assertions must be enabled; do not use python -O")
    files = source_files()
    print(f"Verified {len(files)} original source and certificate hashes.", flush=True)
    if args.check_sources:
        return 0

    with tempfile.TemporaryDirectory(prefix="atlas-galois-completions-") as temporary:
        work = Path(temporary)
        for relative, data in files.items():
            target = work / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        verification = work / "verification"

        if args.regenerate_extended:
            elapsed, output = run_program(
                [sys.executable, "-B", str(verification / "verify_extended_degrees.py"),
                 "14", "16", "18", "20"], work, args.verbose)
            print(f"PASS certificate regeneration ({elapsed:.2f}s)", flush=True)
            if output:
                print(output, end="", flush=True)

        commands = [
            (kind, name, [sys.executable, "-B", str(verification / name)])
            for kind, name in CHECKS
        ]
        # This separate FLINT reconstruction closes the gap between stored
        # remainder coefficients and the defining Meixner polynomial. The
        # supplied replay then checks both resultants and each Bezout identity.
        commands.append((
            "finite proof input", "verify_extended_coefficients.py",
            [sys.executable, "-B", str(BASE / "verify_extended_coefficients.py"),
             str(verification / "extended_square_certificates.json")],
        ))
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futures = {
                pool.submit(run_program, command, work, args.verbose): (kind, name)
                for kind, name, command in commands
            }
            for future in as_completed(futures):
                kind, name = futures[future]
                elapsed, output = future.result()
                print(f"PASS {kind}: {name} ({elapsed:.2f}s)", flush=True)
                if output:
                    print(output, end="", flush=True)

    # A successful replay must leave all supplied source bytes intact.
    source_files()
    print("All 11 certificate and diagnostic suites passed; source bytes are unchanged.", flush=True)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
