#!/usr/bin/env python3
"""Replay exact finite proof certificates; optional formula diagnostics."""
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError('Run without Python optimization (-O).')

ROOT = Path(__file__).resolve().parent
SCRIPTS = [
    'binomial/third_certificates.py',
    'binomial/exception10.py',
    'binomial/smooth_pairs.py',
    'binomial/two_blocks_certificate.py',
    'gh/gh_verification.py',
    'gh/ternary_verify.py',
    'gh/ternary_shifted_verify.py',
    'binomial/gh_prime_cubics_verify.py',
    'gh/gh_prime_quartics_verify.py',
]
if '--diagnostics' in sys.argv:
    SCRIPTS.append('root/check_prime_sections.py')

for relative in SCRIPTS:
    path = ROOT / relative
    if not path.is_file():
        raise FileNotFoundError(path)
    print('\n=== ' + relative + ' ===', flush=True)
    subprocess.run([sys.executable, str(path)], cwd=ROOT, check=True)
print('\nAll requested exact checks passed.', flush=True)
