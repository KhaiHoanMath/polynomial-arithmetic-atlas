#!/usr/bin/env python3
"""Exact identity checks for the uniform Heron monodromy proof.

This verifier checks the algebra used in
  content/named-updates/2026-12-09/heron-uniform.html.
It covers the cyclic theorem and its semicyclic and signed-area corollaries.
The configuration parametrization is classical: Maley--Robbins--Roskies,
arXiv:math/0407300v1, equations (3)--(4), printed p. 5.  Their Theorems
1--3 supply the defining polynomials and their degrees.  The monodromy
argument, including exhaustiveness of valuations, purity, the torus
fundamental group, and the interpretation of inertia, is a mathematical
proof in those notes, not a consequence of this program.

The checks below use exact rational functions and formal power series.
The Kummer lattice enumeration is explicitly FINITE (3 <= n <= 10,
2 <= m <= 24); it checks the stated all-n congruence argument rather than
proving that argument by extrapolation.  No numerical approximation,
network access, precomputed polynomial, or external data file is used.

Dependency: SymPy.  Run with Python 3.
"""

from itertools import product
from math import gcd

import sympy as sp


CHECKS = 0


def zero(expression, label):
    """Assert an exact rational-function identity, with a useful failure label."""
    global CHECKS
    numerator = sp.cancel(expression).as_numer_denom()[0]
    assert numerator == 0, f"{label}: nonzero numerator {numerator}"
    CHECKS += 1


def check_coordinate_and_differential_identities():
    R, q, x, y = sp.symbols("R q x y", nonzero=True)
    s = R * (2 - q - 1 / q)
    u = (q - 1) / (q + 1)
    t = q - 1 / q
    v = q + 1 / q
    zero(R * sp.diff(s, R) / s - 1, "d log s / d log R")
    zero(q * sp.diff(s, q) / s - 1 / u, "d log s / d log q")
    zero(t**2 - s * (s - 4 * R) / R**2, "quadratic discriminant identity")
    zero(s / (R * u) + t, "dR coefficient of area variation")
    zero(t / u - v - 2, "d log q coefficient of area variation")
    zero(u**2 - s / (s - 4 * R), "u squared")
    zero(q * sp.diff(u, q) - 2 * q / (q + 1)**2, "critical derivative")
    zero(
        x / (1 + x)**2 - y / (1 + y)**2
        - (x - y) * (1 - x * y) / ((1 + x)**2 * (1 + y)**2),
        "critical singularity factorization",
    )

    # Directly differentiate the actual product(q_i)=delta parametrization.
    # The one-coordinate identities above explain why the same calculation
    # works for every n; these two small dimensions test the implementation.
    for n in (3, 4):
        free_q = sp.symbols(f"q1:{n}", nonzero=True)
        Q = sp.prod(free_q)
        for delta in (1, -1):
            qs = (*free_q, sp.Integer(delta) / Q)
            sides = [R * (2 - z - 1 / z) for z in qs]
            us = [(z - 1) / (z + 1) for z in qs]
            W = sp.I * R * sum(z - 1 / z for z in qs)
            for coordinate in (R, *free_q):
                zero(
                    sp.diff(W, coordinate)
                    + sp.I * sum(sp.diff(side, coordinate) / ui
                                 for side, ui in zip(sides, us)),
                    f"dW identity n={n}, delta={delta}, coordinate={coordinate}",
                )

    # Multiplying each row of the logarithmic Jacobian by u_i leaves this
    # matrix.  Its determinant is linear in its first column; row operations
    # give (-1)^(n-1) sum(u_i) in every dimension.
    for n in range(3, 9):
        us = sp.symbols(f"u1:{n + 1}")
        matrix = sp.zeros(n)
        for i in range(n):
            matrix[i, 0] = us[i]
        for i in range(n - 1):
            matrix[i, i + 1] = 1
            matrix[n - 1, i + 1] = -1
        zero(matrix.det() - (-1)**(n - 1) * sum(us),
             f"logarithmic Jacobian determinant n={n}")


