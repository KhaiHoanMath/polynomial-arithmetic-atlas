"""Replay the exact finite inputs to the audited Kaneko–Zagier theorem.

All source files are pinned to the author-owned Jacobi repository.  The
unbounded degree ranges are proved in the accompanying mathematical note.
"""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


def main():
    if not __debug__:
        raise SystemExit('Run without -O: the source verifiers use assertions.')
    directory = Path(__file__).resolve().parent / 'kaneko_zagier'
    provenance = json.loads((directory / 'provenance.json').read_text())
    for name, expected in provenance['files_sha256'].items():
        actual = sha256((directory / name).read_bytes()).hexdigest()
        if actual != expected:
            raise SystemExit(f'Pinned verification source changed: {name}')
    print('Verified all eight pinned source digests.', flush=True)
    for name in (
        'check_kaneko_zagier_irreducibility.py',
        'appendix_b.py',
        'check_appendix_b_independent.py',
        'check_cutoff_constants.py',
        'check_galois_ranges.py',
    ):
        print(f'Checking {name}', flush=True)
        subprocess.run([sys.executable, str(directory / name)], check=True)
    print('All finite inputs to the complete Kaneko–Zagier proof verified.', flush=True)


if __name__ == '__main__':
    main()
