"""Run all supplied finite verifiers with assertions enabled.

This script uses the Python standard library and a C++17 compiler.
The PDF toolchain is separate. Use --jobs 1 to minimize memory use.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent / "certificates"
TESTS = [
    "verify_wronskian.py", "verify_third_row.py", "verify_fourth_row.py",
    "verify_five_six.py", "hermite_checks.py", "odd_check.py", "laguerre_verify.py",
    "laguerre_irreducibility.py", "laguerre_triangle.cpp",
    "verify_jacobi.py", "Lucas_check.py",
]


def run(name):
    env = os.environ.copy()
    for key in ("PYTHONOPTIMIZE", "PYTHONPATH"):
        env.pop(key, None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONHASHSEED"] = "0"

    def launch(args):
        r = subprocess.run(args, cwd=HERE, env=env, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, text=True)
        if r.returncode:
            raise RuntimeError(f"{name} failed\n{r.stdout}")
        return r.stdout

    if name.endswith(".cpp"):
        with TemporaryDirectory() as path:
            exe = Path(path) / ("check.exe" if os.name=="nt" else "check")
            compiler = os.environ.get("CXX", "g++")
            out = launch([compiler, "-O3", "-std=c++17", name, "-o", str(exe)])
            out += launch([str(exe)])
    else:
        out = launch([sys.executable, "-B", "-s", name])
    return name, out.strip()


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O or -OO")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--only", nargs="+", choices=TESTS, metavar="FILE")
    opts = ap.parse_args()
    selected = opts.only or TESTS
    with ThreadPoolExecutor(max_workers=opts.jobs) as pool:
        for n, (name, out) in enumerate(pool.map(run, selected), 1):
            print(f"[{n:02}/{len(selected):02}]  {name}\n{out}\n", flush=True)
    print(f"All {len(selected)} supplied checks passed.")
