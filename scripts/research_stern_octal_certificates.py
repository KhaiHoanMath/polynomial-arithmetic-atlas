#!/usr/bin/env python3
"""Exact identities supporting the all-level octal-repunit Stern theorem.

The infinite conclusions are proved in
content/named-updates/2026-12-07-second/sparse.html.
These checks independently validate the finite algebraic inputs and
normalizations; no finite computation is used to extrapolate a Galois group.
"""

from functools import lru_cache
from math import gcd, isqrt

import sympy as sp


X, U, Y, Z, a = sp.symbols("X U Y Z a")


@lru_cache(None)
def stern(n):
    """The original Klavzar--Milutinovic--Petr recurrence, over ZZ[X]."""
    if n < 2:
        return sp.Poly(n, X, domain=sp.ZZ)
    if n % 2 == 0:
        return stern(n // 2).mul(sp.Poly(X, X))
    return stern(n // 2) + stern(n // 2 + 1)


def dickson(n, variable, parameter):
    if n == 0:
        return sp.Integer(2)
    previous, current = sp.Integer(2), variable
    for _ in range(1, n):
        previous, current = current, sp.expand(variable * current - parameter * previous)
    return current


def main():
    even = sp.Matrix([[X, 0], [1, 1]])
    odd = sp.Matrix([[1, 1], [0, X]])
    matrix = odd * even**2
    expected = sp.Matrix([[X**2 + X + 1, 1], [X**2 + X, X]])
    assert all(sp.expand(entry) == 0 for entry in matrix - expected)
    assert sp.expand(sp.trace(matrix)) == X**2 + 2 * X + 1
    assert sp.expand(matrix.det()) == X**3
    for digit in range(1, 7):
        block_matrix = sp.eye(2)
        for bit in f"{digit:03b}":
            block_matrix = (odd if bit == "1" else even) * block_matrix
        assert sp.expand(sp.trace(block_matrix) - (X + 1)**2) == 0
        assert sp.expand(block_matrix.det() - X**3) == 0
        assert sp.Poly(block_matrix[0, 1], X) == stern(digit)

    T = sp.Poly((X + 1)**2, X)
    factors = {2: T * T - sp.Poly(2 * X**3, X)}
    for s in range(2, 6):
        factors[s + 1] = factors[s]**2 - sp.Poly(2 * X**(3 * 2**(s - 1)), X)

    product = T
    for J in range(1, 7):
        if J >= 2:
            product *= factors[J]
        index = (8**(2**J) - 1) // 7
        assert stern(index) == product
        assert product.degree() == 2**(J + 1) - 2
        if J >= 2:
            assert factors[J].degree() == 2**J
            assert factors[J].LC() == 1
            assert factors[J].eval(-1) == 2
        if J <= 4:
            for digit in range(1, 7):
                assert stern(digit * index) == stern(digit) * product

    quartic = Y**4 - U * Y + U
    assert sp.expand(sp.discriminant(quartic, Y) - U**3 * (256 - 27 * U)) == 0
    # The classical resolvent for Y^4 + qY + r is Z^3 - 4rZ - q^2.
    # Its discriminant equals the quartic discriminant, checked independently.
    resolvent = Z**3 - 4 * U * Z - U**2
    assert sp.discriminant(resolvent, Z) == sp.discriminant(quartic, Y)
    transformed = sp.cancel((Y - 1)**4 *
                            (((X + 1)**4 - U * X**3).subs(X, 1 / (Y - 1))))
    assert sp.expand(transformed - quartic) == 0

    B = [101]
    for r in range(10):
        B.append(2 * B[-1]**2 - 729**(2**r))
    for r, value in enumerate(B):
        assert value > 0 and value % 2 == 1 and value % 3 == 2
        assert isqrt(value)**2 != value
        assert all(gcd(value, earlier) == 1 for earlier in B[:r])
        assert dickson(2**r, sp.Integer(202), sp.Integer(729)) == 2 * value

    for s in range(2, 8):
        degree = 2**(s - 2)
        minimal = sp.Poly(dickson(degree, U - 2, 1), U)
        assert minimal.degree() == degree and minimal.LC() == 1
        assert all(int(c) % 2 == 0 for c in minimal.all_coeffs()[1:])
        assert int(minimal.eval(0)) % 4 == 2
        assert minimal.eval(4) == 2
        next_minimal = dickson(2 * degree, U - 2, 1)
        assert sp.expand(next_minimal - minimal.as_expr().subs(U, (U - 2)**2)) == 0

        norm_discriminant = sp.resultant(
            minimal.as_expr(), U**3 * (256 - 27 * U), U
        )
        assert norm_discriminant == 16 * B[s - 2]

        if s <= 5:
            # Eliminate a primitive 2^s-th root of unity directly.
            cyclotomic = sp.cyclotomic_poly(2**s, Z)
            trace_norm = sp.resultant(cyclotomic, U * Z - (Z + 1)**2, Z)
            assert sp.expand(trace_norm - minimal.as_expr()**2) == 0

            # Independent resultant calculation for the quartic norm.
            quartic_norm = sp.resultant(
                minimal.as_expr(), (X + 1)**4 - U * X**3, U
            )
            assert sp.Poly(quartic_norm, X) == factors[s]

    assert [int(v) for v in B[:4]] == [
        101, 19673, 773522417, 1196673576773507297
    ]
    assert stern(9).as_expr() == X**2 + 2 * X + 1
    assert stern(585) == T * factors[2]
    print(
        "PASS: Stern identities through J=6 (degree 126); "
        "cyclotomic and quartic norm identities; "
        "dyadic Eisenstein coefficients; "
        "quartic/resolvent discriminants; "
        "11 independent norm squareclass certificates."
    )


if __name__ == "__main__":
    main()
