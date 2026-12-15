#!/usr/bin/env python3
"""Resume the exact pinned external build and perform actual proof replay.

This script is deliberately sequential. Do not run it while another Lake build
of the same checkout is active. It never updates pins and never edits sources.
"""
from __future__ import annotations
import argparse, datetime, json, os, pathlib, shutil, subprocess, sys

PIN = "15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4"
BASE = pathlib.Path(__file__).resolve().parent
DEFAULT_CACHE = pathlib.Path("/workspace/library-files/atlas-external-build-cache-6234145f322c")

def prune_completed_setups(repo):
    """Remove only consumed Lake --setup JSON, never proof/build artifacts.

    Lean 4.36 Lake.Build.Module.buildLean creates setup JSON only inside the
    rebuild action, immediately before compilation. It is not an output
    artifact. A newer successful trace plus an olean proves this invocation
    is finished; an up-to-date rebuild does not need that transient input.
    Keeping every setup would duplicate a ~6MB import map per source file.
    """
    count = size = 0
    roots = [repo / ".lake/build", repo / "vendor/class-field-theory/.lake/build"]
    for root in roots:
        ir = root / "ir"
        if not ir.exists():
            continue
        for setup in ir.rglob("*.setup.json"):
            stem = str(setup.relative_to(ir))[:-len(".setup.json")]
            trace = root / "lib/lean" / (stem + ".trace")
            olean = root / "lib/lean" / (stem + ".olean")
            if trace.is_file() and olean.is_file() and trace.stat().st_mtime_ns >= setup.stat().st_mtime_ns:
                size += setup.stat().st_size
                setup.unlink()
                count += 1
    return count, size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", type=pathlib.Path, default=BASE / "DedekindZetaZeroFree")
    parser.add_argument("--toolchain", type=pathlib.Path, default=DEFAULT_CACHE / "lean-4.36.0-linux")
    parser.add_argument("--cache", type=pathlib.Path, default=DEFAULT_CACHE)
    parser.add_argument("--threads", type=int, default=6)
    args = parser.parse_args()
    repo = args.checkout.resolve()
    env = dict(os.environ)
    env["PATH"] = str(args.toolchain.resolve() / "bin") + os.pathsep + env["PATH"]
    env["LEAN_NUM_THREADS"] = str(args.threads)
    env["MATHLIB_CACHE_DIR"] = str(args.cache.resolve() / "mathlib-cache")
    env["XDG_CACHE_HOME"] = str(args.cache.resolve() / "xdg-cache")
    temp = args.cache.resolve() / "temporary"
    temp.mkdir(exist_ok=True)
    env["TMPDIR"] = str(temp)
    actual = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip()
    if actual != PIN:
        raise SystemExit(f"Refusing a changed source pin: {actual}")
    # Tracked source modifications are not accepted as this pinned replay.
    if subprocess.check_output(["git", "diff", "--name-only", "HEAD"], cwd=repo, text=True).strip():
        raise SystemExit("Refusing tracked modifications in the upstream source checkout")
    version = subprocess.check_output(["lean", "--version"], cwd=repo, env=env, text=True).strip()
    if "version 4.36.0," not in version or "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9" not in version:
        raise SystemExit(f"Wrong toolchain: {version}")
    for pkg in json.loads((repo / "lake-manifest.json").read_text())["packages"]:
        if pkg["type"] != "git":
            continue
        p = repo / ".lake/packages" / pkg["name"]
        rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=p, text=True).strip()
        if rev != pkg["rev"]:
            raise SystemExit(f"Dependency pin mismatch for {pkg['name']}: {rev}")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report = {"commit": PIN, "toolchain": version, "started_at_utc": stamp, "stages": [], "success": False, "consumed_setup_json_pruned": {"files": 0, "bytes": 0}}
    report_path = BASE / ("replay-" + stamp + ".json")
    def save():
        report_path.write_text(json.dumps(report, indent=2) + "\n")
    save()
    stages = [
        ("default-build", ["lake", "--no-cache", "build"]),
        ("sandboxed-comparator", ["lake", "comparator", "--config", "comparator.json"]),
        ("explicit-type-axiom-replay", ["lake", "env", "lean", str(BASE / "Audit.lean")]),
    ]
    for name, command in stages:
        log = BASE / (stamp + "-" + name + ".log")
        row = {"name": name, "command": command, "log": str(log), "started_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "exit_code": None}
        report["stages"].append(row)
        save()
        print(name, "running; log", log, flush=True)
        with log.open("w") as output:
            process = subprocess.Popen(command, cwd=repo, env=env, stdout=output, stderr=subprocess.STDOUT)
            while True:
                try:
                    exit_code = process.wait(timeout=5)
                    break
                except subprocess.TimeoutExpired:
                    if name == "default-build" and shutil.disk_usage(args.cache).free < 3 * 1024**3:
                        count, size = prune_completed_setups(repo)
                        report["consumed_setup_json_pruned"]["files"] += count
                        report["consumed_setup_json_pruned"]["bytes"] += size
                        save()
        if name == "default-build" and exit_code == 0:
            count, size = prune_completed_setups(repo)
            report["consumed_setup_json_pruned"]["files"] += count
            report["consumed_setup_json_pruned"]["bytes"] += size
        row["exit_code"] = exit_code
        row["finished_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        save()
        if exit_code:
            print(name, "FAILED", exit_code, file=sys.stderr)
            return exit_code or 1
        print(name, "PASS", flush=True)
    report["success"] = True
    report["finished_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    save()
    print("All actual execution gates passed; inspect comparator and axiom logs.")
    print(report_path)
    return 0

if __name__ == "__main__":
    sys.exit(main())
