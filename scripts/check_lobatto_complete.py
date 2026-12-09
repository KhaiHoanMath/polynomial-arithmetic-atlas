#!/usr/bin/env python3
"""Exact finite bridges for the all-degree Gauss--Lobatto theorem.

Python standard library only.  The infinite ranges require the accompanying
proof; this script verifies only its stated finite algebra/arithmetic inputs.
It reconstructs every derivative polynomial, verifies every finite-field factor
by the Frobenius irreducibility criterion, and checks the group prime bridge.
"""
from pathlib import Path
from math import factorial, gcd, isqrt
from functools import reduce
import argparse
import json


def prime(p):
    return p >= 2 and (p == 2 or p % 2 and all(p % d for d in range(3, isqrt(p)+1, 2)))


def vp(n, p):
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def rem(a, f, p):
    a = trim([x % p for x in a])
    inv = pow(f[-1], -1, p)
    while len(a) >= len(f) and a != [0]:
        c = a[-1]*inv % p
        off = len(a)-len(f)
        for j, v in enumerate(f):
            a[off+j] = (a[off+j]-c*v) % p
        trim(a)
    return a


def mul(a, b, p):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return trim([x % p for x in c])


def power(a, n, f, p):
    out = [1]
    while n:
        if n & 1:
            out = rem(mul(out, a, p), f, p)
        n >>= 1
        if n:
            a = rem(mul(a, a, p), f, p)
    return out


def subtract(a, b, p):
    c = [0]*max(len(a), len(b))
    for j, x in enumerate(a): c[j] += x
    for j, x in enumerate(b): c[j] -= x
    return trim([x % p for x in c])


def pgcd(a, b, p):
    while b != [0]:
        a, b = b, rem(a, b, p)
    return a


