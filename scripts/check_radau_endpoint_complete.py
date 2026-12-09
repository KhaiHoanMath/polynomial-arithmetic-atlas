#!/usr/bin/env python3
"""Exact finite inputs for the complete Gauss--Radau and azimuth-one Zernike proof.

The analytic inequalities and unbounded prime intervals are proved in the HTML
chapter. This verifier checks the finite partition, every modular factor and
every small-degree group witness using only Python's standard library.
"""
from pathlib import Path
from math import comb, factorial
from fractions import Fraction
import json

from check_lobatto_complete import prime, check_factorization


def coefficients(n):
    # P_n^(0,1)(1-2T), an affine transform of the Radau interior polynomial.
    return [(-1)**k * comb(n, k) * comb(n+k+1, k) for k in range(n+1)]


def resultant_criterion(n):
    m, delta = divmod(n, 2)
    if m < 1:
        return False
    z = 1
    for p in range(2, m+2):
        if prime(p):
            power = p
            while power*p <= 2*n+2:
                power *= p
            z *= power
    a = n if delta else 1
    d = n+1 if delta else 1
    return 4**n * a*a > 108*m*d*d*z*z


def check_irreducibility(data):
    expected = []
    counts = {'prime': 0, 'inequality': 0}
    for n in range(1, 220):
        if prime(n) or prime(n+1):
            counts['prime'] += 1
        elif resultant_criterion(n):
            counts['inequality'] += 1
        else:
            expected.append(n)
    assert counts == data['partition_counts'] == {'prime': 93, 'inequality': 102}
    assert expected == data['exceptions'] == [
        8, 9, 14, 15, 20, 21, 24, 25, 26, 27, 32, 33,
        34, 35, 38, 39, 44, 45, 48, 62, 63, 64, 65, 84]
    assert [r['n'] for r in data['irreducibility']] == expected
    reductions = factors = 0
    for record in data['irreducibility']:
        n = record['n']
        c = coefficients(n)
        possible = set(range(1, n//2+1))
        for row in record['rows']:
            degrees = check_factorization(c, row)
            sums = {0}
            for d in degrees:
                sums |= {a+d for a in sums}
            possible &= sums
            assert sorted(possible) == row['remaining']
            reductions += 1
            factors += len(degrees)
        assert not possible, (n, possible)
    print(f'Radau irreducibility: 93 Eisenstein cases, 102 exact inequalities, '
          f'24 remaining cases; {reductions} reductions and {factors} factors verified.',
          flush=True)


def check_groups(data):
    assert [r['n'] for r in data['groups']] == list(range(2, 14))+[19]
    reductions = 0
    for record in data['groups']:
        n = record['n']
        c = coefficients(n)
        ds = check_factorization(c, record['transposition'])
        assert ds.count(2) == 1 and all(d == 2 or d % 2 for d in ds)
        reductions += 1
        if n >= 4:
            assert check_factorization(c, record['long']) == [1, n-1]
            reductions += 1
    # These degrees use the unbounded wild-prime argument with explicit primes.
    covered = []
    for n in range(14, 37):
        if n == 19:
            continue
        ps = [p for p in range(3, n-2) if prime(p) and 3*p > 2*(n+1)]
        assert ps, n
        p = ps[0]
        assert 3*p > 2*(n+1) and p <= n-3
        assert p*p > 2*n+1
        covered.append((n, p))
    print(f'Radau groups: {reductions} verified modular witnesses; '
          f'{len(covered)} explicit wild-prime cases; n=1 is linear.', flush=True)


def check_constants_and_zernike():
    # Rational bounds used at m=110; monotonicity handles all larger m.
    assert 111 < 11**2
    assert sum(Fraction(11, 10)**k/factorial(k) for k in range(7)) > 3
    assert Fraction(8, 3)**6 > Fraction(704, 3)
    assert Fraction(220, 7) > Fraction(313, 10)
    # c=4/(3 sqrt(3)) > 3/4.
    assert Fraction(16, 27) > Fraction(9, 16)
    # Nagura at x=2(n+1)/3 starts at n=37; the upper end is below n-3.
    assert Fraction(2*38, 3) > 25
    assert Fraction(4*38, 5) <= 37-3
    # Zernike: a prime n+2<p<2n+2 gives a proper odd sign support.
    witnesses = []
    for n in range(2, 23):
        ps = [p for p in range(n+3, 2*n+2) if prime(p)]
        assert ps, n
        p = ps[0]
        ell = 2*n+2-p
        assert 1 <= ell < n and ell % 2 and 2*ell % p
        witnesses.append((n, p, ell))
    # Nagura at x=n+2 applies for n>=23, with 6(n+2)/5<2n+2.
    assert Fraction(6*(23+2), 5) < 2*23+2
    print('Infinite-range rational endpoint bounds and 21 small Zernike primes verified.',
          flush=True)


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root/'content/named-updates/2026-12-09-completions/radau-certificates.json').read_text())
    assert data['bounds'] == {'last_degree': 219,
                             'minimum_resultant_half_degree': 1,
                             'infinite_half_degree': 110}
    check_irreducibility(data)
    check_groups(data)
    check_constants_and_zernike()
