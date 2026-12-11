#!/usr/bin/env python3
"""Replay the three recovered sparse-family diagnostics in a temporary directory.

The preserved programs and their original expected outputs are not modified.
This runner checks source hashes and compares generated JSON structurally.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise RuntimeError('Mathematical checks require assertions; disable Python optimization.')
    here=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=here/'replay-results.json')
    args=parser.parse_args()
    manifest=json.loads((here/'provenance.json').read_text())
    for entry in manifest['files']:
        path=here/entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==entry['sha256'],path
    scripts=['verify_periodic_stern','verify_quadratic_trace_lucas','verify_integer_quartic_octic']
    report=[]
    with tempfile.TemporaryDirectory(prefix='atlas-sparse-replay-') as folder:
        work=Path(folder)
        for stem in scripts:
            shutil.copyfile(here/'source'/f'{stem}.py',work/f'{stem}.py')
        for stem in scripts:
            completed=subprocess.run([sys.executable,str(work/f'{stem}.py')],cwd=work,text=True,capture_output=True,timeout=600)
            if completed.returncode:
                raise RuntimeError(f'{stem} failed:\n{completed.stdout}\n{completed.stderr}')
            generated=json.loads((work/f'{stem}.json').read_text())
            expected=json.loads((here/'expected'/f'{stem}.json').read_text())
            assert generated==expected,f'{stem}: replay differs from original JSON'
            row={'script':stem+'.py','status':'PASS','matches_archived_output':True}
            if stem=='verify_periodic_stern':
                row.update({'word_matrices':len(generated['transfer_matrices']),'transfer_identities':generated['transfer_identity_checks'],'factorization_and_square_composition_identities':generated['factorization_identity_checks'],'finite_field_certificates':len(generated['small_irreducibility_certificates'])})
            elif stem=='verify_quadratic_trace_lucas':
                row.update({'total_checks':generated['total_checks'],'checks_by_kind':generated['checks_by_kind']})
            else:
                row.update({'integer_parameter_range':generated['integer_parameter_range'],'complete_factorization_checks':generated['complete_factorization_checks'],'exact_product_checks':generated['exact_product_checks']})
            report.append(row)
            print(json.dumps(row),flush=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps({'status':'PASS','source_hashes_verified':True,'results':report,'scope':'Finite diagnostics only. The general two-integer quartic classification is not a parameter sweep in these programs. The infinite conclusions rely on the written proofs.'},indent=2)+'\n')


if __name__=='__main__':
    main()
