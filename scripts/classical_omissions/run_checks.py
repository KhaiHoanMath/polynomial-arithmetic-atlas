#!/usr/bin/env python3
"""Replay exact finite diagnostics for the classical-omissions continuation.

The infinite theorems use the written proofs. Scripts run in an isolated
temporary directory, so no workspace path or network access is required.
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SUITES = [
    ('check_finite_invariant_examples.py', 'finite_invariant_examples.json'),
    ('check_witt_eliminants.py', 'witt_eliminant_examples.json'),
    ('verify_folding.py', 'folding_certificates.json'),
    ('verify_general_folding_frobenius.py', 'general_folding_frobenius_certificates.json'),
    ('verify_affine_coxeter.py', 'affine_coxeter_certificates.json'),
    ('check_round2_combinatorics.py', 'check_round2_combinatorics_output.json'),
    ('check_redei_q_examples.py', 'redei_q_examples.json'),
    ('check_orthogonal.py', 'orthogonal_certificate.json'),
    ('check_group_determinants.py', 'check_group_determinants.json'),
    ('check_norm_algebras.py', 'norm_algebra_certificate.json'),
]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    results = []
    with tempfile.TemporaryDirectory(prefix='atlas-classical-checks-') as raw:
        for filename, reportname in SUITES:
            directory = Path(raw)/Path(filename).stem
            directory.mkdir()
            script = directory/filename
            shutil.copyfile(HERE/filename, script)
            result = subprocess.run([sys.executable, '-B', str(script)], cwd=directory,
                                    text=True, capture_output=True)
            if result.returncode:
                sys.stderr.write(result.stdout + result.stderr)
                raise SystemExit(f'{filename} failed with exit status {result.returncode}')
            report = json.loads((directory/reportname).read_text())
            if str(report.get('status', '')).lower() in ('failed', 'failure', 'error'):
                raise SystemExit(f'{filename}: unsuccessful report')
            if not report:
                raise SystemExit(f'{filename}: empty report')
            results.append({'script': filename, 'status': 'passed', 'report': reportname})
            print(f'PASS {filename}', flush=True)
    report = {'status': 'passed', 'suites': results,
              'scope': 'Exact finite identities, orbit actions and normalization diagnostics; general claims rely on the complete proofs.'}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + '\n')
    print(f'All {len(results)} classical-omissions suites passed.')

if __name__ == '__main__':
    main()
