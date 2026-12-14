#!/usr/bin/env python3
"""Exact regression for fixed factors of negative-integral Laguerre pencils.

Reconstruct the monic polynomial directly from the finite coefficient formula
in DLMF 18.5.12; do not read rendered prose, supplied outputs, or a Laguerre
implementation.  Over Q(t), check the actual irreducible fixed factors and
their multiplicities, their coprimality with the moving pencil, and the exact
squarefree splitting polynomial.  In particular, B=0 has the fixed root 0
with multiplicity d*m, whereas B!=0 has distinct fixed roots of multiplicity m.

These small exact cases guard the boundary statement; the proof for arbitrary
degrees is the finite-sum identity together with the nonzero moving value at
Y=0, not an inference from this grid.  Run with Python 3 and SymPy.
"""
from __future__ import annotations

import argparse
from functools import lru_cache
import json
from math import factorial, prod
from pathlib import Path
from time import perf_counter

import sympy as sp


X, Y, t = sp.symbols("X Y t")
K = sp.QQ.frac_field(t)


@lru_cache(maxsize=None)
def monic_laguerre(n: int, alpha: int) -> sp.Expr:
    """(-1)^n n! L_n^(alpha)(Y), from its polynomial finite sum."""
    coefficients = []
    for j in range(n + 1):
        rising = prod(alpha + j + 1 + k for k in range(n - j))
        coefficient = sp.Rational(
            (-1) ** (n + j) * factorial(n) * rising,
            factorial(n - j) * factorial(j),
        )
        coefficients.append(coefficient * Y**j)
    result = sp.Poly(sum(coefficients), Y, domain=sp.QQ)
    assert result.degree() == n and result.LC() == 1
    return result.as_expr()


def multiplicity(polynomial: sp.Poly, factor: sp.Poly) -> int:
    """Compute the exact exponent by division, without a proposed formula."""
    value = 0
    while True:
        quotient, remainder = polynomial.div(factor)
        if not remainder.is_zero:
            return value
        polynomial = quotient
        value += 1


def check_case(n: int, m: int, d: int, b: int,
               A: int = 1, D: int = 1, B: int = 0) -> dict:
    assert n >= 2 and 1 <= m < n and d >= 1 and b >= 1 and A * D != 0
    label = (n, m, d, b, A, D, B)
    coordinate = A * X**d + B
    actual = sp.Poly(
        sp.expand(monic_laguerre(n, -m).subs(Y, coordinate)
                  - D * t**b * monic_laguerre(n - 1, -m).subs(Y, coordinate)),
        X, domain=K,
    )
    residual_degree = n - m
    moving_in_y = monic_laguerre(residual_degree, m) - D * t**b * monic_laguerre(residual_degree - 1, m)
    moving = sp.Poly(sp.expand(moving_in_y.subs(Y, coordinate)), X, domain=K)
    fixed = sp.Poly(coordinate, X, domain=K)

    assert actual == fixed**m * moving, (label, "finite-sum factorization")
    expected_at_zero = (-1) ** residual_degree * prod(
        m + 1 + j for j in range(residual_degree - 1)
    ) * (n + D * t**b)
    assert sp.expand(moving_in_y.subs(Y, 0) - expected_at_zero) == 0, label
    assert expected_at_zero != 0
    assert fixed.gcd(moving).degree() == 0, (label, "fixed/moving coprimality")
    assert moving.gcd(moving.diff()).degree() == 0, (label, "moving separability")

    factor_data = []
    for expression, fixed_exponent in sp.factor_list(coordinate, X)[1]:
        factor = sp.Poly(expression, X, domain=K).monic()
        actual_exponent = multiplicity(actual, factor)
        expected_exponent = d * m if B == 0 else m
        assert fixed_exponent == (d if B == 0 else 1), label
        assert actual_exponent == expected_exponent, (
            label, str(expression), actual_exponent, expected_exponent
        )
        factor_data.append({"factor": str(factor.as_expr()), "multiplicity": actual_exponent})

    fixed_support = sp.Poly(X, X, domain=K) if B == 0 else fixed.monic()
    expected_squarefree = (fixed_support * moving).monic()
    actual_squarefree = actual.sqf_part().monic()
    assert actual_squarefree == expected_squarefree, (label, "squarefree splitting polynomial")
    assert (fixed * moving).sqf_part().monic() == actual_squarefree, label
    assert actual_squarefree.degree() == d * residual_degree + (1 if B == 0 else d), label
    return {
        "n": n, "alpha": -m, "d": d, "b": b, "A": A, "D": D, "B": B,
        "fixed_factors": factor_data,
        "distinct_root_degree": actual_squarefree.degree(),
    }


def run() -> dict:
    start = perf_counter()
    cases = [
        (n, m, d, 2, 1, 1, B)
        for n in range(2, 6)
        for m in range(1, n)
        for d in (1, 2, 3)
        for B in (0, -1)
    ]
    # The reported counterexample, split linear moving pencils, and nonunit
    # spectral/parameter multipliers exercise three distinct boundary risks.
    counterexample = (3, 1, 2, 1, 1, 1, 0)
    cases.append(counterexample)
    cases.extend((n, n - 1, 2, 2, 1, 1, n) for n in range(2, 6))
    cases.extend((4, 2, 4, 3, 2, -3, B) for B in (0, 2))
    results = [check_case(*case) for case in cases]
    example = results[cases.index(counterexample)]
    assert example["fixed_factors"] == [{"factor": "X", "multiplicity": 2}]
    return {
        "status": "passed", "sympy_version": sp.__version__,
        "cases": len(results),
        "zero_shift_cases": sum(result["B"] == 0 for result in results),
        "nonzero_shift_cases": sum(result["B"] != 0 for result in results),
        "method": "Finite coefficients, exact factor valuations, gcds and squarefree parts over Q(t)",
        "counterexample": example,
        "seconds": round(perf_counter() - start, 4),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="Optional result file; no source or output is otherwise modified")
    args = parser.parse_args()
    rendered = json.dumps(run(), indent=2) + "\n"
    if args.json:
        args.json.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
