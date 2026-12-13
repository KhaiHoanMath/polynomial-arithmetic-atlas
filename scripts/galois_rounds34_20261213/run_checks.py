#!/usr/bin/env python3
"""Replay supplied exact programs in temporary copies of immutable originals."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INPUTS = HERE / 'inputs'
PROVENANCE = ROOT / 'literature/manuscripts/2026-12-13-rounds34/attachment-provenance.json'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--suite', choices=['all', 'rank-one', 'round3', 'round4'], default='all')
    parser.add_argument('--check-sources', action='store_true', help='Check immutable originals only.')
    parser.add_argument('--report', type=Path, help='Write execution metadata and output fingerprints.')
    args = parser.parse_args()
    provenance = json.loads(PROVENANCE.read_text())
    for item in provenance['retained_files']:
        path = ROOT / item['path']
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
            raise ValueError('Retained original changed: ' + item['path'])
    print(f"Verified {len(provenance['retained_files'])} immutable source/certificate files.", flush=True)
    if args.check_sources:
        return
    manifest = json.loads((HERE / 'checks.json').read_text())
    listed = {item['path'] for item in manifest['checks']}
    actual = {str(path.relative_to(INPUTS)) for path in INPUTS.rglob('*.py')}
    if listed != actual:
        raise ValueError('Verification inventory differs: ' + str(listed ^ actual))
    selected = [item for item in manifest['checks']
                if args.suite == 'all' or item['path'].startswith(args.suite + '/')]
    results = []
    with tempfile.TemporaryDirectory(prefix='atlas-rounds34-checks-') as directory:
        temporary = Path(directory) / 'inputs'
        shutil.copytree(INPUTS, temporary)
        for item in selected:
            print('\n' + item['role'] + ': ' + item['path'], flush=True)
            start = time.monotonic()
            program = temporary / item['path']
            process = subprocess.run([sys.executable, '-B', str(program)],
                                     cwd=program.parent, text=True,
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            print(process.stdout, end='', flush=True)
            results.append({'path': item['path'], 'role': item['role'],
                            'seconds': round(time.monotonic() - start, 3),
                            'exit_code': process.returncode,
                            'stdout_sha256': hashlib.sha256(process.stdout.encode()).hexdigest()})
            if args.report:
                args.report.parent.mkdir(parents=True, exist_ok=True)
                args.report.write_text(json.dumps(results, indent=2) + '\n')
            if process.returncode:
                raise RuntimeError('Exact check failed: ' + item['path'])
    print(f'\nAll {len(results)} exact programs passed in temporary copies.', flush=True)
    print('Infinite scopes use the written proofs; finite proof inputs and diagnostics remain distinct.', flush=True)


if __name__ == '__main__':
    main()
