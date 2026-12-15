#!/usr/bin/env python3
"""Verify original sources, the Gaussian certificate, and CM residue-field cases.

Run the supplied Gaussian checker in a temporary copy and compare its complete
JSON report with the immutable expected report. No original source is changed.
The finite checks support the written proofs; they are not Lean formalizations.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError("Run this verifier without -O or -OO.")

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

from render_sources import ORIGINAL, verify_original_sources
from verify_phase_residue_fields import verify as verify_residue_fields


def verify_gaussian() -> dict:
    source = ORIGINAL / "gaussian/replay_gaussian_classification.py"
    expected = json.loads(source.with_suffix(".json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="atlas-coefficient-fields-") as temporary:
        copied = Path(temporary) / source.name
        shutil.copyfile(source, copied)
        replay = subprocess.run([sys.executable, "-B", str(copied)], cwd=temporary,
                                check=True, capture_output=True, text=True,
                                encoding="utf-8", timeout=120)
        actual = json.loads(copied.with_suffix(".json").read_text(encoding="utf-8"))
        if actual != expected or json.loads(replay.stdout) != expected:
            raise ValueError("Gaussian replay differs from the supplied expected JSON")
        if not actual.get("checks_passed"):
            raise ValueError("Gaussian checker did not report success")
    return {"expected_report_matches": True,
            "state_preperiod": actual["state_preperiod"], "state_period": actual["state_period"],
            "simple_root_witnesses": actual["simple_root_witnesses"],
            "normalized_small_mate_counts": actual["normalized_small_mate_counts"],
            "checks_passed": True}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-sources", action="store_true")
    args = parser.parse_args()
    originals = verify_original_sources()
    if args.check_sources:
        print(json.dumps({"original_sources": originals, "checks_passed": True}, indent=2))
        return
    report = {"original_sources": originals, "gaussian_classification": verify_gaussian(),
              "nontrivial_residue_involutions": verify_residue_fields(), "checks_passed": True}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
