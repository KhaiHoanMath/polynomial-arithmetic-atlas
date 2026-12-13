#!/usr/bin/env python3
"""Replay exact proof inputs and diagnostics for the written theorems."""
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
CHECKS = (
    "classical/verify_perron_common_eight.py",
    "classical/verify_perron_sixteen.py",
    "classical/verify_dyadic_tame_three.py",
    "geometric/check_laguerre_cyclic_covers.py",
    "geometric/check_zero_base_shifted_powers.py",
    "geometric/check_zero_base_cyclic_covers.py",
    "combinatorial/verify_central_path.py",
    "combinatorial/verify_central_odd_path.py",
    "combinatorial/verify_half_plane.py",
)

for relative in CHECKS:
    print(f"Checking {relative}", flush=True)
    subprocess.run([sys.executable, "-B", str(BASE / relative)], check=True)
print("All six family suites, the dyadic lemma and both appendices passed.", flush=True)
