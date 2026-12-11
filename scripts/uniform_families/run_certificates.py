#!/usr/bin/env python3
"""Replay the finite proof inputs and diagnostics of the uniform-family edition.

Each suite retains its own documented mathematical scope. Successful finite
checks do not replace any infinite-range argument in the proof chapters.
Generated reports are confined to temporary directories.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent


def run(path, cwd=None, arguments=()):
    started = time.monotonic()
    result = subprocess.run([sys.executable, '-B', str(path), *arguments],
                            cwd=cwd, text=True, capture_output=True)
    if result.returncode:
        print(result.stdout[-12000:], file=sys.stderr)
        print(result.stderr[-12000:], file=sys.stderr)
        raise RuntimeError(f'Failed: {path.name} (exit {result.returncode})')
    seconds = round(time.monotonic() - started, 3)
    print(f'PASS {path.name} ({seconds:.3f} seconds)', flush=True)
    return {'program': path.name, 'status': 'PASS', 'seconds': seconds}


def algebraic():
    folder = HERE / 'algebraic'
    manifest = json.loads((folder / 'input-manifest.json').read_text())
    results = []
    with tempfile.TemporaryDirectory(prefix='atlas-uniform-algebraic-') as tmp:
        work = Path(tmp)
        for item in manifest['files']:
            data = (folder / item['path']).read_bytes()
            if hashlib.sha256(data).hexdigest() != item['sha256']:
                raise ValueError('Algebraic source hash mismatch: ' + item['path'])
            (work / item['path']).write_bytes(data)
        for item in manifest['files']:
            results.append(run(work / item['path'], cwd=work))
    return results


def dynamics():
    folder = HERE / 'dynamics'
    with tempfile.TemporaryDirectory(prefix='atlas-uniform-dynamics-') as tmp:
        work = Path(tmp)
        shutil.copy2(folder / 'check_portraits.py', work)
        result = run(work / 'check_portraits.py', cwd=work)
        if (work / 'portrait_certificates.json').read_bytes() != (folder / 'portrait_certificates.json').read_bytes():
            raise ValueError('Portrait finite certificates changed')
    return [result]


def main():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise RuntimeError('Mathematical checks require assertions; disable Python optimization.')
    choices = ('laguerre', 'algebraic', 'necklace', 'sparse', 'dynamics', 'structural')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--suite', choices=choices, action='append', help='Select a suite; repeat for several. Default: all.')
    args = parser.parse_args()
    results = {}
    for suite in args.suite or choices:
        print('Checking ' + suite, flush=True)
        if suite == 'algebraic':
            results[suite] = algebraic()
        elif suite == 'dynamics':
            results[suite] = dynamics()
        elif suite == 'sparse':
            with tempfile.TemporaryDirectory(prefix='atlas-uniform-sparse-') as tmp:
                results[suite] = [run(HERE / 'sparse/replay.py', cwd=tmp,
                                     arguments=('--output', str(Path(tmp) / 'report.json')))]
        else:
            paths = {
                'laguerre': HERE / 'laguerre/run_certificates.py',
                'necklace': HERE / 'necklace/run_diagnostics.py',
                'structural': HERE / 'check_structural_examples.py',
            }
            results[suite] = [run(paths[suite], cwd=HERE)]
    print(json.dumps({'status': 'PASS', 'suites': results}, indent=2))


if __name__ == '__main__':
    main()