def check_normal_and_area_reconstruction():
    R, si, sj, wi, wj, c, Z = sp.symbols("R si sj wi wj c Z", nonzero=True)
    Ni = wi**2 * si * (si - 4 * R) - c**2 * R**2
    Nj = wj**2 * sj * (sj - 4 * R) - c**2 * R**2
    zero(
        Ni - Nj - (wi**2 * si**2 - wj**2 * sj**2
                   - 4 * R * (wi**2 * si - wj**2 * sj)),
        "normal-vector recovery of R",
    )
    derivative_square = -4 * Z * (si - 4 * R) / si
    zero(si * (derivative_square + 4 * Z) / (16 * Z) - R,
         "area derivative recovery of R")

    # At a signed-length hyperplane, w_i = epsilon_i/(2a_i), s_i=a_i^2.
    # Since epsilon_i^2=1, subtracting normal equations forces s_i=s_j.
    ai, aj = sp.symbols("ai aj", nonzero=True)
    Ni_at_H = Ni.subs({si: ai**2, wi: 1 / (2 * ai)})
    Nj_at_H = Nj.subs({sj: aj**2, wj: -1 / (2 * aj)})
    zero(Ni_at_H - Nj_at_H - (ai**2 - aj**2) / 4,
         "signed-length divisor excludes an interior branch")


def check_boundary_series():
    R, s, a, t = sp.symbols("R s a t", nonzero=True)
    root = sp.sqrt(1 - 4 * R / s)
    q_large = 1 - s / (2 * R) - s * root / (2 * R)
    q_small = 1 - s / (2 * R) + s * root / (2 * R)
    zero(q_large * q_small - 1, "R=0 reciprocal quadratic branches")
    large_unit = sp.series(-R * q_large / s, R, 0, 3).removeO()
    small_unit = sp.series(-s * q_small / R, R, 0, 3).removeO()
    zero(large_unit - (1 - 2 * R / s - R**2 / s**2),
         "R=0 large-branch unit expansion")
    zero(small_unit - (1 + 2 * R / s + 5 * R**2 / s**2),
         "R=0 small-branch unit expansion")

    # The product of these normalized units has the claimed first derivative.
    sides = sp.symbols("s1:7", nonzero=True)
    for half in (2, 3):
        I, J = sides[:half], sides[half:2 * half]
        normalized_product = (
            sp.prod(1 - 2 * R / z for z in I)
            * sp.prod(1 + 2 * R / z for z in J)
        )
        zero(sp.diff(normalized_product, R).subs(R, 0)
             - 2 * (sum(1 / z for z in J) - sum(1 / z for z in I)),
             f"balanced R=0 product coefficient, n={2 * half}")

    # Witnesses that the linear coefficient is not the zero function on the
    # cyclic (product ratio +1) and semicyclic (ratio -1) boundary divisors.
    for left, right, delta in [((1, 6), (2, 3), 1), ((1, 6), (-2, 3), -1)]:
        assert sp.prod(left) == delta * sp.prod(right)
        coefficient = 2 * (sum(sp.Rational(1, z) for z in right)
                           - sum(sp.Rational(1, z) for z in left))
        assert coefficient != 0

    # R=infinity: t^2=1/R.  These algebraic expressions are exactly the
    # exp(+-2i arcsin(a t/2)) branches, without any analytic approximation.
    q_plus = 1 - a**2 * t**2 / 2 + sp.I * a * t * sp.sqrt(1 - a**2 * t**2 / 4)
    q_minus = 1 - a**2 * t**2 / 2 - sp.I * a * t * sp.sqrt(1 - a**2 * t**2 / 4)
    zero(q_plus * q_minus - 1, "R=infinity inverse branches")
    zero(q_plus + q_minus - (2 - a**2 * t**2),
         "R=infinity side equation")
    phase = sp.series(2 * sp.asin(a * t / 2) / t, t, 0, 6).removeO()
    zero(phase - (a + a**3 * t**2 / 24 + 3 * a**5 * t**4 / 640),
         "first nonzero closure terms at infinity")
    antisymmetric = sp.series(q_plus - q_minus, t, 0, 7).removeO()
    zero(antisymmetric
         - (2 * sp.I * a * t - sp.I * a**3 * t**3 / 4
            - sp.I * a**5 * t**5 / 64),
         "orientation series at infinity")

    # Closure imposes S1 = -S3*t^2/24 - 3*S5*t^4/640 + O(t^6).
    # Combining this with W=i/t^2*sum(q_i-q_i^-1) gives a nonzero linear term.
    S1, S3, S5 = sp.symbols("S1 S3 S5")
    W_truncated = sp.I / t**2 * (2 * sp.I * S1 * t
                                - sp.I * S3 * t**3 / 4
                                - sp.I * S5 * t**5 / 64)
    W_closed = W_truncated.subs(S1, -S3 * t**2 / 24 - 3 * S5 * t**4 / 640)
    zero(W_closed - (S3 * t / 3 + S5 * t**3 / 40),
         "single-orientation-flip area expansion")

    # This restriction proves that sum(x_i^3) is not identically zero on
    # sum(x_i)=0 for every n>=3: set later coordinates to zero in the polynomial
    # identity, then intersect the resulting nonvanishing open set with the torus.
    x, y = sp.symbols("x y")
    zero(x**3 + y**3 + (-x - y)**3 + 3 * x * y * (x + y),
         "nonvanishing cubic witness on the signed hyperplane")
    assert -3 * x * y * (x + y) != 0


