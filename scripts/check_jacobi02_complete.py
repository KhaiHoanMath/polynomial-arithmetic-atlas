#!/usr/bin/env python3
"""Exact finite bridge for P_n^(2,0) and the azimuth-two Zernike family.

The accompanying proof treats the infinite ranges analytically. This program
uses only the Python standard library to verify every remaining factor-degree
certificate, group witness, and small norm/discriminant comparison.
"""
from fractions import Fraction
from math import comb
from pathlib import Path
import json

from check_lobatto_complete import prime, check_factorization


def coefficients(n):
    return [(-1)**j*comb(n,j)*comb(n+j+2,j) for j in range(n+1)]


def resultant_criterion(n):
    m, delta = divmod(n, 2)
    if m < 1:
        return False
    z = 1
    for p in range(2, m+2):
        if prime(p):
            power = p
            while power*p <= 2*n+3:
                power *= p
            z *= power
    return 729*4**n*(n if delta else 1)**2 > 200000*m*(m+1)**2*z*z


def valuation(n, p):
    assert n > 0 and prime(p)
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def discriminant_valuation(n, p):
    # The rational Jacobi discriminant; affine/scalar normalization only
    # changes its valuation by an even integer.
    return -n*(n-1)*(p == 2) + sum(
        (2*h-2*n+1)*valuation(h,p)
        + (h-1)*valuation(h+2,p)
        + (n-h)*valuation(n+h+2,p)
        for h in range(1,n+1))


def norm_valuation(n, p):
    # Product of the squares of one root from each opposite pair.
    return (2*sum(valuation(i,p) for i in range(1,n+3))
            - (p == 2) - sum(valuation(i,p) for i in range(1,2*n+3)))


def check_irreducibility(data):
    counts = {'linear':0, 'prime':0, 'inequality':0}
    residual = []
    for n in range(1,300):
        if n == 1:
            counts['linear'] += 1
        elif (prime(n) and n > 2) or prime(n+2):
            counts['prime'] += 1
        elif resultant_criterion(n):
            counts['inequality'] += 1
        else:
            residual.append(n)
    assert counts == data['partition_counts'] == {
        'linear':1, 'prime':102, 'inequality':148}
    assert residual == data['exceptions']
    assert [r['n'] for r in data['irreducibility']] == residual
    reductions = factors = 0
    for record in data['irreducibility']:
        n = record['n']
        possible = set(range(1,n//2+1))
        for row in record['rows']:
            degrees = check_factorization(coefficients(n), row)
            sums = {0}
            for d in degrees:
                sums |= {a+d for a in sums}
            possible &= sums
            assert sorted(possible) == row['remaining']
            reductions += 1
            factors += len(degrees)
        assert not possible, (n,possible)
    assert len(residual) == 48
    print(f'Jacobi (2,0) irreducibility: 1 linear, 102 Eisenstein, '
          f'148 exact inequalities; {len(residual)} remaining degrees, '
          f'{reductions} reductions and {factors} factors verified.', flush=True)


def check_groups(data):
    small = []
    wild = []
    for n in range(2,36):
        ps = [p for p in range(3,n-2) if prime(p) and 3*p > 2*(n+2)]
        if ps:
            p = ps[0]
            assert p <= n-3
            assert discriminant_valuation(n,p) == p
            assert norm_valuation(n,p) % 2 == 0
            wild.append((n,p))
        else:
            small.append(n)
    assert [r['n'] for r in data['groups']] == small
    count = 0
    for record in data['groups']:
        n = record['n']
        ds = check_factorization(coefficients(n), record['transposition'])
        assert ds.count(2) == 1 and all(d == 2 or d % 2 for d in ds)
        count += 1
        if n >= 4:
            assert check_factorization(coefficients(n), record['long']) == [1,n-1]
            count += 1
    print(f'Jacobi (2,0) groups: {count} modular witnesses and '
          f'{len(wild)} explicit wild-prime cases verified.', flush=True)


def check_zernike_and_constants(data):
    records = data['norm_discriminant_witnesses']
    assert [r['n'] for r in records] == list(range(3,36))
    for row in records:
        n, p = row['n'], row['p']
        nv = norm_valuation(n,p)
        dv = discriminant_valuation(n,p)
        assert nv == row['norm_valuation']
        assert dv == row['discriminant_valuation']
        assert (nv-dv) % 2
    # Odd n needs a proper even sign vector in addition to the odd vector.
    witnesses = []
    for n in range(3,22,2):
        ps = [p for p in range(n+4,2*n+3) if prime(p)]
        assert ps,n
        p = ps[0]
        ell = 2*n+3-p
        assert 0 < ell < n and ell % 2 == 0 and 2*ell % p
        witnesses.append((n,p,ell))
    # c=27/(25sqrt(5))>12/25, hence gamma>6/(25sqrt(m)).
    assert Fraction(729,3125) > Fraction(144,625)
    # Exact rational endpoint of the infinite resultant bound, m=150.
    assert 152 < 13**2
    assert Fraction(8,3)**12 > 65000
    assert Fraction(300,7) > Fraction(417,10)
    # Nagura x=2(n+2)/3 covers the quotient groups from n=36.
    assert Fraction(2*(36+2),3) > 25
    assert Fraction(4*(36+2),5) < 36-3
    # For odd n>=23, Nagura x=n+3 covers the sign-vector interval.
    assert 23+3 > 25
    assert Fraction(6*(23+3),5) < 2*23+3
    print(f'Zernike azimuth two: {len(records)} norm/discriminant comparisons '
          f'and {len(witnesses)} odd-degree prime intervals verified; '
          'infinite endpoint inequalities verified.', flush=True)


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root/'content/named-updates/2026-12-09-completions/jacobi02-certificates.json').read_text())
    assert data['bounds'] == {'last_degree':299,'infinite_half_degree':150}
    check_irreducibility(data)
    check_groups(data)
    check_zernike_and_constants(data)
