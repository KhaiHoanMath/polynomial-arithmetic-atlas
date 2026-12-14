#!/usr/bin/env python3
"""Replay this edition's exact programs without changing tracked outputs."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
PROGRAMS = (
    "verify_colored_cycles.py",
    "verify_saturated_krawtchouk_trace.py",
    "verify_saturated_private_places.py",
    "verify_daubechies_dyadic.py",
    "verify_ihara_subdivision.py",
)

with tempfile.TemporaryDirectory(prefix="atlas-partial-completions-") as work:
    work = Path(work)
    for name in PROGRAMS:
        shutil.copy2(ROOT / name, work / name)
        print("Checking " + name, flush=True)
        subprocess.run([sys.executable, "-B", str(work / name)], check=True,
                       cwd=work, timeout=600)
print("All five exact programs passed.")