def irreducible(f, p):
    d = len(f)-1
    assert d >= 1 and f[-1] == 1
    if d == 1:
        return True
    divisors = [q for q in range(2, d+1) if d % q == 0 and prime(q)]
    checks = {d//q for q in divisors}
    x = [0, 1]
    h = x
    for j in range(1, d+1):
        h = power(h, p, f, p)
        if j in checks and len(pgcd(f, subtract(h, x, p), p)) != 1:
            return False
    return h == x


def derivative_residual(m, delta):
    n = 2*m+delta
    c = [0]*(2*m+1)
    for k in range(m+1):
        numerator = factorial(2*n+2-2*k)
        denominator = factorial(k)*factorial(n+1-k)*factorial(n-2*k)
        assert numerator % denominator == 0
        c[2*(m-k)] = (-1)**k*(numerator//denominator)
    g = reduce(gcd, c)
    return [x//g for x in c]


def check_factorization(c, row):
    p = row['p']
    assert prime(p) and c[-1] % p
    factors = row['factors']
    # Compare residue classes, so alternate integer representatives cannot
    # conceal a repeated factor in a purported squarefree factorization.
    assert len({tuple(x % p for x in f) for f in factors}) == len(factors)
    prod = [row['unit']]
    for f in factors:
        assert irreducible(f, p), (p, f)
        prod = mul(prod, f, p)
    assert prod == [x % p for x in c]
    degrees = sorted(len(f)-1 for f in factors)
    assert degrees == row['degrees']
    return degrees


def check_irreducibility_bridge(path):
    data = json.loads(path.read_text())
    ps = [p for p in range(2, 318) if prime(p)]
    records = {(v['m'], v['delta']): v for v in data['certificates']}
    integer_pass = reductions = factors = 0
    exceptions = {0: [], 1: []}
    for delta in (0, 1):
        for m in range(1, 200):
            n = 2*m+delta
            u = v = z = 1
            for p in ps:
                if p > m: break
                u *= p**vp(n+1, p)
                v *= p**vp(n+2, p)
                power_p = p
                while power_p*p <= 2*n+3: power_p *= p
                z *= power_p
            if m >= 4 and 16**m*v*v > 64*m*(m+1)**2*z*z*u*u:
                integer_pass += 1
                assert (m, delta) not in records
                continue
            exceptions[delta].append(m)
            c = derivative_residual(m, delta)
            possible = set(range(1, m+1))
            for row in records[m, delta]['rows']:
                degrees = check_factorization(c, row)
                sums = {0}
                for d in degrees:
                    sums |= {a+d for a in sums}
                possible &= sums
                assert sorted(possible) == row['remaining']
                reductions += 1
                factors += len(degrees)
            assert not possible, (m, delta, possible)
    assert integer_pass == 318 and len(records) == 80
    assert exceptions == {int(k): v for k, v in data['exceptions'].items()}
    assert reductions == 254
    print(f'Irreducibility: {integer_pass} integer inequalities; 80 remaining cases, '
          f'{reductions} modular reductions and {factors} irreducible factors verified.', flush=True)


BRIDGE = [
(210,298,617,619),(299,430,881,883),(431,634,1289,1291),
(635,928,1877,1879),(929,1354,2729,2731),(1355,2014,4049,4051),
(2015,2929,5879,5881),(2930,4303,8627,8629),(4304,6400,12821,12823),
(6401,9580,19181,19183),(9581,14320,28661,28663),
(14321,21439,42899,42901),(21440,32140,64301,64303),
(32141,48154,96329,96331),(48155,72193,144407,144409),
(72194,108274,216569,216571),(108275,162394,324809,324811),
(162395,243514,487049,487051),(243515,365188,730397,730399),
(365189,547690,1095401,1095403),(547691,821395,1642811,1642813),
(821396,999999,2463947,2463949)]


def check_group_bridge():
    ps = [p for p in range(3, 840, 2) if prime(p)]
    count = 0
    for r in (1, 3):
        for m in range(5 if r == 1 else 6, 210):
            ds = [2*m+1-(p-r)//2 for p in ps
                  if 2*m+r < p <= 4*m+r and 2*(2*m+1-(p-r)//2) < p]
            assert ds and all(1 <= d <= m for d in ds)
            assert all(any(d > b and d % b for d in ds)
                       for b in range(2, m//2+1) if m % b == 0), (m, r)
            assert any(1 < d <= m-3 for d in ds), (m, r)
            assert any(d % 2 == 0 for d in ds)
            assert any(d % 2 == 1 and d < m for d in ds)
            count += 1
    next_m = 210
    for low, high, p, q in BRIDGE:
        assert low == next_m and low <= high
        assert prime(p) and prime(q) and q == p+2
        assert p > 2*high+20 and q < 3*low
        for r in (1, 3):
            for m in (low, high):
                ds = [2*m+1-(ell-r)//2 for ell in (p,q)]
                assert ds[0]-ds[1] == 1
                assert all(2*d > m and d <= m-3 and 2*d < ell
                           for d, ell in zip(ds, (p,q)))
        next_m = high+1
    assert next_m == 1000000
    # Three small modular cycle witnesses, verified from reconstructed coefficients.
    witnesses = [
        (3,1,False,29,[[26,1],[3,1],[20,1],[9,1],[19,0,1]]),
        (4,1,True,5,[[2,1],[1,3,4,1]]),
        (5,1,True,211,[[91,1],[80,1],[45,1],[7,66,1]])]
    for m, delta, quotient, p, fs in witnesses:
        c = derivative_residual(m, delta)
        if quotient: c = c[::2]
        check_factorization(c, {'p':p,'unit':c[-1] % p,'factors':fs,
                               'degrees': sorted(len(f)-1 for f in fs)})
    # Small local-cycle parameters used explicitly in the proof.
    for m,r,p,d in [(2,3,11,1),(3,1,11,2),(3,1,13,1),(3,3,13,2),
                     (4,1,11,4),(4,1,13,3),(4,1,17,1),
                     (4,3,13,4),(4,3,19,1),(5,3,23,1)]:
        assert prime(p) and 2*m+r < p <= 4*m+r and 2*d < p
        assert d == 2*m+1-(p-r)//2
    assert derivative_residual(2,0) == [1,0,-14,0,21]
    print(f'Groups: {count} exact small-degree prime tests, 22 prime-pair intervals, '
          'three modular witnesses, and the stated small local cycles passed.', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificates', type=Path)
    parser.add_argument('--groups-only', action='store_true')
    args = parser.parse_args()
    if not args.groups_only:
        local = Path(__file__).resolve().with_name('lobatto-core-certificates.json')
        repo = Path(__file__).resolve().parents[1]/'content/named-updates/2026-12-09/lobatto-core-certificates.json'
        path = args.certificates or (local if local.is_file() else repo)
        check_irreducibility_bridge(path)
    check_group_bridge()
