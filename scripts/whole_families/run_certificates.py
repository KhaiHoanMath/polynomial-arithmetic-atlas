#!/usr/bin/env python3
"""Replay the supplied whole-family certificates and exact identity checks."""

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


if not __debug__ or sys.flags.optimize or "PYTHONOPTIMIZE" in os.environ:
    raise SystemExit(
        "Run without -O and unset PYTHONOPTIMIZE: assertions are verification checks."
    )

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "input-manifest.json"
PINNED_REQUIREMENTS = {"python-flint": "0.9.0", "sympy": "1.14.0"}
DEFAULT_TARGETS = {
    "legendre", "radau", "jacobi_a1", "jacobi_a2", "jacobi_a3", "jacobi_a4",
    "jacobi_a5", "gegenbauer_r1", "gegenbauer_r2", "gegenbauer_r3",
    "ordered_recurrence_counterexample", "sparse_identities", "sparse_discriminants",
}
OPTIONAL_TARGETS = {"bessel_finite", "derivative_disk"}
EXPECTED_TARGETS = DEFAULT_TARGETS | OPTIONAL_TARGETS
GROUPS = {"orthogonal", "sparse"}
PACKAGES = {
    "complete_irreducibility_sources_and_certificates",
    "complete_polynomial_families_sources",
}
SHA256 = re.compile(r"[0-9a-f]{64}\Z")


def relative_path(value: str) -> PurePosixPath:
    """Accept canonical relative paths contained in the temporary input tree."""
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError(f"Invalid relative input path: {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or str(path) != value or value == ".":
        raise ValueError(f"Invalid relative input path: {value!r}")
    return path


def validate_digest(value: object, label: str) -> None:
    if not isinstance(value, str) or not SHA256.fullmatch(value):
        raise ValueError(f"Invalid SHA-256 value for {label}")


def load_manifest() -> dict:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or data.get("python_version") != "3.12":
        raise ValueError("Unsupported input manifest or Python version.")
    if data.get("requirements") != PINNED_REQUIREMENTS:
        raise ValueError("Manifest requirements differ from the pinned versions.")
    for key in ("inputs", "targets", "source_archives"):
        if not isinstance(data.get(key), list):
            raise ValueError(f"The manifest must declare {key}.")

    packages = set()
    for archive in data["source_archives"]:
        package = archive.get("package")
        if package not in PACKAGES or package in packages:
            raise ValueError("Unexpected or repeated source archive.")
        packages.add(package)
        relative_path(archive["filename"])
        validate_digest(archive.get("sha256"), archive["filename"])
        if type(archive.get("bytes")) is not int or archive["bytes"] < 0:
            raise ValueError("Invalid source archive byte count.")
    if packages != PACKAGES:
        raise ValueError("Both supplied source archives must have provenance records.")

    paths, stored_paths = set(), set()
    for item in data["inputs"]:
        path = relative_path(item["path"])
        stored = relative_path(item["stored_path"])
        if path.parts[0] not in GROUPS or path.suffix not in {".py", ".json", ".csv"}:
            raise ValueError(f"Unexpected input type or group: {path}")
        if item.get("compression") not in {"none", "gzip"}:
            raise ValueError(f"Unknown compression for {path}")
        suffix = ".gz" if item["compression"] == "gzip" else ""
        if str(stored) != "inputs/" + str(path) + suffix:
            raise ValueError(f"Stored path does not match original path: {stored}")
        if str(path) in paths or str(stored) in stored_paths:
            raise ValueError(f"Repeated input path: {path}")
        paths.add(str(path))
        stored_paths.add(str(stored))
        for key in ("sha256", "stored_sha256"):
            validate_digest(item.get(key), f"{path}: {key}")
        for key in ("bytes", "stored_bytes"):
            if type(item.get(key)) is not int or item[key] < 0:
                raise ValueError(f"Invalid byte count for {path}")
        provenance = item.get("source", {})
        if provenance.get("package") not in PACKAGES:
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
        if target.get("group") not in GROUPS or script.parts[0] != target["group"]:
            raise ValueError(f"Unknown or mismatched group for {name}")
        if target.get("optional") is not (name in OPTIONAL_TARGETS):
            raise ValueError(f"Incorrect optional status for {name}")
        if not isinstance(target.get("requires"), list):
            raise ValueError(f"Missing runtime requirements for {name}")
        if not set(target["requires"]) <= set(PINNED_REQUIREMENTS):
            raise ValueError(f"Unknown runtime requirement for {name}")
        if not isinstance(target.get("arguments"), list):
            raise ValueError(f"Missing argument list for {name}")
        for argument in target["arguments"]:
            argument_path = relative_path(argument)
            if str(cwd / argument_path) not in paths:
                raise ValueError(f"Missing certificate argument for {name}: {argument}")
        if not isinstance(target.get("recorded_outputs"), list):
            raise ValueError(f"Missing recorded-output list for {name}")
        for output in target["recorded_outputs"]:
            path = relative_path(output)
            if str(path) not in paths or path.suffix not in {".json", ".csv"}:
                raise ValueError(f"Missing recorded output for {name}: {output}")
    if targets != EXPECTED_TARGETS:
        raise ValueError(
            "Incomplete verifier collection; missing: "
            + ", ".join(sorted(EXPECTED_TARGETS - targets))
        )
    return data


def prepare_inputs(data: dict, destination: Path) -> tuple[int, int]:
    """Check both hashes and byte counts; restore exactly the supplied bytes."""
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
            # Limit decompression to the recorded size plus one excess byte.
            with gzip.open(stored, "rb") as stream:
                original = stream.read(item["bytes"] + 1)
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
            f"Use Python 3.12 for this recorded replay; found {sys.version.split()[0]}."
        )
    required = {name for target in targets for name in target["requires"]}
    for name in sorted(required):
        try:
            actual = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError as exc:
            raise RuntimeError(
                "Install pinned dependencies with: python -m pip install -r "
                "scripts/whole_families/requirements.txt"
            ) from exc
        if actual != PINNED_REQUIREMENTS[name]:
            raise RuntimeError(f"{name} must be {PINNED_REQUIREMENTS[name]}; found {actual}.")


