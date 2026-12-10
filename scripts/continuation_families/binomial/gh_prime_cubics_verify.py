#!/usr/bin/env python3
"""Exact finite certificates for gh_prime_cubics.tex.

Uses only Python's standard library. No Galois-group oracle is called.
The all-order tail uses the cited theorem of Nagura; this file checks
the complete finite range, the exceptional local polygons, and the
two mod-prime sign-flip certificates.
"""
from fractions import Fraction
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run without Python optimization (-O).")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def val(n, q):
    assert n != 0 and prime(q)
    n = abs(n)
    v = 0
    while n % q == 0:
        v += 1
        n //= q
    return v


def core(p, r):
    n = 3 * p + r
    a = factorial(n) // (6 * factorial(r))
    b = factorial(n) // (2 * factorial(p + r))
    c = factorial(n) // factorial(2 * p + r)
    return (a, b, c, 1)


def polygon(points):
    hull = []
    for x, y in points:
        while len(hull) >= 2:
            u, v = hull[-2]
            s, t = hull[-1]
            if (t - v) * (x - s) >= (y - t) * (s - u):
                hull.pop()
            else:
                break
        hull.append((x, y))
    return hull


def multiply(a, b, q):
    c = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i + j] = (c[i + j] + ai * bj) % q
    return c


PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37,
          41, 43, 47, 53, 59, 61]
assert PRIMES == [n for n in range(2, 64) if prime(n)]
TABLE = []
for d in range(2, 17):
    for r in range(d):
        n = 3*d + r
        q = next((q for q in PRIMES if n < 2*q and q <= 2*d+r), None)
        t = next((t for t in PRIMES if 2*d+r < t <= n), None)
        TABLE.append((d, r, q, t))
assert len(TABLE) == 135
assert {(d, r) for d, r, q, t in TABLE if q is None} == {
    (2, 0), (4, 2), (5, 0)}
assert {(d, r) for d, r, q, t in TABLE if t is None} == {(3, 1)}
for p, r, q, t in TABLE:
    n = 3 * p + r
    a, b, c, _ = core(p, r)
    if q is not None:
        assert prime(q)
        assert n < 2 * q and q <= 2 * p + r
        assert q > p + r and q > 3 and q != p
        assert (val(a, q), val(b, q), val(c, q)) == (1, 1, 0)
    if t is not None:
        assert prime(t)
        assert 2 * p + r < t <= n
        assert (val(a, t), val(b, t), val(c, t)) == (1, 1, 1)

# The missing Eisenstein interval: (p,r)=(3,1).
a, b, c, _ = core(3, 1)
assert (a, b, c) == (604800, 75600, 720)
assert [val(v, 5) for v in (a, b, c, 1)] == [2, 2, 1, 0]
assert polygon([(0, 2), (1, 2), (2, 1), (3, 0)]) == [(0, 2), (3, 0)]
assert polygon([(0, 2), (3, 2), (6, 1), (9, 0)]) == [(0, 2), (9, 0)]
assert Fraction(2, 3).denominator == 3
assert Fraction(2, 9).denominator == 9

# The missing pair-cluster interval: (p,r)=(5,0).
a, b, c, _ = core(5, 0)
assert [val(v, 2) for v in (a, b, c, 1)] == [10, 7, 3, 0]
assert polygon([(0, 10), (1, 7), (2, 3), (3, 0)]) == [
    (0, 10), (2, 3), (3, 0)
]
assert a % 512 == 0 and b % 64 == 0 and c % 8 == 0
assert [val(v, 2) for v in (a // 512, b // 64, c // 8, 1)] == [1, 1, 0, 0]

# The additional empty pair interval for all residues: (d,r)=(4,2).
a, b, c, _ = core(4, 2)
assert (a, b, c) == (7264857600, 60540480, 24024)
assert [val(v, 3) for v in (a, b, c, 1)] == [4, 3, 1, 0]
assert (a // 27, b // 9, c // 3) == (269068800, 6726720, 8008)
assert [val(v, 3) for v in (a // 27, b // 9, c // 3, 1)] == [1, 1, 0, 0]
assert polygon([(0, 4), (1, 3), (2, 1), (3, 0)]) == [
    (0, 4), (2, 1), (3, 0)]

# Both p=2 cores and sextics are Eisenstein; discriminants are nonsquares.
DISCS = (2**11 * 3**4 * 5**2, 2**11 * 3**3 * 5 * 7**2)
for r, t in ((0, 5), (1, 7)):
    a, b, c, _ = core(2, r)
    assert val(a, t) == 1 and val(b, t) >= 1 and val(c, t) >= 1
    disc = c*c*b*b - 4*b*b*b - 4*c*c*c*a - 27*a*a + 18*c*b*a
    assert disc == DISCS[r]
    assert isqrt(disc) ** 2 != disc

# A single transposition in each sextic group, by squarefree factorization.
for r, q, s, t, d in ((0, 71, 3, 27, 13), (1, 241, 39, 108, 28)):
    assert prime(q)
    roots = {s % q, -s % q, t % q, -t % q}
    assert len(roots) == 4
    assert pow(d, (q - 1) // 2, q) == q - 1
    factors = [(-s, 1), (s, 1), (-t, 1), (t, 1), (-d, 0, 1)]
    product = [1]
    for f in factors:
        product = multiply(product, f, q)
    a, b, c, _ = core(2, r)
    assert product == [v % q for v in (a, 0, b, 0, c, 0, 1)]

print("PASS: all 135 finite order/residue pairs, all exceptional Newton arguments,")
print("both p=2 Eisenstein/discriminant checks, and both exact sign-flip")
print("factorizations. No Galois-group software or numerical approximation used.")
