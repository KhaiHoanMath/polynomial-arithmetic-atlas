#!/usr/bin/env python3
"""Replay finite family-group certificates without rewriting committed inputs.

Quick: mandatory Stern/q-Bateman certificates and selected modest diagnostics.
Hahn: both complete finite transitivity and group certificate replays.
Diagnostics: every optional bounded diagnostic retained in this directory.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Check:
    id: str
    script: str
    report: str
    role: str
    expected: dict = field(default_factory=dict)
    lengths: dict = field(default_factory=dict)
    dependencies: tuple[str, ...] = ()


CHECKS = [
    Check(
        "stern", "sparse/verify_stern_certificates.py",
        "sparse/stern_certificate_verification.json", "mandatory-proof-certificate",
        {"all_checks_passed": True, "seeds": 7, "finite_field_factorizations": 25,
         "irreducible_factors_certified": 57, "nonconstant_kernel_witnesses": 13},
    ),
    Check(
        "q-bateman", "q/computations/sparse_q_bateman_wreath_audit.py",
        "q/computations/sparse_q_bateman_wreath_audit.json",
        "mandatory-proof-certificate", {"failures": []},
        {"fixed_discriminants": 4, "valuation_samples": 7, "lattice_samples": 30},
        ("sympy",),
    ),
    Check(
        "hahn-transitivity",
        "orthogonal/computations/arithmetic_hahn_transitivity_replay.py",
        "orthogonal/computations/arithmetic_hahn_transitivity_verification.json",
        "mandatory-proof-certificate",
        {"status": "passed", "covered_pairs": 9198, "criterion_pairs": 7961,
         "modular_pairs": 1236, "direct_hahn_quadratics": 1,
         "modular_factorizations": 4056, "irreducible_factors": 18465,
         "maximum_modular_degree": 261},
    ),
    Check(
        "hahn-groups", "orthogonal/computations/arithmetic_hahn_replay.py",
        "orthogonal/computations/arithmetic_hahn_verification.json",
        "mandatory-proof-certificate",
        {"status": "passed", "covered_pairs": 9198, "wild_pairs": 9037,
         "small_pairs": 161, "modular_factorizations": 295,
         "irreducible_factors": 1854, "maximum_small_degree": 43},
    ),
    Check(
        "graph-powers", "combinatorial/combinatorial_graph_small_checks.py",
        "combinatorial/combinatorial_graph_small_checks.json",
        "optional-diagnostic", {}, {"specializations": 3}, ("sympy",),
    ),
    Check(
        "weighted-independence", "combinatorial/verify_weighted_independence.py",
        "combinatorial/weighted_independence_verification.json",
        "optional-diagnostic",
        {"permutation_formula_cases": 42, "rational_specialization_cases": 11},
        {"permutation_checks": 42, "specializations": 11}, ("sympy",),
    ),
    Check(
        "q-hermite", "q/verify_q_hermite_groups.py",
        "q/verify_q_hermite_groups.json", "optional-diagnostic",
        {"status": "passed", "q_hermite_low_index_root_product_checks": 272,
         "hermite_frobenius_rows": 5},
        {"hermite_final_squareclasses": 3}, ("sympy",),
    ),
    Check(
        "quartic-octic", "sparse/verify_quartic_octic.py",
        "sparse/verification_results.json", "optional-diagnostic",
        {"quartic_cases_checked": 1095, "octic_parameters_checked": 1031},
        {}, ("sympy",),
    ),
    Check(
        "necklace-level-three", "sparse/verify_necklace_level_three.py",
        "sparse/necklace_level_three_verification.json", "optional-diagnostic",
        {"quartic_discriminant": -4027, "quartic_group_order": 24,
         "cyclotomic_checks": 40, "power_irreducibility_checks": 12,
         "semidirect_character_checks": 1000},
        {"checks": 40}, ("sympy",),
    ),
    Check(
        "gegenbauer", "orthogonal/diagnostics/verify_gegenbauer_generic.py",
        "orthogonal/diagnostics/gegenbauer_generic_verification.json",
        "optional-diagnostic",
        {"all_passed": True, "degree_checks": 23, "cluster_checks": 144},
        {}, ("sympy",),
    ),
    Check(
        "hahn-fixed-edge", "orthogonal/diagnostics/verify_hahn_fixed_edge.py",
        "orthogonal/diagnostics/hahn_fixed_edge_verification.json",
        "optional-diagnostic",
        {"all_passed": True, "family_checks": 216, "exception_checks": 4},
        {}, ("sympy",),
    ),
    Check(
        "hahn-boundary", "orthogonal/diagnostics/verify_hahn_boundary.py",
        "orthogonal/diagnostics/hahn_boundary_verification.json",
        "optional-diagnostic", {}, {"exact_indices_checked": 23}, ("sympy",),
    ),
    Check(
        "lommel", "orthogonal/diagnostics/verify_lommel_power_groups.py",
        "orthogonal/diagnostics/lommel_power_verification.json",
        "optional-diagnostic",
        {"all_passed": True, "classical_cluster_checks": 144,
         "parity_q_coefficient_limits": 96, "type_ri_coefficient_limits": 468},
        {}, ("sympy",),
    ),
    Check(
        "rogers-stieltjes", "q/verify_rogers_stieltjes_groups.py",
        "q/verify_rogers_stieltjes_groups.json", "optional-diagnostic",
        {"status": "passed"},
        {"coefficient_identities": 9, "q_lucas_identities": 3,
         "permutation_group_orders": 16}, ("sympy",),
    ),
    Check(
        "carlitz-formulas", "q/verify_carlitz_groups.py",
        "q/carlitz_verification_results.json", "optional-diagnostic",
        {"status": "all checks passed"},
        {"central_identities": 10, "residual_groups": 96, "raw_groups": 36},
        ("sympy",),
    ),
]
BY_ID = {check.id: check for check in CHECKS}
SUITES = {
    "quick": ["stern", "q-bateman", "graph-powers",
              "weighted-independence", "q-hermite"],
    "hahn": ["hahn-transitivity", "hahn-groups"],
    "diagnostics": [check.id for check in CHECKS
                    if check.role == "optional-diagnostic"],
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def verify_provenance() -> int:
    data = json.loads((ROOT / "provenance.json").read_text(encoding="utf-8"))
    records = data["files"] + data["maintained_files"]
    seen = set()
    for record in records:
        relative = record["path"]
        if relative in seen:
            raise ValueError(f"Duplicate provenance path: {relative}")
        seen.add(relative)
        path = (ROOT / relative).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError(f"Missing or unsafe provenance path: {relative}")
        if sha256(path) != record["sha256"]:
            raise ValueError(f"SHA-256 mismatch: {relative}")
    return len(records)


def verify_report(check: Check, data: object) -> None:
    if not isinstance(data, dict):
        raise ValueError(f"{check.id}: report is not a JSON object")
    for key, expected in check.expected.items():
        if data.get(key) != expected:
            raise ValueError(
                f"{check.id}: {key}={data.get(key)!r}, expected {expected!r}"
            )
    for key, expected in check.lengths.items():
        value = data.get(key)
        if not isinstance(value, (list, dict)) or len(value) != expected:
            raise ValueError(f"{check.id}: {key} must have {expected} entries")
    if data.get("failures"):
        raise ValueError(f"{check.id}: report contains failures")


def report_metrics(data: dict) -> dict:
    result = {}
    for key, value in data.items():
        if isinstance(value, (list, dict)):
            result[key + "_count"] = len(value)
        elif isinstance(value, (bool, int, float)):
            result[key] = value
    return result


def version(distribution: str) -> str | None:
    try:
        return importlib.metadata.version(distribution)
    except importlib.metadata.PackageNotFoundError:
        return None


def run_one(check: Check, stage: Path, run_dir: Path,
            timeout_seconds: float) -> dict:
    started = time.monotonic()
    report_path = stage / check.report
    # A successful exit must create a new report, not reuse the supplied result.
    report_path.unlink(missing_ok=True)
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONHASHSEED"] = "0"
    record = {"id": check.id, "role": check.role, "script": check.script}
    print(f"Running {check.id} ({check.role})", file=sys.stderr, flush=True)
    stdout = stderr = ""
    try:
        completed = subprocess.run(
            [sys.executable, "-B", str(stage / check.script)],
            cwd=stage, env=env, capture_output=True, text=True,
            timeout=timeout_seconds, check=False,
        )
        stdout, stderr = completed.stdout, completed.stderr
        record["return_code"] = completed.returncode
        if completed.returncode:
            raise RuntimeError(f"Verifier exited with code {completed.returncode}")
        if not report_path.is_file():
            raise RuntimeError("Verifier did not create a fresh JSON report")
        data = json.loads(report_path.read_text(encoding="utf-8"))
        verify_report(check, data)
        saved_report = run_dir / f"{check.id}.report.json"
        shutil.copy2(report_path, saved_report)
        record.update(status="passed", metrics=report_metrics(data),
                      report=saved_report.name,
                      report_sha256=sha256(saved_report))
    except subprocess.TimeoutExpired as error:
        stdout = error.stdout or ""
        stderr = error.stderr or ""
        if isinstance(stdout, bytes):
            stdout = stdout.decode("utf-8", errors="replace")
        if isinstance(stderr, bytes):
            stderr = stderr.decode("utf-8", errors="replace")
        record.update(status="failed", error=f"Timeout after {timeout_seconds}s")
    except Exception as error:
        record.update(status="failed", error=str(error))
    log = run_dir / f"{check.id}.log"
    log.write_text(stdout + ("\nSTDERR\n" + stderr if stderr else ""),
                   encoding="utf-8")
    record.update(log=log.name, elapsed_seconds=round(time.monotonic() - started, 3))
    print(f"{check.id}: {record['status']} ({record['elapsed_seconds']}s)",
          file=sys.stderr, flush=True)
    return record


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", choices=SUITES, default="quick")
    parser.add_argument("--list", action="store_true",
                        help="List the selected checks without executing them.")
    parser.add_argument("--output", type=Path,
                        help="Summary JSON path; reports/logs go beside it.")
    parser.add_argument("--timeout", type=float, default=1800,
                        help="Per-verifier timeout in seconds (default: 1800).")
    args = parser.parse_args()
    selected = [BY_ID[name] for name in SUITES[args.suite]]
    if args.list:
        print(json.dumps({
            "suite": args.suite,
            "checks": [{"id": c.id, "role": c.role, "script": c.script,
                        "dependencies": list(c.dependencies)} for c in selected],
        }, indent=2))
        return 0

    output = (args.output.resolve() if args.output
              else ROOT / "runs" / args.suite / "summary.json")
    run_dir = output.parent
    run_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "schema_version": 1,
        "suite": args.suite,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "sympy": version("sympy"),
        "status": "failed",
        "checks": [],
        "not_run_mandatory": [
            c.id for c in CHECKS
            if c.role == "mandatory-proof-certificate" and c not in selected
        ],
        "scope": (
            "Finite proof inputs and bounded diagnostics only. "
            "The all-index conclusions also require the companion proofs. "
            "The quick suite does not replay either full Hahn certificate."
        ),
    }
    started = time.monotonic()
    try:
        if sys.flags.optimize:
            raise RuntimeError("Use Python without -O: verifier assertions are required.")
        if args.timeout <= 0:
            raise ValueError("--timeout must be positive")
        summary["provenance_files_verified"] = verify_provenance()
        dependencies = {dep for check in selected for dep in check.dependencies}
        missing = sorted(dep for dep in dependencies
                         if importlib.util.find_spec(dep) is None)
        if missing:
            raise RuntimeError("Missing dependencies: " + ", ".join(missing))
        with tempfile.TemporaryDirectory(prefix="stage-", dir=run_dir) as temp:
            stage = Path(temp)
            for directory in ("combinatorial", "sparse", "orthogonal", "q"):
                shutil.copytree(
                    ROOT / directory, stage / directory,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
                )
            for check in selected:
                record = run_one(check, stage, run_dir, args.timeout)
                summary["checks"].append(record)
                if record["status"] != "passed":
                    break
        if len(summary["checks"]) == len(selected) and all(
            check["status"] == "passed" for check in summary["checks"]
        ):
            summary["status"] = "passed"
    except Exception as error:
        summary["error"] = str(error)
    summary["elapsed_seconds"] = round(time.monotonic() - started, 3)
    summary["finished_at"] = datetime.now(timezone.utc).isoformat()
    output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print(f"Summary: {output}", file=sys.stderr, flush=True)
    return 0 if summary["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
