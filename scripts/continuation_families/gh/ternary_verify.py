#!/usr/bin/env python3
"""Exact standard-library verifier for ternary_certificates.json.

Checks every finite-field factorization by multiplication, pairwise coprimality,
and Rabin's irreducibility criterion; verifies the two progression prime chains
by complete trial division. No factorization or Galois-group package is used.
"""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError('Run this certificate verifier without Python optimization (-O).')

DATA = json.loads(Path(__file__).with_name('ternary_certificates.json').read_text())


def sieve(n):
    a = bytearray(b'\x01')*(n + 1)
    a[:2] = b'\x00\x00'
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p*p:n+1:p] = b'\x00'*((n - p*p)//p + 1)
    return [p for p in range(2, n + 1) if a[p]]

MAX_CERTIFIED = max(q for chain in DATA['progression_prime_chains'].values() for q in chain)
SMALL_PRIMES = sieve(isqrt(MAX_CERTIFIED))


def prime(n):
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if p*p > n:
            return True
        if n % p == 0:
            return False
    assert n <= MAX_CERTIFIED
    return True


def trim(a):
    a = a[:]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def mul(a, b, p):
    out = [0]*(len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i+j] = (out[i+j] + x*y) % p
    return trim(out)


def sub(a, b, p):
    out = [0]*max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] -= x
    return trim([x % p for x in out])


def rem(a, b, p):
    a = trim([x % p for x in a])
    b = trim([x % p for x in b])
    assert b != [0]
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b) and a != [0]:
        s = len(a) - len(b)
        c = a[-1]*inv % p
        for i in range(len(b)):
            a[s+i] = (a[s+i] - c*b[i]) % p
        a = trim(a)
    return a


def gcd_poly(a, b, p):
    while b != [0]:
        a, b = b, rem(a, b, p)
    inv = pow(a[-1], -1, p)
    return [(x*inv) % p for x in a]


def pow_mod(a, e, f, p):
    a, out = rem(a, f, p), [1]
    while e:
        if e & 1:
            out = rem(mul(out, a, p), f, p)
        e >>= 1
        if e:
            a = rem(mul(a, a, p), f, p)
    return out


def irreducible(f, p):
    d = len(f) - 1
    assert d >= 1 and f[-1] == 1
    checkpoints = {d//q for q in SMALL_PRIMES if q <= d and d % q == 0}
    x = rem([0, 1], f, p)
    y = x
    for j in range(1, d + 1):
        y = pow_mod(y, p, f, p)
        if j in checkpoints:
            assert gcd_poly(f, sub(y, x, p), p) == [1]
    assert y == x
    return True


def coefficients(m):
    a = factorial(3*m)
    return [a//factorial(3*j) for j in range(m + 1)]


def verify_factorizations():
    seen = set()
    for item in DATA['factor_certificates']:
        m, p, fs, typ = item['m'], item['prime'], item['factors'], item['type']
        assert m % 4 == 2 and 6 <= m < 50 and prime(p)
        assert all(0 <= a < p for f in fs for a in f)
        product = [1]
        for i, f in enumerate(fs):
            assert irreducible(f, p)
            for g in fs[:i]:
                assert gcd_poly(f, g, p) == [1]
            product = mul(product, f, p)
        assert product == [a % p for a in coefficients(m)]
        degrees = sorted(len(f) - 1 for f in fs)
        if typ == 'five':
            assert m == 6 and degrees == [1, 5]
        elif typ == 'transposition':
            assert m == 6 and degrees.count(2) == 1
            assert all(d == 2 or d % 2 == 1 for d in degrees)
        else:
            assert typ == 'primecycle' and m >= 10
            assert any(2*d > m and d <= m - 3 and prime(d) for d in degrees)
        assert (m, typ) not in seen
        seen.add((m, typ))
        print('Finite-field certificate:', m, p, degrees)
    expected = {(6, 'five'), (6, 'transposition')}
    expected.update((m, 'primecycle') for m in range(10, 50, 4))
    assert seen == expected


def verify_prime_chains():
    for residue, start in [(1, 19), (4, 67)]:
        chain = DATA['progression_prime_chains'][str(residue)]
        assert chain[0] == start and chain[-1] > 8*10**9
        assert all(prime(q) and q % 9 == residue for q in chain)
        assert all(a < b <= 2*a for a, b in zip(chain, chain[1:]))
        print('Prime chain:', residue, 'mod 9;', len(chain), 'primes;', chain[-1])
    for m_text, q in DATA['exceptional_kummer_primes'].items():
        m = int(m_text)
        assert prime(q) and 3*m < 2*q <= 6*m
        k = m - (q + 2)//3
        assert k % 3 != 0
        print('Exceptional local prime:', m, q, 'unit roots =', k)
    assert set(map(int, DATA['exceptional_kummer_primes'])) == {6, 10, 22}
    assert F(1, 6) - F(1, 280) > 0


def sqrt5_mul(a, b):
    return (a[0]*b[0] + 5*a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def sqrt5_pow(a, n):
    out = (F(1), F(0))
    for _ in range(n):
        out = sqrt5_mul(out, a)
    return out


def verify_exceptional_field():
    phi, inv_phi = (F(1, 2), F(1, 2)), (F(-1, 2), F(1, 2))
    gamma_cube = (F(0), F(-12))
    assert sqrt5_mul(phi, inv_phi) == (1, 0)
    assert sqrt5_mul(gamma_cube, sqrt5_pow(inv_phi, 3)) == (-60, 24)
    assert sqrt5_mul(gamma_cube, sqrt5_pow(phi, 3)) == (-60, -24)
    assert sqrt5_pow(inv_phi, 6) == (9, -4)
    assert coefficients(2) == [720, 120, 1]
    assert 300 % 3 == 0 and 300 % 9 != 0
    print('Exceptional m=2 field identities verified over Q(sqrt(5)).')


if __name__ == '__main__':
    verify_factorizations()
    verify_prime_chains()
    verify_exceptional_field()
    print('All ternary certificates passed exactly.')
