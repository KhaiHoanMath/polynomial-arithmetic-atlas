#!/usr/bin/env python3
"""Replay retained exact proof certificates and clearly labeled diagnostics.

Each original verifier runs in a fresh temporary copy so that regenerating a
certificate cannot silently replace the input of a later independent replay.
This is an audit of algebraic steps and finite exceptional cases. Uniform
conclusions additionally depend on the published and written proofs.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CONTENT = ROOT / 'content/named-updates/2026-12-13-complete-families'
VERIFICATION = HERE / 'verification'
JOBS = [
 ('weighted-quintic', 'round1/verification/verify_weighted_divisor_quintic.py', 'Exact discriminant, wild-pair quadratic residues and conductor example; the all-weight proof is in the note.'),
 ('hahn-universal-certificates', 'round2/round2_root/verify_hahn_certificate_elementary.py', 'Independent reconstruction of all 13 universal discriminant/Bezout certificates; exact bounded integer arithmetic.'),
 ('meixner-universal-certificates', 'round2/round2_root/verify_meixner_integer_certificates.py', 'Independent reconstruction of the three exceptional perfect-power-fiber certificates.'),
 ('positive-q-identities', 'round2/round2_root/verify_positive_q_families.py', 'Exact finite-sum identities, special fibers and Wall transformations in the documented diagnostic ranges.'),
 ('q-hahn-identities', 'round2/round2_arithmetic/verify_q_hahn_positive.py', 'Exact small-cutoff grid factorizations, normalizations and private-pole identities.'),
 ('q-hahn-endpoint', 'round2/round2_generic/verify_q_hahn_endpoint.py', 'Exact endpoint private-zero and transformed-fiber identities.'),
 ('weighted-prime-step-identities', 'round2/round2_arithmetic/verify_weighted_prime_steps.py', 'Exact cubic-resultant and local parity identities with representative signed congruence checks.'),
 ('meixner-six-shape-identities', 'round2/round2_generic/verify_meixner_integer_shapes.py', 'Exact polynomial certificates and reduction identities; the prime scan through 2000 is a diagnostic alongside the interval proof.'),
 ('meixner-complex-shift-certificates', 'round2/round2_generic/verify_meixner_all_shifts.py', 'Exact bivariate resultant certificates, uniform in the positive shape and nongrid shift, for degrees 2,3,4.'),
 ('hahn-wilson-identities', 'round2/classical_completion/verify_hahn_wilson.py', 'Exact recurrence, finite-sum, degree-drop and explicit split-exception identities.'),
 ('hahn-sum-two-identities', 'round2/round2_classical/verify_sigma_two_prime_lemma.py', 'Exact modular first-order terms, odd-valuation identities and a direct Bezout replay.'),
 ('balanced-hahn-identities', 'round1/verification/verify_balanced_extra.py', 'Exact earlier balanced-shape identities and squarefree discriminants in the recorded ranges.'),
]
DIAGNOSTICS = [
 ('meixner-seed-identities-and-numerics', 'round2/generic_completion/verify_meixner_positive.py', 'Exact differential and finite-sum identities, followed by explicitly numerical integral and collision diagnostics. The numerical part is not a proof.'),
]

def source_fidelity() -> int:
    manifest = json.loads((CONTENT / 'retained-originals.json').read_text())
    for item in manifest['files']:
        path = ROOT / item['path']
        got = hashlib.sha256(path.read_bytes()).hexdigest()
        if got != item['sha256']:
            raise AssertionError(f"Retained source differs from archive bytes: {item['path']}")
    scope = json.loads((CONTENT / 'source/round2/output/atlas_round2_scope_manifest_2026-12-13.json').read_text())
    for result in scope['results']:
        for item in result['proof_sources']:
            path = CONTENT / 'source/round2' / item['path']
            if hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
                raise AssertionError(f"Scope-manifest proof hash mismatch: {item['path']}")
    mapping = json.loads((CONTENT / 'scope-map.json').read_text())
    ids = {r['result_id'] for r in scope['results']}
    mapped = {r['sourceResultId'] for r in mapping['results']}
    if mapped != ids:
        raise AssertionError(f'Scope mapping differs: {sorted(ids ^ mapped)}')
    for result in mapping['results'] + mapping['additionalDeductions']:
        for slug in result['proofs']:
            if not (CONTENT / f'{slug}.html').is_file():
                raise AssertionError(f'Missing mapped proof: {slug}')
    return len(manifest['files'])

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-sources', action='store_true', help='check byte fidelity and complete scope mapping, without replay')
    parser.add_argument('--diagnostics', action='store_true', help='also run the explicitly numerical Meixner diagnostics')
    parser.add_argument('--only', help='run jobs whose names contain this substring')
    parser.add_argument('--report', type=Path, help='write a JSON audit log at this path')
    parser.add_argument('--list', action='store_true')
    args = parser.parse_args()
    jobs = JOBS + (DIAGNOSTICS if args.diagnostics else [])
    if args.only:
        jobs = [j for j in jobs if args.only in j[0]]
        if not jobs:
            parser.error('No matching verifier')
    if args.list:
        for name, path, scope in jobs:
            print(f'{name}: {path}\n  {scope}')
        return 0
    count = source_fidelity()
    print(f'PASS source fidelity: {count} original assets and all 22 round2 result scopes', flush=True)
    from render_sources import check_rendered_math
    bracket_count = check_rendered_math()
    print(f'PASS rendered source fidelity: {bracket_count} leading-bracket displays across 22 notes', flush=True)
    if args.check_sources:
        return 0
    versions = {p: importlib.metadata.version(p) for p in ['sympy', 'python-flint', 'numpy', 'mpmath']}
    report = dict(statement='Exact certificates and identities were replayed. Finite and numerical diagnostics do not prove unbounded mathematical claims.', source_assets=count, python=sys.version.split()[0], dependencies=versions, jobs=[])
    failures = 0
    for name, relative, scope in jobs:
        start = time.monotonic()
        with tempfile.TemporaryDirectory(prefix='atlas-complete-family-') as temp:
            copy = Path(temp) / 'verification'
            shutil.copytree(VERIFICATION, copy)
            result = subprocess.run([sys.executable, str(copy / relative)], cwd=copy, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600)
        elapsed = round(time.monotonic() - start, 3)
        row = dict(name=name, scope=scope, returncode=result.returncode, seconds=elapsed, output=result.stdout)
        report['jobs'].append(row)
        print(f'{"PASS" if result.returncode == 0 else "FAIL"} {name} ({elapsed}s)', flush=True)
        if result.returncode:
            failures += 1
            print(result.stdout, file=sys.stderr)
    report['all_passed'] = not failures
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(f'{len(jobs)-failures}/{len(jobs)} verification jobs passed.', flush=True)
    return bool(failures)

if __name__ == '__main__':
    raise SystemExit(main())
