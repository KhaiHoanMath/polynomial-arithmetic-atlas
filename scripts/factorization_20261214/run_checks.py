#!/usr/bin/env python3
"""Check retained uploads and replay exact finite proof diagnostics safely."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'literature/manuscripts/2026-12-14-factorization'
REVIEW = ROOT / 'literature/reviews/2026-12-14-factorization-integration'


def main():
    manifest = json.loads((SOURCE / 'source-manifest.json').read_text())
    for record in manifest['files']:
        data = (SOURCE / record['path']).read_bytes()
        assert len(data) == record['bytes'], record['path']
        assert hashlib.sha256(data).hexdigest() == record['sha256'], record['path']
    print(f"Verified {len(manifest['files'])} immutable uploaded text files.", flush=True)
    checks = [
        ROOT / 'scripts/factorization_20261214/verify_littlewood_code.py',
        SOURCE / 'research-factorization/arithmetic/verify_littlewood_obstructions.py',
        SOURCE / 'research-factorization/combinatorial/verify_deterministic_barriers.py',
        REVIEW / 'lt-all-pairs-checks.py',
    ]
    with tempfile.TemporaryDirectory(prefix='atlas-factorization-') as directory:
        for source in checks:
            target = Path(directory) / source.name
            shutil.copyfile(source, target)
            print('Checking ' + str(source.relative_to(ROOT)), flush=True)
            subprocess.run([sys.executable, '-B', str(target)], cwd=directory,
                           check=True, timeout=300)
            if source.name == 'verify_littlewood_obstructions.py':
                expected = json.loads(source.with_suffix('.json').read_text())
                actual = json.loads(target.with_suffix('.json').read_text())
                assert actual == expected, 'Uploaded exact sign-count certificate changed'
            if source.name == 'lt-all-pairs-checks.py':
                expected = json.loads(source.with_suffix('.json').read_text())
                actual = json.loads(target.with_suffix('.json').read_text())
                assert actual == expected, 'LT finite factorization certificate changed'
    print('All four exact diagnostic programs passed. The infinite ranges are established by the written proofs.', flush=True)


if __name__ == '__main__':
    main()
