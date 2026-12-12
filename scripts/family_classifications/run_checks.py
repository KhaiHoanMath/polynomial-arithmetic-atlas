#!/usr/bin/env python3
"""Replay the finite family proofs, their prior inputs and the scope checks.

All programs run with assertions in a fresh temporary copy. --diagnostics
adds bounded implementation checks. No example extrapolates to an infinite
theorem.
"""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
from time import monotonic


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
ROLES = {"finite": 37, "prior": 8, "consistency": 1, "diagnostic": 11, "input": 50}
# Both of these read a result created by verify_dyadic_group_algorithm.py.
# It writes after every example, so even a readable file may be incomplete.
AFTER_DYADIC = {"verify_dyadic_positive_closed_formula.py", "compare_necklace.py"}


def stage_sources(stage):
    manifest = json.loads((ROOT / "inputs.json").read_text(encoding="utf-8"))
    files = manifest["files"]
    if Counter(row["role"] for row in files.values()) != ROLES:
        raise ValueError("Incomplete list of verifiers and proof inputs.")
    for name, row in files.items():
        path = Path(name)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError(f"Invalid manifest path {path}")
        source = (REPO / path).resolve()
        if not source.is_relative_to(REPO):
            raise ValueError(f"Expected a repository file at {path}")
        content = source.read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(content).hexdigest() != row["sha256"]:
            raise ValueError(f"SHA-256 mismatch for {path}")
        destination = stage / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)
    return files


def run_one(stage, name, role, compiler, reports):
    started = monotonic()
    path = stage / name
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0", PYTHONUTF8="1")
    record = {"path": name, "role": role, "passed": False}
    stdout = stderr = ""

    def invoke(command):
        nonlocal stdout, stderr
        result = subprocess.run(command, cwd=stage, env=env, capture_output=True,
                                encoding="utf-8", timeout=1200)
        stdout += result.stdout
        stderr += result.stderr
        if result.returncode:
            raise RuntimeError(f"{path.name} exited with {result.returncode}")
        return result.stdout

    try:
        if path.suffix == ".cpp":
            binary = path.with_suffix(".exe")
            invoke([compiler, "-std=c++17", "-O2", "-UNDEBUG", str(path), "-o", str(binary)])
            expected = json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
            if json.loads(invoke([str(binary)])) != expected:
                raise ValueError("Recomputed bridge differs from its complete exception table.")
        elif path.suffix == ".py":
            if not invoke([sys.executable, "-B", str(path)]).strip():
                raise ValueError("Expected a fresh verification result.")
        else:
            raise ValueError("Expected a Python or C++ verifier.")
        record["passed"] = True
    except Exception as error:
        record["error"] = str(error)
        print(f"{name}: {error}\n{stdout[-2000:]}\n{stderr[-2000:]}", file=sys.stderr)
    if reports:
        (reports / (path.name + ".log")).write_text(stdout + stderr, encoding="utf-8")
    record["seconds"] = round(monotonic() - started, 3)
    return record


def run_suite(stage, args, reports):
    files = stage_sources(stage)
    compiler = os.environ.get("CXX") or shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        raise RuntimeError("Install g++ or clang++ with C++17 support, or set CXX.")
    tasks = [(path, row["role"]) for path, row in files.items()
             if row["role"] != "input" and (args.diagnostics or row["role"] != "diagnostic")]
    # Start the long verifiers early. Only the optional last two have a
    # generated-file dependency. All certificate tables are immutable inputs.
    expensive = {"trace_checks.py", "arithmetic_hahn_stdlib_verify.py",
                 "verify_half_taylor_small_power_groups.py", "replay_jacobi_with_flint.py",
                 "sparse_q_bateman_wreath_audit.py"}
    tasks.sort(key=lambda pair: Path(pair[0]).name not in expensive)
    results = []
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for dependent in (False, True):
            batch = [pool.submit(run_one, stage, name, role, compiler, reports)
                     for name, role in tasks if (Path(name).name in AFTER_DYADIC) == dependent]
            for future in as_completed(batch):
                row = future.result()
                results.append(row)
                outcome = "PASS" if row["passed"] else "FAIL"
                print(f"{outcome} {row['role']:11} {Path(row['path']).name} ({row['seconds']}s)",
                      flush=True)
            if any(not r["passed"] for r in results):
                break
    if reports:
        for path in stage.rglob("*.json"):
            rel = path.relative_to(stage)
            if rel.as_posix() not in files:
                target = reports / "generated" / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
    return sorted(results, key=lambda r: r["path"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diagnostics", action="store_true", help="Add bounded implementation tests.")
    parser.add_argument("--jobs", type=int, default=2, help="Number of parallel workers (default 2).")
    parser.add_argument("--reports", action="store_true",
                        help="Save a fresh directory of logs and generated JSON under runs/.")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Use Python without -O or -OO. The original proof verifiers use assertions.")
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    reports = None
    if args.reports:
        (ROOT / "runs").mkdir(exist_ok=True)
        reports = Path(tempfile.mkdtemp(prefix="audit-", dir=ROOT / "runs"))
        print(f"Reports at {reports}")
    started = monotonic()
    summary = {"python": platform.python_version(), "diagnostics": args.diagnostics,
               "passed": False, "checks": []}
    try:
        summary["packages"] = {pkg: version(pkg) for pkg in ["sympy", "python-flint"]}
        with tempfile.TemporaryDirectory(prefix="atlas-classifications-") as tmp:
            results = run_suite(Path(tmp), args, reports)
        summary["checks"] = results
        actual = Counter(row["role"] for row in results if row["passed"])
        expected = {k: v for k, v in ROLES.items()
                    if k != "input" and (args.diagnostics or k != "diagnostic")}
        summary["passed"] = actual == expected
        print(f"{sum(actual.values())}/{sum(expected.values())} passed {dict(actual)}")
    except Exception as error:
        summary["error"] = str(error)
        print(error, file=sys.stderr)
    summary["seconds"] = round(monotonic() - started, 3)
    if reports:
        (reports / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return 0 if summary["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
