#!/usr/bin/env python3
"""Exact finite inputs for the complete Gauss--Radau theorem.

Python standard library only.  The infinite claims use the written proof, not
extrapolation from this script.  This verifier checks the finite inequalities,
every displayed finite-field factor, the factor-degree intersections, and the
small group witnesses.  The JSON file is data, not executable code.
"""
from pathlib import Path
from math import comb, isqrt, factorial
from fractions import Fraction
import argparse
import json


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def rem(a, f, p):
    a = trim([x % p for x in a])
    inv = pow(f[-1], -1, p)
    while len(a) >= len(f) and a != [0]:
        c = a[-1] * inv % p
        off = len(a) - len(f)
        for j, v in enumerate(f):
            a[off + j] = (a[off + j] - c * v) % p
        trim(a)
    return a


def mul(a, b, p):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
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
    c = [0] * max(len(a), len(b))
    for j, x in enumerate(a):
        c[j] += x
    for j, x in enumerate(b):
        c[j] -= x
    return trim([x % p for x in c])


def pgcd(a, b, p):
    while b != [0]:
        a, b = b, rem(a, b, p)
    return a


def irreducible(f, p):
    d = len(f) - 1
    assert d >= 1 and f[-1] == 1
    assert all(isinstance(x, int) and 0 <= x < p for x in f)
    if d == 1:
        return True
    checks = {d // q for q in range(2, d + 1) if d % q == 0 and prime(q)}
    x = [0, 1]
    h = x
    for j in range(1, d + 1):
        h = power(h, p, f, p)
        if j in checks and len(pgcd(f, subtract(h, x, p), p)) != 1:
            return False
    return h == x


def coefficients(n):
    return [comb(n, j) * comb(n + j + 1, j) for j in range(n + 1)]


def check_factorization(c, row):
    p = row['p']
    assert prime(p) and c[-1] % p
    factors = row['factors']
    assert len({tuple(f) for f in factors}) == len(factors)
    assert 0 < row['unit'] < p
    product = [row['unit']]
    for f in factors:
        assert irreducible(f, p), (p, f)
        product = mul(product, f, p)
    assert product == [x % p for x in c]
    degrees = sorted(len(f) - 1 for f in factors)
    assert degrees == row['degrees']
    return degrees


def check_irreducibility(data):
    records = {row['n']: row for row in data['irreducibility']}
    assert len(records) == len(data['irreducibility'])
    primes = [p for p in range(2, 102) if prime(p)]
    exceptions = []
    comparisons = reductions = factors = 0
    for n in range(2, 200):
        m = n // 2
        z = 1
        for p in primes:
            if p > m + 1:
                break
            q = p
            while q * p <= 2 * n + 2:
                q *= p
            z *= q
        if 4 ** n > 121 * m * z * z:
            assert n not in records
            comparisons += 1
            continue
        exceptions.append(n)
        possible = set(range(1, m + 1))
        for row in records[n]['rows']:
            ds = check_factorization(coefficients(n), row)
            sums = {0}
            for d in ds:
                sums |= {a + d for a in sums}
            possible &= sums
            assert sorted(possible) == row['remaining']
            reductions += 1
            factors += len(ds)
        assert not possible, (n, possible)
    assert exceptions == list(range(2, 49)) + list(range(60, 66)) + [84, 85]
    assert set(records) == set(exceptions)
    assert comparisons == 143 and reductions == 152 and factors == 538
    # The analytic comparison at m=100 uses only these rational bounds and
    # log(4/3)=2*atanh(1/7)>2/7.  Monotonicity is proved in the text.
    assert 101 < Fraction(101, 10) ** 2
    assert sum(Fraction(11, 10) ** k / factorial(k) for k in range(12)) > 3
    assert sum(Fraction(5) ** k / factorial(k) for k in range(11)) > 110
    assert Fraction(708, 25) < Fraction(200, 7)
    assert Fraction(16, 27) > Fraction(9, 16)  # 4/(3sqrt3)>3/4
    print(f'Irreducibility: {comparisons} exact inequalities; {len(records)} remaining degrees, '
          f'{reductions} reductions and {factors} irreducible factors verified.', flush=True)


def check_groups(data):
    records = {row['n']: row for row in data['groups']}
    assert sorted(records) == list(range(3, 14)) + [19]
    reductions = factors = 0
    for n, record in records.items():
        assert record['prime_degree'] == bool(prime(n))
        primitive = prime(n)
        transposition = False
        for row in record['rows']:
            ds = check_factorization(coefficients(n), row)
            if 'n-minus-one-cycle' in row['purpose']:
                assert ds == [1, n - 1]
                primitive = True
            if 'single-transposition-power' in row['purpose']:
                assert ds.count(2) == 1 and all(d == 2 or d % 2 for d in ds)
                transposition = True
            reductions += 1
            factors += len(ds)
        assert primitive and transposition, n
    assert reductions == 18
    local = data['small_group_primes']
    assert [r['n'] for r in local] == [n for n in range(14, 38) if n != 19]
    for row in local:
        n, p = row['n'], row['p']
        assert prime(p) and 3 * p > 2 * n + 1 and p <= n - 3
        assert p * p > 2 * n + 1 and n + 1 < 2 * p
        assert (p - 2 * n + 2) + (p - 1) + (p - 2) + (2 * n + 1 - 2 * p) == p
    assert coefficients(1) == [1, 3]
    assert coefficients(2) == [1, 8, 10]
    print(f'Groups: {len(records)} small degrees, {reductions} reductions and {factors} factors; '
          f'{len(local)} local prime witnesses verified.', flush=True)


def certificate_path(explicit):
    if explicit:
        return explicit
    local = Path(__file__).resolve().with_name('radau-complete-certificates.json')
    if local.is_file():
        return local
    root = Path(__file__).resolve().parents[1] / 'content' / 'named-updates'
    choices = list(root.rglob('radau-complete-certificates.json'))
    if len(choices) != 1:
        raise ValueError('Use --certificates to select the certificate JSON file.')
    return choices[0]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificates', type=Path)
    args = parser.parse_args()
    data = json.loads(certificate_path(args.certificates).read_text())
    check_irreducibility(data)
    check_groups(data)
