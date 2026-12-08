#!/usr/bin/env python3
"""Exact checks for the Borisov small-offset and twice-prime proofs.

The theorems are proved for unbounded indices in the companion HTML note.
This script checks their identities and local inputs at representative indices;
none of these finite checks is substituted for the uniform proof.
"""

from fractions import Fraction
from math import gcd

import sympy as sp


X = sp.Symbol("X")


def coefficients(b, c):
    """Ascending coefficients obtained by formal division by (X-1)^2."""
    a = b + c
    return [c * (j + 1) - (a * (j - b + 1) if j >= b else 0)
            for j in range(a - 1)]


def polynomial(b, c):
    return sp.Poly.from_list(coefficients(b, c)[::-1], X, domain=sp.ZZ)


def valuation(value, prime):
    assert value != 0
    value = abs(value)
    result = 0
    while value % prime == 0:
        result += 1
        value //= prime
    return result


def polygon(values, prime):
    vertices = []
    for x, value in enumerate(values):
        if not value:
            continue
        point = (x, valuation(value, prime))
        while len(vertices) > 1:
            a, b = vertices[-2:]
            if ((b[0] - a[0]) * (point[1] - b[1])
                    > (b[1] - a[1]) * (point[0] - b[0])):
                break
            vertices.pop()
        vertices.append(point)
    return vertices


def check_identities():
    for b in range(1, 30):
        for c in (3, 4, 5, 7):
            if gcd(b, c) != 1:
                continue
            f = polynomial(b, c)
            numerator = b * X ** (b + c) - (b + c) * X ** b + c
            assert sp.expand(f.as_expr() * (X - 1) ** 2 - numerator) == 0
            assert f.eval(0) == c
            assert f.eval(1) == Fraction((b + c) * b * c, 2)
            assert f.LC() == b and f.degree() == b + c - 2
            assert f == sp.Poly(X ** f.degree() * polynomial(c, b).as_expr().subs(X, 1 / X), X)


def check_local_edges():
    for b in range(1, 502, 2):
        co = coefficients(b, 4)
        assert polygon(co, 2) == [(0, 2), (b, 0), (b + 2, 0)]
        assert [v % 2 for v in co] == [0] * b + [1, 0, 1]
        assert valuation(sum(co), 2) == 1
        assert gcd(b, b + 2) == 1
        assert (2 * b + 4) ** 2 < 16 * 3 ** b
    for b in range(2, 302):
        if b % 3 == 0:
            continue
        co = coefficients(b, 3)
        assert polygon(co, 3) == [(0, 1), (b, 0), (b + 1, 0)]
        assert [v % 3 for v in co] == [0] * b + [(2 * b) % 3, b % 3]
        assert (2 * b + 3) < 3 * 2 ** b


def check_discriminants_and_small_cases():
    for a in range(3, 23):
        for b in range(1, a // 2 + 1):
            c = a - b
            if gcd(b, c) != 1:
                continue
            f = polynomial(b, c)
            n = a - 2
            expected = ((-1) ** (n // 2) * 2 * sp.Rational(a) ** (a - 3)
                        * sp.Rational(b) ** (a - 4) * sp.Rational(c) ** (a - 4))
            assert f.discriminant() == expected
    for b in range(1, 24):
        if b % 2:
            f = polynomial(b, 4)
            assert f.is_irreducible
            assert f.count_roots(-sp.oo, sp.oo) == 1
        if b % 3:
            assert polynomial(b, 3).is_irreducible
    for b, expected_order in ((1, 6), (3, 120)):
        group, contained_in_alternating = sp.polys.numberfields.galois_group(
            polynomial(b, 4)
        )
        assert group.order() == expected_order and not contained_in_alternating
    group, contained_in_alternating = sp.polys.numberfields.galois_group(polynomial(5, 3))
    assert group.order() == 120 and not contained_in_alternating


def check_twice_prime_clusters():
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for b in range(1, 32, 2):
            if b % p == 0:
                continue
            f = polynomial(b, 2 * p)
            expected = b * X ** b * (X - 1) ** (p - 2) * (X + 1) ** p
            assert sp.Poly(f.as_expr() - expected, X, modulus=p).is_zero
            assert valuation(f.eval(0), p) == 1
            assert valuation(f.eval(1), p) == 1
            assert f.eval(-1) == p
    # The only case outside the classical p-cycle theorem is the quintic
    # (b,c)=(1,6).  Frobenius at 19 has cycle lengths 2 and 3.
    f = polynomial(1, 6)
    q = sp.Poly(X ** 2 + 7 * X + 3, X, modulus=19)
    r = sp.Poly(X ** 3 - 5 * X ** 2 - 3 * X + 2, X, modulus=19)
    assert q * r == sp.Poly(f, X, modulus=19)
    # In degrees two and three, absence of a linear factor is irreducibility.
    assert all(q.eval(a) != 0 and r.eval(a) != 0 for a in range(19))


if __name__ == "__main__":
    check_identities()
    check_local_edges()
    check_discriminants_and_small_cases()
    check_twice_prime_clusters()
    print("Borisov certificates passed: coefficient identities, reciprocal symmetry, "
          "dyadic and ternary Newton edges, signed discriminants, twice-prime "
          "clusters and small groups.")
