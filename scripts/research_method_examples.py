#!/usr/bin/env python3
"""Exact checks for the small examples in the method expositions.

These computations verify the displayed examples, not the unbounded theorems.
The Laurent coefficient matrix is reconstructed by Lagrange inversion; the
Franel deformation coefficients are reconstructed from their defining products.
"""

# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.

from fractions import Fraction
from math import comb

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


def deformation(n, r, cutoff):
    """Return [t^(2j)] A_r(n,t), 0 <= j <= cutoff, using exact products."""
    degree = 2 * cutoff
    answer = [Fraction(0) for _ in range(degree + 1)]
    for k in range(n + 1):
        coeff = [Fraction(1)] + [Fraction(0) for _ in range(degree)]
        for length, sign in ((k, 1), (n - k, -1)):
            for h in range(1, length + 1):
                term = [Fraction(comb(r + j - 1, j) * sign**j, h**j) for j in range(degree + 1)]
                coeff = [sum(coeff[i] * term[j - i] for i in range(j + 1)) for j in range(degree + 1)]
        factor = comb(n, k) ** r
        answer = [a + factor * c for a, c in zip(answer, coeff)]
    assert all(answer[j] == 0 for j in range(1, degree + 1, 2))
    return answer[::2]


def residue(value, prime):
    assert value.denominator % prime != 0
    return value.numerator * pow(value.denominator, -1, prime) % prime


def check_franel_example():
    values = [deformation(n, 3, 1) for n in range(16)]
    assert [v[0] for v in values[:4]] == [1, 2, 10, 56]
    assert [v[1] for v in values[:4]] == [0, 12, 48, Fraction(832, 3)]
    for n in range(len(values) - 2):
        for j in (0, 1):
            assert (n + 2) ** 2 * values[n + 2][j] - (7 * n * n + 21 * n + 16) * values[n + 1][j] - 8 * (n + 1) ** 2 * values[n][j] == 0
    congruences = 0
    for r in (1, 3, 4):
        for prime in (5, 7, 11):
            for b in range(4):
                higher = deformation(prime + b, r, 2)
                base = sum(comb(b, k) ** r for k in range(b + 1))
                for j in range(3):
                    assert residue(prime ** (2 * j) * higher[j], prime) == 2 * comb(r + 2 * j - 1, 2 * j) * base % prime
                    congruences += 1
    return congruences


def check_chern_packet_example():
    """Reconstruct the two divided differences and the divided-power complement."""
    x1, x2, x3, z = sp.symbols("x1 x2 x3 z")
    variables = (x1, x2, x3, z)

    def gamma(f, i):
        a, b = variables[i : i + 2]
        g = sp.expand(b * (a + z) * f)
        return sp.cancel((g - g.xreplace({a: b, b: a})) / (a - b))

    first = gamma(x1**2 * x2, 0)
    assert sp.expand(first - x1**2 * x2**2) == 0
    packet = sp.Poly(gamma(first, 1), *variables)
    assert sp.expand(packet.as_expr() - x1**2 * x2 * x3 * (x2 + x3 + z)) == 0
    cap = (2, 2, 2, 2)
    complement = 0
    for powers, coefficient in packet.terms():
        opposite = tuple(m - a for m, a in zip(cap, powers))
        assert min(opposite) >= 0
        complement += coefficient * sp.prod(y**a / sp.factorial(a) for y, a in zip(variables, opposite))
    assert sp.expand(complement - z**2 * (x2 + x3) / 2 - z * x2 * x3) == 0


def check_tropical_inverse_example():
    """Check the sign and monic pushforward recurrence in the P1 example."""
    h, t = sp.symbols("h t")
    assert sp.rem((1 - h * t) * (1 + h * t) - 1, h**2, h) == 0
    # Relative rank s=3, relation xi^3=h*xi^2.  Pushforward of xi^2 is 1.
    pushed = [sp.Integer(0), sp.Integer(0), sp.Integer(1)]
    for _ in range(3, 6):
        pushed.append(sp.rem(h * pushed[-1], h**2, h))
    assert pushed == [0, 0, 1, h, 0, 0]
    # On x>=0 the x-character is maximum; on x<=0 the zero-character is.
    # Complementing either choice minimizes the dual-basis weight.
    for x in (-2, -1, 0, 1, 2):
        weights = (x, 0)
        chosen = 0 if x >= 0 else 1
        assert weights[chosen] == max(weights)
        assert weights[1 - chosen] == min(weights)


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


def check_rectangular_example():
    """Check the exact crossing and the positive midpoint variation for j=2."""
    x = sp.symbols("x", positive=True)
    a = sp.sqrt(5)
    vertical = 2 / sp.sqrt(1 - x**-2)
    horizontal = 1 / sp.sqrt(1 - 4 * x**-2)
    assert sp.simplify(vertical.subs(x, a) - a) == 0
    assert sp.simplify(horizontal.subs(x, a) - a) == 0
    vprime = sp.simplify(sp.diff(vertical, x).subs(x, a))
    hprime = sp.simplify(sp.diff(horizontal, x).subs(x, a))
    assert vprime == -sp.Rational(1, 4)
    assert hprime == -4
    midpoint_prime = (hprime - vprime) / 2
    assert midpoint_prime == -sp.Rational(15, 8)
    assert sp.simplify(-2 * midpoint_prime / a**3 - 3 / (4 * sp.sqrt(5))) == 0


if __name__ == "__main__":
    check_subset_trace()
    check_laurent_example()
    congruences = check_franel_example()
    check_chern_packet_example()
    check_tropical_inverse_example()
    check_kasw_scaled_coefficient()
    check_rectangular_example()
    print(f"Method examples verified: quadratic subset trace; six-coordinate Laurent map; Franel initial values, 28 recurrence identities and {congruences} shifted congruences; Chern packet/complement; tropical inverse-Chern sign; rectangular midpoint variation; KASW auxiliary-lemma counterexample.")
