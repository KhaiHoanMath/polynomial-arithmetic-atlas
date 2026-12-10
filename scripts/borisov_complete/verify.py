"""Verify all numerical steps used in both manuscripts with standard Python."""
from pathlib import Path
import subprocess
import sys


def run():
    if not __debug__:
        raise SystemExit('Please run with assertions enabled (no -O).')
    root = Path(__file__).resolve().parent
    commands = [
        ('Independent rational bounds for irreducibility', 'abc_irr_constants.py'),
        ('Block bounds and power-of-two sieve', 'power_two.py'),
        ('Low-degree classification and both sextics', 'small_check.py'),
        ('Independent dyadic block enumeration', 'abc-galois-dyadic.py'),
        ('Companion irreducibility computations', 'companion/check.py'),
    ]
    for j, (name, filename) in enumerate(commands, 1):
        print(f'[{j}/{len(commands)}] {name}', flush=True)
        source = root / filename
        subprocess.run([sys.executable, '-B', '-S', source.name],
                       cwd=source.parent, check=True)
    print('PASS. All required computational checks in both manuscripts succeeded.')


if __name__ == '__main__':
    run()
