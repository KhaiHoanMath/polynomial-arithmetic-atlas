#!/usr/bin/env python3
"""Replay the exact diagnostics accompanying the symbolic all-level proof."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile

from verify_rudin_newton import verify

HERE = Path(__file__).resolve().parent


def main() -> None:
    if not __debug__:
        raise SystemExit("Do not run these checks with python -O.")
    phase = json.loads(subprocess.check_output(
        [sys.executable, "-B", str(HERE / "check_phase_rigidity.py")],
        text=True,
    ))
    expected_phase = json.loads((HERE / "phase_rigidity_checks.json").read_text())
    if phase != expected_phase:
        raise AssertionError("The exhaustive phase diagnostics changed.")
    newton = json.loads(json.dumps(verify(12)))
    expected_newton = json.loads((HERE / "rudin_newton_checks.json").read_text())
    if newton != expected_newton:
        raise AssertionError("The exact Newton-polygon diagnostics changed.")
    with tempfile.TemporaryDirectory(prefix="rudin-dilation-") as temporary:
        output = Path(temporary) / "binary_rigidity_checks.json"
        subprocess.run(
            [sys.executable, "-B", str(HERE / "verify_binary_rigidity.py"),
             "--output", str(output)],
            check=True, capture_output=True, text=True,
        )
        dilation = json.loads(output.read_text())
    expected_dilation = json.loads((HERE / "binary_rigidity_checks.json").read_text())
    if dilation != expected_dilation:
        raise AssertionError("The complete binary-allocation diagnostics changed.")
    print(json.dumps({
        "status": "PASS",
        "proof_scope": "The proof covers every recurrence level and every positive input exponent symbolically.",
        "phase_lengths": [1, 2, 4, 8, 16],
        "local_blocks": phase["local_blocks_checked"],
        "half_length_expansions": phase["half_length_expansions_checked"],
        "newton_levels": [2, 12],
        "maximum_polynomial_degree": 4095,
        "binary_dilation_cases": dilation["binary_case_count"],
        "complete_reciprocal_allocations": dilation["allocation_count"],
        "rational_composition_checks": dilation["rational_case_count"],
        "finite_checks_are_proof_premises": False,
    }, indent=2))


if __name__ == "__main__":
    main()
