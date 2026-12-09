#!/usr/bin/env python3
"""Replay the complete finite proof for the thirty-four-blade windmill family.

Uses only the Python standard library. It verifies four Frobenius cycle types,
the two exceptional-local-prime discriminant valuations, a recursive Pocklington
primality certificate, and the exact square discriminant of the A_34 example.

The uniform proof for every odd prime is in:
content/named-updates/2026-12-09-completions/windmill-thirty-four.html

No polynomial factorization, Galois-group or probable-prime routine is called.
"""
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'content/named-updates/2026-12-09-completions/windmill-thirty-four-certificates.json'


def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def trim(f, p):
    f = [a % p for a in f]
    while f and f[-1] == 0:
        f.pop()
    return f


def monic(f, p):
    f = trim(f, p)
    if not f:
        return f
    return [(a * pow(f[-1], -1, p)) % p for a in f]


def subtract(f, g, p):
    return trim([(f[i] if i < len(f) else 0) - (g[i] if i < len(g) else 0)
                 for i in range(max(len(f), len(g)))], p)


def divmod_poly(f, g, p):
    f, g = trim(f, p), trim(g, p)
    assert g
    quotient = [0] * max(0, len(f) - len(g) + 1)
    inverse = pow(g[-1], -1, p)
    while len(f) >= len(g):
        j = len(f) - len(g)
        c = f[-1] * inverse % p
        quotient[j] = c
        for i, a in enumerate(g):
            f[i + j] = (f[i + j] - c * a) % p
        f = trim(f, p)
    return trim(quotient, p), f


def gcd_poly(f, g, p):
    f, g = trim(f, p), trim(g, p)
    while g:
        f, g = g, divmod_poly(f, g, p)[1]
    return monic(f, p)


def multiply_mod(f, g, modulus, p):
    if not f or not g:
        return []
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i + j] = (h[i + j] + a * b) % p
    return divmod_poly(h, modulus, p)[1]


def power_mod(f, exponent, modulus, p):
    result = [1]
    f = divmod_poly(f, modulus, p)[1]
    while exponent:
        if exponent & 1:
            result = multiply_mod(result, f, modulus, p)
        exponent >>= 1
        if exponent:
            f = multiply_mod(f, f, modulus, p)
    return result


def squarefree_factor_degrees(coefficients, p):
    """Distinct-degree factor counts, certified by Frobenius gcds."""
    assert trial_prime(p)
    f = monic(coefficients, p)
    assert len(f) == len(coefficients), 'Degree dropped on reduction'
    derivative = trim([i * f[i] for i in range(1, len(f))], p)
    assert gcd_poly(f, derivative, p) == [1], 'Reduction is not squarefree'
    remaining = f
    x = [0, 1]
    h = x
    d = 1
    counts = Counter()
    while 2 * d <= len(remaining) - 1:
        h = power_mod(h, p, remaining, p)
        factor = gcd_poly(remaining, subtract(h, x, p), p)
        degree = len(factor) - 1
        if degree:
            assert degree % d == 0
            counts[d] += degree // d
            remaining, remainder = divmod_poly(remaining, factor, p)
            assert not remainder
            if len(remaining) <= 1:
                break
            h = divmod_poly(h, remaining, p)[1]
        d += 1
    if len(remaining) > 1:
        counts[len(remaining) - 1] += 1
    assert sum(d * count for d, count in counts.items()) == len(f) - 1
    return counts


def verify_pocklington(n, records, proved, active):
    if n in proved:
        return
    if n <= 1000:
        assert trial_prime(n), ('Composite leaf', n)
        proved.add(n)
        return
    assert n not in active, 'Circular primality certificate'
    active.add(n)
    record = records[str(n)]
    factors = record['factors']
    primes = [int(row['prime']) for row in factors]
    assert len(set(primes)) == len(primes)
    assert all(row['exponent'] >= 1 for row in factors)
    assert prod(int(row['prime']) ** row['exponent'] for row in factors) == n - 1
    for row in factors:
        q = int(row['prime'])
        assert 2 <= q < n
        verify_pocklington(q, records, proved, active)
        a = row['witness']
        assert 1 < a < n
        assert pow(a, n - 1, n) == 1, ('Failed Fermat equality', n, q, a)
        assert gcd(pow(a, (n - 1) // q, n) - 1, n) == 1, ('Failed gcd', n, q, a)
    # The proof in the chapter shows these conditions force n to be prime.
    active.remove(n)
    proved.add(n)


def main():
    data = json.loads(DATA.read_text())
    assert data['degree'] == 34
    expected = {(3, 43): [1, 33], (3, 71): [1, 1, 2, 3, 27],
                (11, 269): [1, 33], (11, 19): [2, 13, 19]}
    assert {(r['coefficientPrime'], r['reductionPrime']) for r in data['frobenius']} == set(expected)
    for row in data['frobenius']:
        p, ell = row['coefficientPrime'], row['reductionPrime']
        assert trial_prime(p)
        coefficients = [-p] + [0] * 32 + [-1, 1]
        degrees = squarefree_factor_degrees(coefficients, ell)
        assert degrees == Counter(row['factorDegrees']) == Counter(expected[p, ell])
    for p in (3, 11):
        gamma = 34**34 * p + 33**33
        assert gamma % p == 0 and gamma % (p*p) != 0
        assert isqrt(gamma)**2 != gamma

    p = int(data['prime'])
    u = int(data['squareRoot'])
    records = data['primalityProof']
    proved = set()
    verify_pocklington(p, records, proved, set())
    assert set(map(int, records)) <= proved, 'Unused primality node'
    assert len(records) == 15
    assert p > 11 and p % 2 == 1 and 33 % p != 0
    assert 34**34 * p + 33**33 == u*u
    assert p**32 * (34**34 * p + 33**33) == (p**16 * u)**2
    print('Verified all four squarefree Frobenius factor-degree certificates by exact gcd arithmetic.')
    print('Verified the discriminant criterion at the two exceptional local primes 3 and 11.')
    print(f'Proved the {len(str(p))}-digit example prime with {len(records)} recursive Pocklington nodes.')
    print('Verified the exact square discriminant and hence the explicit A_34 example.')


if __name__ == '__main__':
    main()
