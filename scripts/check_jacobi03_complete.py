#!/usr/bin/env python3
"""Exact finite bridge for P_n^(3,0) and all azimuth-three Zernike residuals."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json

from check_lobatto_complete import prime, check_factorization


def coefficients(n):
    return [(-1)**j*comb(n,j)*comb(n+j+3,j) for j in range(n+1)]


def resultant_criterion(n):
    m, delta = divmod(n,2)
    if m < 1:
        return False
    z = 1
    for p in range(2,m+4):
        if prime(p):
            power = p
            while power*p <= 2*n+4:
                power *= p
            z *= power
    a = n*(m+3) if delta else n-1
    d = (m+1)*(m+2) if delta else m+1
    e = 1 if delta else n-1
    return 1024*4**n*a*a > 823543*m*d*d*z*z*e*e


def valuation(n,p):
    assert n > 0 and prime(p)
    result = 0
    while n%p == 0:
        result += 1
        n //= p
    return result


def disc_valuation(n,p):
    return -n*(n-1)*(p==2) + sum(
        (2*h-2*n+1)*valuation(h,p)
        + (h-1)*valuation(h+3,p)
        + (n-h)*valuation(n+h+3,p)
        for h in range(1,n+1))


def check_irreducibility(data):
    counts = {'linear':0,'prime':0,'inequality':0}
    residual = []
    for n in range(1,320):
        if n==1:
            counts['linear'] += 1
        elif (prime(n) and n>=7) or prime(n+3):
            counts['prime'] += 1
        elif resultant_criterion(n):
            counts['inequality'] += 1
        else:
            residual.append(n)
    assert counts == data['partition_counts'] == {
        'linear':1,'prime':127,'inequality':147}
    assert residual == data['exceptions']
    assert [r['n'] for r in data['irreducibility']] == residual
    assert len(residual) == 44
    reductions = factors = 0
    for record in data['irreducibility']:
        n = record['n']
        possible = set(range(1,n//2+1))
        for row in record['rows']:
            ds = check_factorization(coefficients(n),row)
            sums = {0}
            for d in ds:
                sums |= {a+d for a in sums}
            possible &= sums
            assert sorted(possible) == row['remaining']
            reductions += 1
            factors += len(ds)
        assert not possible,(n,possible)
    print(f'Jacobi (3,0) irreducibility: 1 linear, 127 Eisenstein, '
          f'147 exact inequalities; {len(residual)} remaining degrees, '
          f'{reductions} reductions and {factors} factors verified.',flush=True)


def check_groups(data):
    small = []
    wild = []
    for n in range(2,35):
        ps = [p for p in range(3,n-2) if prime(p) and 3*p>2*(n+3)]
        if ps:
            p = ps[0]
            assert disc_valuation(n,p) == p
            wild.append((n,p))
        else:
            small.append(n)
    assert [r['n'] for r in data['groups']] == small
    count = 0
    for record in data['groups']:
        n = record['n']
        ds = check_factorization(coefficients(n),record['transposition'])
        assert ds.count(2)==1 and all(d==2 or d%2 for d in ds)
        count += 1
        if n>=4:
            assert check_factorization(coefficients(n),record['long']) == [1,n-1]
            count += 1
    print(f'Jacobi (3,0) groups: {count} modular witnesses and '
          f'{len(wild)} explicit wild-prime cases verified.',flush=True)


def check_zernike_and_constants(data):
    sextic = [20,0,-105,0,168,0,-84]
    assert check_factorization(sextic,data['zernike_degree_six']) == [1,1,1,1,2]
    witnesses = []
    for n in range(2,21):
        if n==3:
            continue
        ps = [p for p in range(n+5,2*n+4) if prime(p)]
        assert ps,n
        p = ps[0]
        ell = 2*n+4-p
        assert 0<ell<n and ell%2 and 2*ell%p
        witnesses.append((n,p,ell))
    # c_3=256/(343sqrt(7))>1/4.
    assert Fraction(65536,823543) > Fraction(1,16)
    # Rational endpoint m=160 of the monotone infinite comparison.
    assert 162 < 13**2
    assert Fraction(8,3)**13 > 266240
    assert Fraction(320,7) > Fraction(449,10)
    # Nagura for the quotient and sign-kernel prime intervals.
    assert Fraction(2*(35+3),3) > 25
    assert Fraction(4*(35+3),5) < 35-3
    assert 21+4 == 25
    assert Fraction(6*(21+4),5) < 2*21+4
    print(f'Zernike azimuth three: {len(witnesses)} small prime intervals '
          'and the degree-six single-flip factorization verified; '
          'infinite endpoint inequalities verified.',flush=True)


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root/'content/named-updates/2026-12-09-completions/jacobi03-certificates.json').read_text())
    assert data['bounds'] == {'last_degree':319,'infinite_half_degree':160}
    check_irreducibility(data)
    check_groups(data)
    check_zernike_and_constants(data)