def check_recorded_outputs(data: dict, target: dict, staged: Path) -> None:
    by_path = {item["path"]: item for item in data["inputs"]}
    for output in target["recorded_outputs"]:
        expected = by_path[output]
        content = (staged / output).read_bytes()
        if len(content) != expected["bytes"] or hashlib.sha256(content).hexdigest() != expected["sha256"]:
            raise ValueError(f"Regenerated output differs from its supplied record: {output}")
    if target["recorded_outputs"]:
        print("Regenerated outputs match the supplied records byte for byte.", flush=True)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="List targets, including optional diagnostics.")
    mode.add_argument(
        "--check-inputs", action="store_true",
        help="Check every stored/original hash and temporary path; do not run verifiers.",
    )
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument(
        "--only", nargs="+", action="append", choices=sorted(EXPECTED_TARGETS),
        metavar="TARGET", help="Run only these targets, including explicitly named optional ones.",
    )
    selection.add_argument(
        "--group", nargs="+", action="append", choices=sorted(GROUPS),
        metavar="GROUP", help="Select orthogonal or sparse checks; may be repeated.",
    )
    parser.add_argument(
        "--include-optional", action="store_true",
        help="Also run the optional Bessel audit and derivative disk diagnostic in selected groups.",
    )
    return parser.parse_args()


def main() -> int:
    data = load_manifest()
    args = parse_arguments()
    targets = data["targets"]
    if args.only:
        selected = {name for row in args.only for name in row}
        targets = [target for target in targets if target["id"] in selected]
    else:
        if args.group:
            selected = {name for row in args.group for name in row}
            targets = [target for target in targets if target["group"] in selected]
        if not args.include_optional and not args.list:
            targets = [target for target in targets if not target["optional"]]
    if args.list:
        for target in targets:
            status = "optional" if target["optional"] else "default"
            print(f"{target['id']:<34} {target['group']:<12} {status:<9} {target['description']}")
        print(f"\n{len(targets)} listed targets; {len(data['inputs'])} declared input files.")
        return 0

    if not args.check_inputs:
        check_runtime(targets)
    with TemporaryDirectory(prefix="atlas-whole-family-checks-") as temporary:
        staged = Path(temporary)
        count, byte_count = prepare_inputs(data, staged)
        print(
            f"Verified and restored {count} original inputs "
            f"({byte_count:,} bytes); all SHA-256 values match.",
            flush=True,
        )
        if args.check_inputs:
            print("Input check passed; no verifier was executed.", flush=True)
            return 0

        environment = os.environ.copy()
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        started = monotonic()
        for index, target in enumerate(targets, 1):
            script = staged / target["script"]
            cwd = staged / target["cwd"]
            print(f"\n[{index}/{len(targets)}] {target['id']}: {target['description']}", flush=True)
            before = monotonic()
            subprocess.run(
                [sys.executable, "-u", "-B", script.name, *target["arguments"]],
                cwd=cwd, env=environment, check=True,
            )
            check_recorded_outputs(data, target, staged)
            print(f"PASS {target['id']} ({monotonic() - before:.2f}s)", flush=True)
        print(
            f"\nAll {len(targets)} selected checks passed "
            f"({monotonic() - started:.2f}s). Generated files remained temporary.",
            flush=True,
        )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"Whole-family verification failed: {exc}", file=sys.stderr, flush=True)
        raise SystemExit(1)