def check_quadratic_character():
    R = sp.symbols("R", nonzero=True)
    for n in (4, 6):
        free_q = sp.symbols(f"v1:{n}", nonzero=True)
        for delta in (1, -1):
            qs = (*free_q, sp.Integer(delta) / sp.prod(free_q))
            sides = [R * (2 - z - 1 / z) for z in qs]
            p = R**(n // 2) * sp.prod(z - 1 for z in qs)
            p_inverted = R**(n // 2) * sp.prod(1 / z - 1 for z in qs)
            zero(p**2 / sp.prod(sides) - delta,
                 f"quadratic character square n={n}, delta={delta}")
            zero(p_inverted / p - delta,
                 f"quadratic character inversion n={n}, delta={delta}")


def check_finite_kummer_lattice():
    pairs = 0
    for n in range(3, 11):
        for m in range(2, 25):
            # The q_i=1 (or Q=+-1) divisors first force 2*a_i=0 mod m.
            possibilities = tuple(a for a in range(m) if 2 * a % m == 0)
            solutions = set()
            for exponents in product(possibilities, repeat=n):
                if (all((a + exponents[-1]) % m == 0 for a in exponents[:-1])
                        and sum(exponents) % m == 0):
                    solutions.add(exponents)
            predicted = {(0,) * n}
            if n % 2 == 0 and m % 2 == 0:
                predicted.add((m // 2,) * n)
            assert solutions == predicted, (n, m, solutions, predicted)
            for exponents in solutions - {(0,) * n}:
                # The class is measured in E*/E*^m, where the s_i are
                # independent, not in F*/F*^m where the class is already zero.
                divisor = m
                for a in exponents:
                    divisor = gcd(divisor, a)
                assert m // divisor == 2, (n, m, exponents)
            pairs += 1
    return pairs


def main():
    check_coordinate_and_differential_identities()
    check_normal_and_area_reconstruction()
    check_boundary_series()
    check_quadratic_character()
    pairs = check_finite_kummer_lattice()
    print(f"PASS: {CHECKS} exact algebraic/formal-series identities.")
    print(f"PASS: {pairs} finite Kummer congruence checks "
          "(3 <= n <= 10, 2 <= m <= 24).")
    print("The finite lattice checks are consistency checks; the all-n "
          "valuation, purity, and monodromy arguments require the written proof.")


if __name__ == "__main__":
    main()
