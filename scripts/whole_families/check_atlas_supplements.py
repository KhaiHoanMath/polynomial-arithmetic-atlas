#!/usr/bin/env python3
"""Exact finite identity checks for the three Atlas orthogonal supplements.

Run from the repository root with:
    python -B scripts/whole_families/check_atlas_supplements.py

These checks verify formulas and normalizations in the stated finite ranges.
They are not uniform irreducibility proofs. Those proofs use the written
Jacobi/Gegenbauer base theorems, limit and split-fiber lemmas, squarefree
recurrence constants, and the norm criterion. This script is separate from
the unmodified original-input manifest and its fifteen replay targets.
"""

import json
import os

if not __debug__ or "PYTHONOPTIMIZE" in os.environ:
    raise SystemExit(
        "Assertions must be enabled: do not use Python -O or define PYTHONOPTIMIZE."
    )

import sympy as sp


X, N, Z = sp.symbols("X N Z")


def equal(left, right, context):
    """Check an exact polynomial or rational-function identity."""
    assert sp.cancel(left - right) == 0, context


def monic_hahn_from_raw_sum(n, a, b):
    """Normalize the defining terminating 3F2 sum, including its denominators."""
    raw = sum(
        sp.rf(-n, j)
        * sp.rf(n + a + b + 1, j)
        * sp.rf(-X, j)
        / (sp.rf(a + 1, j) * sp.rf(-N, j) * sp.factorial(j))
        for j in range(n + 1)
    )
    normalizer = sp.rf(a + 1, n) * sp.rf(-N, n) / sp.rf(n + a + b + 1, n)
    return sp.expand(sp.cancel(normalizer * raw))


def monic_hahn_from_cleared_sum(n, a, b):
    """Construct the same finite sum after cancelling only (-N)n/(-N)j.

    This defining finite-sum construction is independent of the centered
    three-term recurrence checked below and is regular at every finite N.
    """
    prefactor = sp.rf(a + 1, n) / sp.rf(n + a + b + 1, n)
    return sp.expand(
        prefactor
        * sum(
            sp.rf(-n, j)
            * sp.rf(n + a + b + 1, j)
            * sp.rf(-X, j)
            * sp.rf(-N + j, n - j)
            / (sp.rf(a + 1, j) * sp.factorial(j))
            for j in range(n + 1)
        )
    )


def check_hahn_edges():
    expected = {
        (6, 0): X**2 - (8 * N - 3) * X / 5 + sp.Rational(28, 45) * N * (N - 1),
        (0, 6): X**2 - (2 * N + 3) * X / 5 + sp.Rational(1, 45) * N * (N - 1),
    }
    discriminant_numerator = 16 * N**2 + 128 * N + 81
    for (a, b), polynomial in expected.items():
        actual = monic_hahn_from_raw_sum(2, a, b)
        equal(actual, polynomial, ("Hahn quadratic", a, b))
        equal(actual, monic_hahn_from_cleared_sum(2, a, b), ("cleared sum", a, b))
        assert sp.Poly(actual, X).LC() == 1
        equal(
            sp.discriminant(actual, X),
            discriminant_numerator / 225,
            ("Hahn quadratic discriminant", a, b),
        )
    assert sp.discriminant(discriminant_numerator, N) == 11200
    assert sp.Poly(discriminant_numerator, N).gcd(
        sp.Poly(sp.diff(discriminant_numerator, N), N)
    ).degree() == 0

    # The n=1 endpoint corner is covered: its simple fiber at N=0 is X.
    linear_cases = 0
    for s in range(1, 10):
        for a, b in ((s, 0), (0, s)):
            actual = monic_hahn_from_raw_sum(1, a, b)
            coefficient = sp.Rational(a + 1, a + b + 2)
            equal(actual, X - coefficient * N, ("Hahn linear", a, b))
            equal(actual.subs(N, 0), X, ("Hahn linear split fiber", a, b))
            constant = actual.subs(X, 0)
            assert constant.subs(N, 0) == 0
            assert sp.diff(constant, N).subs(N, 0) != 0
            linear_cases += 1
    return {
        "quadratic_seed_formulas": 2,
        "quadratic_cleared_sum_identities": 2,
        "quadratic_discriminant_formulas": 2,
        "discriminant_numerator_discriminant": 11200,
        "linear_endpoint_cases": linear_cases,
    }


