#!/usr/bin/env python3
"""Replay the 14 completed-family verifiers from checked temporary copies."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic


if not __debug__:
    raise SystemExit("Run without -O or PYTHONOPTIMIZE: assertions are proof checks.")

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "input-manifest.json"
PINNED_REQUIREMENTS = {"python-flint": "0.9.0", "sympy": "1.14.0"}
EXPECTED_TARGETS = {
    "gh2", "gh5", "gh6", "gh78", "gh64_specialization",
    "gh128", "gh256", "gh_large", "negative_lower_bands",
    "cofactor_checks", "norm_one_checks",
    "bateman_uniform", "bateman_successor", "bateman_odd_prime_obstruction",
}
GROUPS = {"gould-hopper", "third-derivatives", "bateman"}
SHA256 = re.compile(r"[0-9a-f]{64}\Z")


def relative_path(value: str) -> PurePosixPath:
    """Accept only canonical relative paths inside the staged input tree."""
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError(f"Invalid relative input path: {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or str(path) != value or value == ".":
        raise ValueError(f"Invalid relative input path: {value!r}")
    return path


def load_manifest() -> dict:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or data.get("python_version") != "3.12":
        raise ValueError("Unsupported input manifest or Python version.")
    if data.get("requirements") != PINNED_REQUIREMENTS:
        raise ValueError("Manifest requirements differ from the pinned versions.")
    if not isinstance(data.get("inputs"), list) or not isinstance(data.get("targets"), list):
        raise ValueError("The manifest must declare inputs and targets.")

    paths, stored_paths = set(), set()
    for item in data["inputs"]:
        path = relative_path(item["path"])
        stored = relative_path(item["stored_path"])
        if path.suffix not in {".py", ".json"}:
            raise ValueError(f"Unexpected input type: {path}")
        if item.get("compression") not in {"none", "gzip"}:
            raise ValueError(f"Unknown compression for {path}")
        suffix = ".gz" if item["compression"] == "gzip" else ""
        if str(stored) != "inputs/" + str(path) + suffix:
            raise ValueError(f"Stored path does not match hydrated path: {stored}")
        if str(path) in paths or str(stored) in stored_paths:
            raise ValueError(f"Repeated input path: {path}")
        paths.add(str(path))
        stored_paths.add(str(stored))
        for key in ("sha256", "stored_sha256"):
            if not isinstance(item.get(key), str) or not SHA256.fullmatch(item[key]):
                raise ValueError(f"Invalid {key} for {path}")
        for key in ("bytes", "stored_bytes"):
            if type(item.get(key)) is not int or item[key] < 0:
                raise ValueError(f"Invalid byte count for {path}")
        provenance = item.get("source", {})
        if provenance.get("package") != "polynomial_arithmetic_completed_families":
            raise ValueError(f"Missing supplied-package provenance for {path}")
        relative_path(provenance["path"])

    targets = set()
    for target in data["targets"]:
        name = target["id"]
        if name in targets or name not in EXPECTED_TARGETS:
            raise ValueError(f"Unknown or repeated verifier: {name}")
        targets.add(name)
        script = relative_path(target["script"])
        cwd = relative_path(target["cwd"])
        if str(script) not in paths or script.suffix != ".py" or cwd != script.parent:
            raise ValueError(f"Missing script or incorrect working directory for {name}")
        if target.get("group") not in GROUPS:
            raise ValueError(f"Unknown group for {name}")
        if not set(target.get("requires", [])) <= set(PINNED_REQUIREMENTS):
            raise ValueError(f"Unknown runtime requirement for {name}")
    if targets != EXPECTED_TARGETS:
        missing = ", ".join(sorted(EXPECTED_TARGETS - targets))
        raise ValueError("Incomplete verifier collection; missing: " + missing)
    return data


def prepare_inputs(data: dict, destination: Path) -> tuple[int, int]:
    """Check stored and original hashes, then hydrate the exact original bytes."""
    expected = {item["stored_path"] for item in data["inputs"]}
    actual = {
        path.relative_to(ROOT).as_posix()
        for path in (ROOT / "inputs").rglob("*")
        if path.is_file()
    }
    if actual != expected:
        raise ValueError(
            "Input tree differs from the manifest: "
            f"missing={sorted(expected - actual)}, extra={sorted(actual - expected)}"
        )

    byte_count = 0
    for item in data["inputs"]:
        stored = ROOT / item["stored_path"]
        if stored.is_symlink() or not stored.resolve().is_relative_to((ROOT / "inputs").resolve()):
            raise ValueError(f"Input must be a regular in-tree file: {item['stored_path']}")
        encoded = stored.read_bytes()
        if len(encoded) != item["stored_bytes"]:
            raise ValueError(f"Stored byte count mismatch: {item['path']}")
        if hashlib.sha256(encoded).hexdigest() != item["stored_sha256"]:
            raise ValueError(f"Stored SHA-256 mismatch: {item['path']}")
        if item["compression"] == "gzip":
            # The declared size bounds decompression as well as checking it.
            with gzip.open(stored, "rb") as stream:
                original = stream.read(item["bytes"] + 1)
                if stream.read(1):
                    raise ValueError(f"Expanded input exceeds declared size: {item['path']}")
        else:
            original = encoded
        if len(original) != item["bytes"]:
            raise ValueError(f"Original byte count mismatch: {item['path']}")
        if hashlib.sha256(original).hexdigest() != item["sha256"]:
            raise ValueError(f"Original SHA-256 mismatch: {item['path']}")
        target = destination / item["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(original)
        byte_count += len(original)
    return len(data["inputs"]), byte_count


def check_runtime(targets: list[dict]) -> None:
    if sys.version_info[:2] != (3, 12):
        raise RuntimeError(
            f"Use Python 3.12 for certificate replay; found {sys.version.split()[0]}."
        )
    required = {name for target in targets for name in target.get("requires", [])}
    for name in sorted(required):
        try:
            actual = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError as exc:
            raise RuntimeError(
                "Install pinned dependencies with: python -m pip install -r "
                "scripts/completed_families/requirements.txt"
            ) from exc
        if actual != PINNED_REQUIREMENTS[name]:
            raise RuntimeError(
                f"{name} must be {PINNED_REQUIREMENTS[name]}; found {actual}."
            )


def parse_arguments(data: dict) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="List targets without executing them.")
    mode.add_argument(
        "--check-inputs", action="store_true",
        help="Check all stored/original hashes and temporary paths; do not run verifiers.",
    )
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument(
        "--only", nargs="+", action="append", choices=sorted(EXPECTED_TARGETS),
        metavar="TARGET", help="Run only these target IDs; may be repeated.",
    )
    selection.add_argument(
        "--group", nargs="+", action="append", choices=sorted(GROUPS),
        metavar="GROUP", help="Run all targets in these groups; may be repeated.",
    )
    return parser.parse_args()


def main() -> int:
    data = load_manifest()
    args = parse_arguments(data)
    targets = data["targets"]
    if args.only:
        selected = {name for row in args.only for name in row}
        targets = [target for target in targets if target["id"] in selected]
    elif args.group:
        selected = {name for row in args.group for name in row}
        targets = [target for target in targets if target["group"] in selected]
    if args.list:
        for target in targets:
            print(f"{target['id']:<30} {target['group']:<18} {target['description']}")
        print(f"\n{len(targets)} targets; {len(data['inputs'])} declared input files.")
        return 0

    if not args.check_inputs:
        check_runtime(targets)
    with TemporaryDirectory(prefix="atlas-completed-certificates-") as temporary:
        staged = Path(temporary)
        count, byte_count = prepare_inputs(data, staged)
        print(
            f"Verified and hydrated {count} original inputs "
            f"({byte_count:,} bytes); all SHA-256 values match.",
            flush=True,
        )
        if args.check_inputs:
            print("Input check passed; no verifier was executed.", flush=True)
            return 0

        environment = os.environ.copy()
        environment.pop("PYTHONOPTIMIZE", None)
        environment.pop("PYTHONSAFEPATH", None)
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        started = monotonic()
        for index, target in enumerate(targets, 1):
            script = staged / target["script"]
            cwd = staged / target["cwd"]
            print(f"\n[{index}/{len(targets)}] {target['id']}: {target['description']}", flush=True)
            before = monotonic()
            subprocess.run(
                [sys.executable, "-u", "-B", script.name],
                cwd=cwd, env=environment, check=True,
            )
            print(f"PASS {target['id']} ({monotonic() - before:.2f}s)", flush=True)
        print(
            f"\nAll {len(targets)} selected exact verifiers passed "
            f"({monotonic() - started:.2f}s). Generated files remained temporary.",
            flush=True,
        )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"Certificate replay failed: {exc}", file=sys.stderr, flush=True)
        raise SystemExit(1)
