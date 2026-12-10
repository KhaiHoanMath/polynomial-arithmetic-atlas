#!/usr/bin/env python3
"""Exact certificates for ternary_shifted.tex, using the shared elementary
polynomial arithmetic and prime-chain verification in ternary_verify.py.
Both verifier scripts and both JSON files are part of the deliverable.
"""
from pathlib import Path
from math import factorial
import json
import ternary_verify as base

DATA = json.loads(Path(__file__).with_name('ternary_shifted_certificates.json').read_text())


def coefficients(m):
    a = factorial(3*m + 1)
    return [a//factorial(3*j + 1) for j in range(m + 1)]


def vp(n, p):
    assert n
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def verify_factorizations():
    seen = set()
    for item in DATA['factor_certificates']:
        m, p, fs, typ = item['m'], item['prime'], item['factors'], item['type']
        assert m % 4 == 2 and 6 <= m < 50 and base.prime(p)
        assert all(0 <= a < p for f in fs for a in f)
        product = [1]
        for i, f in enumerate(fs):
            assert base.irreducible(f, p)
            for g in fs[:i]:
                assert base.gcd_poly(f, g, p) == [1]
            product = base.mul(product, f, p)
        assert product == [a % p for a in coefficients(m)]
        degrees = sorted(len(f) - 1 for f in fs)
        if typ == 'five':
            assert m == 6 and degrees == [1, 5]
        elif typ == 'transposition':
            assert m == 6 and degrees.count(2) == 1
            assert all(d == 2 or d % 2 == 1 for d in degrees)
        else:
            assert typ == 'primecycle' and m >= 10
            assert any(2*d > m and d <= m - 3 and base.prime(d) for d in degrees)
        assert (m, typ) not in seen
        seen.add((m, typ))
        print('Shifted finite-field certificate:', m, p, degrees)
    expected = {(6, 'five'), (6, 'transposition')}
    expected.update((m, 'primecycle') for m in range(10, 50, 4))
    assert seen == expected


def verify_local_primes():
    base.verify_prime_chains()
    assert set(map(int, DATA['exceptional_kummer_primes'])) == {6, 18}
    for m_text, q in DATA['exceptional_kummer_primes'].items():
        m, n = int(m_text), 3*int(m_text) + 1
        assert base.prime(q) and n < 2*q <= 2*n
        h = (q + 1)//3
        k = m - h
        assert k % 3 != 0
        assert [vp(c, q) for c in coefficients(m)] == [1]*h + [0]*(m + 1 - h)
        print('Shifted exceptional local prime:', m, q, 'unit roots =', k)
    for m_residue in range(3):
        q_residue = 1 if m_residue else 4
        assert (m_residue - (q_residue + 1)//3) % 3 != 0


def verify_first_member():
    assert coefficients(2) == [5040, 210, 1]
    assert 210**2 - 4*5040 == 23940 == 36*665
    assert 665 == 5*7*19 and all(base.prime(p) for p in [5, 7, 19])
    assert [vp(c, 2) for c in coefficients(2)] == [4, 1, 0]
    assert (3*3 - 1*1) % 3 != 0
    print('Shifted m=2: Newton slopes -3,-1; valuation matrix invertible mod3.')


if __name__ == '__main__':
    verify_factorizations()
    verify_local_primes()
    verify_first_member()
    print('All shifted ternary certificates passed exactly.')
