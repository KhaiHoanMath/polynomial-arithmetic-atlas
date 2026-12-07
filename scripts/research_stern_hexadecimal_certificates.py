#!/usr/bin/env python3
"""Exact normalization and orbit checks for Stern indices (16^k-1)/5.

The all-k factorization and field proof is in the companion sparse.html.
This script uses the original Stern recurrence and cyclotomic resultants
independently of the Chebyshev recurrence used to derive the theorem.
"""

from functools import lru_cache
from math import gcd

import sympy as sp


X, Z = sp.symbols("X Z")


@lru_cache(None)
def stern(n):
    if n < 2:
        return sp.Poly(n, X, domain=sp.ZZ)
    if n % 2 == 0:
        return stern(n // 2).mul(sp.Poly(X, X))
    return stern(n // 2) + stern(n // 2 + 1)


@lru_cache(None)
def orbit_factor(d):
    cyclotomic = sp.cyclotomic_poly(d, Z)
    expression = Z * (1 + X) - X * (Z**2 - 1)
    resultant = sp.Poly(sp.resultant(cyclotomic, expression, Z), X)
    if d % 2 == 1:
        assert resultant.eval(0) == 1
        assert resultant.degree() == sp.totient(d)
        return resultant
    assert d % 4 == 0 and d > 4
    primitive = resultant.sqf_part()
    primitive = sp.Poly(primitive.as_expr() / primitive.eval(0), X, domain=sp.ZZ)
    assert primitive**2 == resultant
    assert primitive.degree() == sp.totient(d) // 2
    return primitive


def y_class(j, modulus):
    return min(j % modulus, (modulus // 2 - j) % modulus)


def check_orbits(k):
    modulus = 4 * k
    units = [u for u in range(modulus) if gcd(u, modulus) == 1]
    root_classes = {y_class(j, modulus) for j in range(1, k)}
    root_classes |= {y_class(-j, modulus) for j in range(1, k)}
    assert len(root_classes) == 2 * k - 2
    excluded = {0, k, 2 * k, 3 * k}
    assert root_classes == {
        y_class(j, modulus) for j in range(modulus) if j not in excluded
    }

    observed = []
    remaining = set(root_classes)
    while remaining:
        representative = min(remaining)
        orbit = {y_class(u * representative, modulus) for u in units}
        assert orbit <= remaining
        observed.append(len(orbit))
        remaining -= orbit

    predicted = [
        int(sp.totient(d))
        for d in sp.divisors(k) if d > 1 and d % 2
    ] + [
        int(sp.totient(d)) // 2
        for d in sp.divisors(modulus) if d > 4 and d % 4 == 0
    ]
    assert sorted(observed) == sorted(predicted)
    kernel = [
        u for u in units
        if all(y_class(u * j, modulus) == j for j in root_classes)
    ]
    if k >= 3:
        assert kernel == [1]
    elif k == 2:
        assert kernel == [1, 3]


def main():
    even = sp.Matrix([[X, 0], [1, 1]])
    odd = sp.Matrix([[1, 1], [0, X]])
    matrix = odd**2 * even**2
    trace = sp.Poly(sp.trace(matrix), X)
    assert trace == sp.Poly(1 + 2 * X + 3 * X**2, X)
    assert sp.expand(matrix.det()) == X**4
    assert sp.expand((matrix * sp.Matrix([0, 1]))[0]) == X + 1

    previous = sp.Poly(0, X)
    current = sp.Poly(X + 1, X)
    for k in range(1, 25):
        index = (16**k - 1) // 5
        original = stern(index)
        assert original == current
        assert original.degree() == 2 * k - 1
        assert sp.gcd(original, original.diff()).degree() == 0

        product = sp.Poly(X + 1, X)
        for d in sp.divisors(k):
            if d > 1 and d % 2:
                product *= orbit_factor(d)
        for d in sp.divisors(4 * k):
            if d > 4 and d % 4 == 0:
                product *= orbit_factor(d)
        assert product == original

        if k <= 10:
            chebyshev = (X + 1) * X**(2 * k - 2) * sp.chebyshevu(
                k - 1, (1 + 2 * X + 3 * X**2) / (2 * X**2)
            )
            assert sp.Poly(sp.cancel(chebyshev), X) == original
        previous, current = current, trace * current - sp.Poly(X**4, X) * previous

    for k in range(1, 101):
        check_orbits(k)

    assert orbit_factor(3) == sp.Poly(4 * X**2 + 2 * X + 1, X)
    assert orbit_factor(8) == sp.Poly(3 * X**2 + 2 * X + 1, X)
    assert orbit_factor(12) == sp.Poly(2 * X**2 + 2 * X + 1, X)
    assert sp.discriminant(orbit_factor(8).as_expr(), X) == -8
    print(
        "PASS: original Stern and complete resultant factorizations for 1<=k<=24; "
        "Chebyshev identities; squarefreeness; "
        "all cyclotomic root orbits and exact action kernels for 1<=k<=100."
    )


if __name__ == "__main__":
    main()
