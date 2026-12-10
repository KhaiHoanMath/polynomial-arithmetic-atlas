#!/usr/bin/env python3
"""All-order finite certificates for gh_prime_quartics.tex; stdlib only."""
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError('Run this verifier without Python optimization flags.')


def prime(n):
    return n >= 2 and all(n % a for a in range(2, isqrt(n) + 1))


def val(n, q):
    assert n
    a = 0
    while n % q == 0:
        a += 1
        n //= q
    return a


def core(p, r):
    N = 4*p + r
    return [factorial(N)//(factorial(4-i)*factorial(p*i+r))
            for i in range(5)]


def evaluate(cs, x, q):
    a = 0
    for c in reversed(cs):
        a = (a*x+c) % q
    return a


def multiply(a, b, q):
    cs = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            cs[i+j] = (cs[i+j]+x*y) % q
    return cs


PRIMES = [q for q in range(2, 60) if prime(q)]
CHAIN = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]
assert all(prime(q) for q in CHAIN)
assert max(b-a for a, b in zip(CHAIN, CHAIN[1:])) == 6
TABLE = []
for p in range(2, 13):
    for r in range(p):
        q = next((q for q in PRIMES if 2*p+r < q <= 3*p+r), None)
        t = next((q for q in PRIMES if 3*p+r < q <= 4*p+r), None)
        TABLE.append((p, r, q, t))
assert len(TABLE) == 77
assert [(p, r) for p, r, q, t in TABLE if q is None] == [(3, 1)]
assert [(p, r) for p, r, q, t in TABLE if t is None] == [(2, 1)]
for p, r, q, t in TABLE:
    cs = core(p, r)
    if q is not None:
        assert prime(q) and 2*p+r < q <= 3*p+r
        assert [val(a, q) for a in cs] == [1, 1, 1, 0, 0]
    if t is not None:
        assert prime(t) and 3*p+r < t <= 4*p+r
        assert [val(a, t) for a in cs] == [1, 1, 1, 1, 0]

cs21 = core(2, 1)
assert cs21 == [15120, 10080, 1512, 72, 1]
assert prime(13)
values13 = [evaluate(cs21, x, 13) for x in range(13)]
assert values13 == [1, 5, 8, 10, 9, 1, 6, 3, 8, 9, 5, 6, 7]
assert all(values13)
assert [a % 5 for a in cs21] == [0, 0, 2, 2, 1]
assert val(cs21[0], 5) == 1
assert (2**2-4*2) % 5 != 0

cs31 = core(3, 1)
assert cs31 == [259459200, 43243200, 617760, 1716, 1]
assert prime(29)
h = [26, 23, 24, 1]
assert multiply([10, 1], h, 29) == [a % 29 for a in cs31]
values29 = [evaluate(h, x, 29) for x in range(29)]
assert values29 == [26, 16, 2, 19, 15, 25, 26, 24, 25, 6,
                    2, 19, 5, 24, 24, 11, 20, 28, 12, 7,
                    19, 25, 2, 14, 9, 22, 1, 10, 26]
assert all(values29)                 # A cubic with no root is irreducible.
assert evaluate(h, -10, 29) == 7    # Coprime to the linear factor.
assert [a % 7 for a in cs31] == [0, 0, 3, 1, 1]
assert val(cs31[0], 7) == 1
assert (1-4*3) % 7 == 3

assert val(core(3, 0)[0], 11) == 1
assert 4 % 3 != 0

print('PASS: all 77 finite (order,residue) pairs, prime choices, valuations,')
print('factorization, no-root list, and exceptional Frobenius certificate.')

