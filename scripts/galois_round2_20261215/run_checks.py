#!/usr/bin/env python3
"""Replay the dossier's mathematical certificates in isolated temporary copies."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / 'literature/manuscripts/2026-12-15-galois-round2'
HASHES = ROOT / 'literature/reviews/2026-12-15-galois-round2-source-hashes.json'


def check_sources():
    records = json.loads(HASHES.read_text())
    for record in records:
        path = ROOT / record['file']
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
            raise ValueError('Retained original changed: ' + record['file'])
    print('Verified', len(records), 'immutable uploaded source files.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-sources', action='store_true')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    check_sources()
    manifest = json.loads((HERE / 'checks.json').read_text())
    actual = {str(p.relative_to(SOURCE)) for p in SOURCE.rglob('*.py')
              if p.name.startswith(('verify_', 'audit_', 'independent_', 'explicit_'))}
    listed = {item['path'] for item in manifest['checks']}
    excluded = {item['path'] for item in manifest['excluded']}
    duplicates = {item['path'] for item in manifest['duplicates']}
    if actual != listed | excluded | duplicates:
        raise ValueError('Incomplete certificate inventory: ' + str(actual ^ (listed | excluded | duplicates)))
    for item in manifest['duplicates']:
        if (SOURCE / item['path']).read_bytes() != (SOURCE / item['identicalTo']).read_bytes():
            raise ValueError('Certificate is no longer identical: ' + item['path'])
    if args.check_sources:
        return
    reports = []
    with tempfile.TemporaryDirectory(prefix='atlas-galois-round2-checks-') as directory:
        temporary = Path(directory) / 'sources'
        shutil.copytree(SOURCE, temporary)
        for item in manifest['checks']:
            program = temporary / item['path']
            print('Checking ' + item['path'], flush=True)
            start = time.monotonic()
            result = subprocess.run([sys.executable, '-B', str(program)],
                                    cwd=program.parent, text=True, capture_output=True,
                                    timeout=900)
            print(result.stdout, end='', flush=True)
            if result.stderr:
                print(result.stderr, end='', file=sys.stderr, flush=True)
            reports.append({'path': item['path'], 'role': item['role'],
                            'seconds': round(time.monotonic()-start, 3),
                            'exit_code': result.returncode,
                            'stdout_sha256': hashlib.sha256(result.stdout.encode()).hexdigest()})
            if args.report:
                args.report.parent.mkdir(parents=True, exist_ok=True)
                args.report.write_text(json.dumps(reports, indent=2) + '\n')
            result.check_returncode()
    print('All', len(reports), 'distinct mathematical programs passed.', flush=True)
    print('The written proofs, not finite samples, establish the unbounded scopes.', flush=True)


if __name__ == '__main__':
    main()