def check_centered_hahn():
    r = sp.Rational(3, 2)
    degrees = range(9)
    centered = [
        sp.expand(monic_hahn_from_cleared_sum(n, r, r).subs(X, X + N / 2))
        for n in degrees
    ]
    equal(centered[0], 1, "centered Hahn n=0 unit")
    equal(centered[1], X, "centered Hahn n=1 central factor")

    def recurrence_coefficient(j):
        return (
            j * (j + 2 * r) / (4 * (2 * j + 2 * r - 1) * (2 * j + 2 * r + 1))
            * ((N + r + 1) ** 2 - (j + r) ** 2)
        )

    for j in range(1, 8):
        equal(
            centered[j + 1],
            X * centered[j] - recurrence_coefficient(j) * centered[j - 1],
            ("centered Hahn recurrence", j),
        )

    squarefree_cases = 0
    limit_cases = 0
    for n, polynomial in enumerate(centered):
        assert sp.Poly(polynomial, X).LC() == 1, ("monic", n)
        assert sp.Poly(polynomial, X, N).total_degree() <= n, ("total degree", n)
        equal(polynomial.subs(X, -X), (-1) ** n * polynomial, ("parity", n))
        grid = sp.prod(X - (sp.Rational(n - 1, 2) - j) for j in range(n))
        equal(polynomial.subs(N, n - 1), grid, ("split fiber", n))
        equal(
            sp.gegenbauer(n, 2, Z),
            sp.rf(4, n) / sp.rf(sp.Rational(5, 2), n) * sp.jacobi(n, r, r, Z),
            ("Gegenbauer-Jacobi relation", n),
        )
        epsilon = n % 2
        residual = sp.Poly(sp.cancel(polynomial / X**epsilon), X, N, domain=sp.QQ)
        if n < 2:
            equal(residual.as_expr(), 1, ("unit residual", n))
            continue
        constant = sp.Poly(residual.as_expr().subs(X, 0), N, domain=sp.QQ)
        assert constant.degree() > 0, ("nonconstant residual constant", n)
        assert constant.gcd(constant.diff()).degree() == 0, ("squarefree constant", n)
        squarefree_cases += 1

        # t^(n-epsilon) R(Z/t,1/t) at t=0 is its top homogeneous part at N=1.
        degree = n - epsilon
        assert residual.total_degree() == degree, ("residual total degree", n)
        limit = sum(
            coefficient * Z**x_degree
            for (x_degree, n_degree), coefficient in residual.terms()
            if x_degree + n_degree == degree
        )
        jacobi_limit = (
            sp.factorial(n) / sp.rf(n + 2 * r + 1, n)
            * sp.jacobi(n, r, r, 2 * Z) / Z**epsilon
        )
        equal(limit, jacobi_limit, ("centered Hahn Jacobi limit", n))
        limit_cases += 1
    return {
        "shape": "3/2",
        "degree_range_inclusive": [0, 8],
        "monicity_total_degree_parity_and_split_fiber_cases": len(centered),
        "recurrence_identities": 7,
        "gegenbauer_jacobi_relations": len(centered),
        "unit_residual_cases": 2,
        "squarefree_constant_cases": squarefree_cases,
        "jacobi_limit_identities": limit_cases,
    }


def radial_from_factorials(a, n):
    """The standard radial Zernike coefficient formula, independent of Jacobi."""
    return sum(
        (-1) ** j
        * sp.factorial(a + 2 * n - j)
        / (sp.factorial(j) * sp.factorial(n - j) * sp.factorial(a + n - j))
        * X ** (a + 2 * n - 2 * j)
        for j in range(n + 1)
    )


def eisenstein(polynomial, prime):
    coefficients = sp.Poly(polynomial, X, domain=sp.ZZ).all_coeffs()
    assert coefficients[0] % prime != 0, ("Eisenstein leading coefficient", prime)
    assert all(c % prime == 0 for c in coefficients[1:]), ("Eisenstein divisibility", prime)
    assert coefficients[-1] % prime**2 != 0, ("Eisenstein constant", prime)


def check_zernike():
    normalization_cases = 0
    for a in range(10):
        for n in range(7):
            radial = radial_from_factorials(a, n)
            jacobi = sp.jacobi(n, 0, a, Z)
            for d in (1, 2, 3):
                actual = radial.subs(X, X**d)
                expected = X ** (a * d) * jacobi.subs(Z, 2 * X ** (2 * d) - 1)
                equal(actual, expected, ("Zernike normalization", a, n, d))
                residual = sp.Poly(sp.cancel(actual / X ** (a * d)), X)
                assert residual.degree() == 2 * n * d
                assert residual.eval(0) != 0
                assert residual.eval(1) == 1
                normalization_cases += 1

    radial_exception = radial_from_factorials(6, 2)
    for d in range(1, 11):
        first, second = 3 * X ** (2 * d) - 2, 15 * X ** (2 * d) - 14
        equal(
            radial_exception.subs(X, X**d),
            X ** (6 * d) * first * second,
            ("Zernike exceptional factorization", d),
        )
        eisenstein(first, 2)
        eisenstein(second, 7)
        assert sp.Poly(first, X).gcd(sp.Poly(second, X)).degree() == 0
    return {
        "azimuthal_order_range_inclusive": [0, 9],
        "folded_index_range_inclusive": [0, 6],
        "normalization_power_exponents": [1, 2, 3],
        "normalization_identities": normalization_cases,
        "exception": {"a": 6, "n": 2},
        "exception_power_range_inclusive": [1, 10],
        "exception_factorizations": 10,
        "exception_eisenstein_factor_checks": 20,
        "exception_coprimality_checks": 10,
    }


def main():
    report = {
        "all_checks_pass": True,
        "sympy_version": sp.__version__,
        "scope": "Exact finite identity and normalization checks; not uniform irreducibility proofs.",
        "hahn_edges": check_hahn_edges(),
        "centered_hahn": check_centered_hahn(),
        "zernike": check_zernike(),
    }
    print(json.dumps(report, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
