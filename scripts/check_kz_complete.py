#!/usr/bin/env python3
"""Offline exact finite checks for the complete Kaneko--Zagier theorem.

The mathematical proof is Nguyen-Dang, Arithmetic of Jacobi polynomials,
arXiv:2611.35364v1, Sections 2, 4, 5.1--5.2, 5.4 and Appendix B.
This Atlas runner uses verbatim verification files from the pinned companion
commit recorded in vendor/jacobi-4dcebb4/PROVENANCE.json.  It checks their
hashes before importing them.  The original source headers are preserved.

The four nonoverlapping phases check the small irreducibility range, the
exact logarithmic range, the infinite-cutoff constants, and the finite group
bridge.  The group bridge adds a direct even tame-cycle prime to each
Cullinan--Hajir prime-pair witness, independently of their discriminant
calculation.  The core prime-pair loop is adapted from the pinned upstream
check_galois_ranges.py; all mathematical credit remains with its author.

Dependencies: Python 3.10+ and python-flint==0.9.0.  No network access.
The optional --cross-check-logarithms runs the other, mathematically
independent implementation; it is not part of the default CI run because
the complete range has already been checked once in that run.
"""
from pathlib import Path
from bisect import bisect_right
from time import perf_counter
import argparse
import hashlib
import json
import sys


VENDOR = Path(__file__).resolve().parent / 'vendor' / 'jacobi-4dcebb4'
COMMIT = '4dcebb408099c46e16258b0129e8d108299f3a93'


def verify_sources():
    data = json.loads((VENDOR / 'PROVENANCE.json').read_text())
    assert data['commit'] == COMMIT
    for row in data['files']:
        raw = (VENDOR / row['path']).read_bytes()
        assert len(raw) == row['bytes'], row['path']
        assert hashlib.sha256(raw).hexdigest() == row['sha256'], row['path']
    print(f'Checked {len(data["files"])} upstream file hashes at {COMMIT}.', flush=True)


def small_irreducibility():
    import check_kaneko_zagier_irreducibility as source
    reductions = sum(source.verify_small(n, lam, mu)
                     for n in range(1, 1810)
                     for lam in (-1, 1) for mu in (-1, 1))
    assert reductions == 15930
    print('Irreducibility: all 7,236 cases n=1..1809 passed; '
          '15,930 finite-field reductions.', flush=True)


def exact_inequalities():
    import check_appendix_b_independent as source
    assert (source.FIRST, source.CUTOFF, source.LAST) == (1810, 8333, 250000)
    source.main()


def cutoff_constants():
    import check_cutoff_constants as source
    source.section_five()
    source.appendix_b()
    print('Verified rational constants for both infinite cutoffs.', flush=True)


def finite_groups():
    import check_galois_ranges as source
    maximum = 999999
    assert source.MAX_DEGREE == maximum
    assert source.PARAMETERS == {1: (-1, -1), 5: (1, -1), 7: (-1, 1), 11: (1, 1)}
    prime = source.sieve(12*maximum + 11)
    primes = [p for p in range(maximum+1) if prime[p]]
    exceptions = set()
    for n in range(1, maximum+1):
        start = bisect_right(primes, n//2)
        for e in source.PARAMETERS:
            index = 12*n + e
            i = start
            while primes[i] < n-2:
                q = primes[i]
                p = index-6*q
                if prime[p]:
                    r = e-6
                    k = n+1-q
                    assert n < p and 2*q > n and q < n-2
                    assert 1 <= k <= n and p == 6*(n+k)+r
                    assert 3*n+1 < p and 12*n+r < 2*p
                    # A second local prime produces a single even cycle.
                    for length in range(2, n+1, 2):
                        sign_prime = index-6*length
                        if prime[sign_prime]:
                            assert 3*n+1 < sign_prime and 12*n+r < 2*sign_prime
                            assert length < sign_prime
                            break
                    else:
                        raise AssertionError(('no odd-permutation prime', e, n))
                    break
                i += 1
            else:
                exceptions.add((e, n))
    trivial = {(e, n) for e in source.PARAMETERS for n in (1, 2)}
    assert trivial <= exceptions
    remaining = exceptions-trivial
    source.check_small_cases('kz_small_galois_primes.txt', remaining,
                            lambda e, n: source.coefficients(n, *source.PARAMETERS[e]), prime)
    assert (len(exceptions), len(remaining)) == (51, 43)
    print('Groups: 3,999,945 prime-pair and even-cycle cases; 8 linear/quadratic '
          'cases; 43 squarefree Frobenius cases.', flush=True)


def cross_check():
    import appendix_b
    appendix_b.verify_range(1810, 250000)


def main():
    if not __debug__:
        raise SystemExit('Run without -O: every exact assertion is required.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, help='write measured per-phase timings as JSON')
    parser.add_argument('--cross-check-logarithms', action='store_true')
    args = parser.parse_args()
    verify_sources()
    sys.path.insert(0, str(VENDOR / 'verification'))
    phases = [('small_irreducibility', small_irreducibility),
              ('exact_inequalities', exact_inequalities),
              ('cutoff_constants', cutoff_constants),
              ('finite_groups', finite_groups)]
    if args.cross_check_logarithms:
        phases.append(('independent_logarithm_cross_check', cross_check))
    times = {}
    total = perf_counter()
    for name, fn in phases:
        start = perf_counter()
        fn()
        times[name] = round(perf_counter()-start, 6)
        print(f'{name}: {times[name]:.3f} seconds', flush=True)
    times['total_seconds'] = round(perf_counter()-total, 6)
    times['source_commit'] = COMMIT
    times['python'] = sys.version
    import flint
    times['python_flint'] = flint.__version__
    print(f'Complete Kaneko--Zagier replay passed in {times["total_seconds"]:.3f} seconds.', flush=True)
    if args.report:
        args.report.write_text(json.dumps(times, indent=2)+'\n')


if __name__ == '__main__':
    main()
