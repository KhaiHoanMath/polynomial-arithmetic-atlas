"""Check every computational part with the Python standard library.

From this directory, run: python -B -S check.py
This verifies the computational steps described in the manuscript.
It uses no stored arithmetic results and leaves the source directory unchanged.
"""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled and without -O.")
    root = Path(__file__).resolve().parent
    with TemporaryDirectory() as td:
        work = Path(td)
        # No reference logs or prior conclusions are transferred.
        for name in ('verification', 'dyadic', 'replay'):
            target = work / name
            target.mkdir()
            for src in (root / name).glob('*.py'):
                shutil.copyfile(src, target / src.name)
        for name in ('independent_finite.py', 'replay/splits.txt.gz'):
            shutil.copyfile(root / name, work / name)

        def run(*args):
            command = [sys.executable, '-B', '-S', *args]
            print('Running', ' '.join(args), flush=True)
            subprocess.run(command, cwd=work, check=True)

        # Rational series for the boundary and dyadic enclosures for the tail.
        run('dyadic/check_dyadic.py', 'verification', 'tail')
        # A separate integer enumeration, independent of bitset generation.
        run('independent_finite.py')
        # Check each split over the rationals and recompute every exclusion.
        run('replay/replay.py')
    print('PASS. Constants, finite degrees and all interval exclusions checked.')


if __name__ == '__main__':
    main()
