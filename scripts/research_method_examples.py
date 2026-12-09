#!/usr/bin/env python3
"""Exact examples for polynomial arithmetic methods and a cyclic-cover review.

These computations check the displayed examples, not the unbounded theorems.
The Laurent coefficient matrix is reconstructed by Lagrange inversion.
"""

# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.

import sympy as sp


def check_subset_trace():
    z, a, b = sp.symbols("z a b")
    subsets = [0, a, b, a + b]
    direct = sp.prod(z - value for value in subsets)
    quadratic_formula = z * (z - a - b) * (z**2 - (a + b) * z + a * b)
    assert sp.expand(direct - quadratic_formula) == 0


def check_laurent_example():
    z, t = sp.symbols("z t")
    critical = 2 * z**4 + z**3 - 2
    fibre = z**4 + z**3 - t * z**2 + 1
    branch = sp.resultant(critical, fibre, z)
    assert branch == 16 * t**4 + 4 * t**3 - 128 * t**2 - 144 * t + 229
    assert sp.gcd(critical, sp.diff(critical, z)) == 1
    assert sp.gcd(branch, sp.diff(branch, t)) == 1

    def coefficient(power, exponent, radicand):
        # v = z / sqrt(radicand); Laurent Lagrange inversion for exponent != 0.
        degree = exponent - power
        if power == 0 or degree < 0:
            return sp.Integer(0)
        series = sp.series(radicand ** sp.Rational(exponent, 2), z, 0, degree + 1)
        return sp.Rational(power, exponent) * series.removeO().expand().coeff(z, degree)

    powers = range(-4, 5)
    selected = (-3, -1, 1)
    at_zero = [
        [coefficient(j, m, 1 + z**3 + z**4) for j in powers]
        for m in selected
    ]
    at_infinity = [
        [coefficient(-j, m, 1 + z + z**4) for j in powers]
        for m in selected
    ]
    matrix = sp.Matrix(at_zero + at_infinity)
    assert matrix.rank() == 6
    example = sp.Matrix([sp.Rational(1, 2), 0, 0, 1, 0, 0, 0, 0, 0])
    assert list(matrix * example) == [0, 0, 0, 0, 0, 1]
    assert all(sp.ceiling(sp.Rational(4 + 2 + m, 2)) > d for m, d in [(1, 0), (3, 4)])


def check_kasw_scaled_coefficient():
    """Reproduce the precise auxiliary-lemma counterexample in the review."""
    coefficient = sum(
        (2 * sp.I) ** (8 - 2 * j) * (-2) ** j
        / (sp.factorial(8 - 2 * j) * sp.factorial(j))
        for j in range(5)
    )
    assert coefficient == sp.Rational(1528, 315)
    assert sp.simplify(coefficient / (sp.I - 1) ** 8) == sp.Rational(191, 630)
    assert sp.Rational(191, 630).q % 2 == 0


if __name__ == "__main__":
    check_subset_trace()
    check_laurent_example()
    check_kasw_scaled_coefficient()
    print("Method examples verified: quadratic subset trace; six-coordinate Laurent map; cyclic KASW cover auxiliary-lemma counterexample.")
