#!/usr/bin/env python3
"""Replay finite identities and examples supporting the omitted-family notes.

The infinite theorems depend on the written proofs, not these finite checks.
No network access or external algebra system is used. Python and SymPy suffice.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SUITES = [
    ('check_omitted_elimination_examples.py', True),
    ('check_daubechies_prime_degree_examples.py', True),
    ('verify_analysis_dynamics.py', True),
    ('verify_combinatorics_omissions.py', False),
    ('verify_beta_audit.py', False),
    ('check_semaev_hafnians.py', False),
    ('verify_rational_torus_thue_audit.py', False),
]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    reports = []
    with tempfile.TemporaryDirectory(prefix='atlas-omitted-checks-') as directory:
        for filename, writes_json in SUITES:
            target = Path(directory)/(Path(filename).stem+'.json')
            command = [sys.executable, '-B', str(HERE/filename)]
            if writes_json:
                command += ['--output', str(target)]
            result = subprocess.run(command, cwd=HERE, text=True, capture_output=True)
            if result.returncode:
                sys.stderr.write(result.stdout+result.stderr)
                raise SystemExit(f'{filename} failed with exit status {result.returncode}')
            report = json.loads(target.read_text() if writes_json else result.stdout)
            status = report.get('status', report.get('checks', {}).get('status'))
            if status not in ('passed', 'all exact checks passed'):
                raise SystemExit(f'{filename}: missing successful certificate status: {status!r}')
            reports.append({'script': filename, 'status': 'passed'})
            print(f'PASS {filename}', flush=True)
    report = {'status':'passed', 'suites':reports,
              'scope':'Exact finite identities, coefficient normalizations and stated examples. General theorems use the written proofs.'}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2)+'\n')
    print(f'All {len(reports)} omitted-family certificate suites passed.')

if __name__ == '__main__':
    main()
