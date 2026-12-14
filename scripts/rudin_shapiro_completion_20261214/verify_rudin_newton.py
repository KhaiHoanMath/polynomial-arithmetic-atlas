#!/usr/bin/env python3
"""Exact regressions for the proved Rudin--Shapiro Newton polygons.

This is a finite diagnostic of symbolic identities, not the proof of the
all-level theorem.  It uses integer coefficients and rational slopes only.
Requires python-flint.  Run with python -O is intentionally rejected.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path

from flint import fmpz_poly


def valuation_two(value: int) -> int:
    value = abs(int(value))
    if value == 0:
        raise ValueError("zero has no finite valuation")
    return (value & -value).bit_length() - 1


def lower_hull(poly: fmpz_poly) -> list[tuple[int, int]]:
    hull: list[tuple[int, int]] = []
    for exponent, coefficient in enumerate(poly):
        if not coefficient:
            continue
        point = (exponent, valuation_two(coefficient))
        while len(hull) >= 2:
            left, middle = hull[-2:]
            if ((middle[1] - left[1]) * (point[0] - middle[0])
                    < (point[1] - middle[1]) * (middle[0] - left[0])):
                break
            hull.pop()
        hull.append(point)
    return hull


def sides(hull: list[tuple[int, int]]) -> list[dict[str, object]]:
    return [
        {
            "width": right[0] - left[0],
            "root_valuation": str(Fraction(
                left[1] - right[1], right[0] - left[0]
            )),
        }
        for left, right in zip(hull, hull[1:])
    ]


def expected_p(k: int) -> list[tuple[int, int]]:
    m = k // 2
    if k % 2 == 0:
        return [(4**j - 1, m - j) for j in range(m + 1)]
    return [(0, m + 1), (1, m)] + [
        (2 * 4**j - 1, m - j) for j in range(1, m + 1)
    ]


def expected_s(k: int) -> list[tuple[int, int]]:
    m = k // 2
    if k % 2 == 0:
        return [(2 * 4**j - 1, m - 1 - j) for j in range(m)] + [
            (2**k - 1, 0)
        ]
    return [(0, m + 1), (1, m)] + [
        (4**j - 1, m - j) for j in range(1, m + 1)
    ] + [(2**k - 1, 0)]


def root_valuations(hull: list[tuple[int, int]]) -> set[Fraction]:
    return {
        Fraction(left[1] - right[1], right[0] - left[0])
        for left, right in zip(hull, hull[1:])
        if left[1] > right[1]
    }


def verify(max_level: int) -> dict[str, object]:
    x = fmpz_poly([0, 1])
    one = fmpz_poly([1])
    pp = [one]
    qq = [one]
    projections: dict[int, fmpz_poly] = {}
    rows = []
    for k in range(1, max_level + 1):
        power = x ** (2 ** (k - 1))
        pp.append(pp[-1] + power * qq[-1])
        qq.append(pp[-2] - power * qq[-1])
        p, q = pp[k], qq[k]
        degree = 2**k - 1
        assert p.degree() == q.degree() == degree
        assert list(p) == [
            (-1) ** ((i & (i >> 1)).bit_count())
            for i in range(degree + 1)
        ]
        reverse = fmpz_poly(list(p)[::-1])
        sign = (-1) ** (k - 1)
        projection = (p + sign * reverse) // 2
        projections[k] = projection
        assert 2 * projection == p + sign * reverse
        assert 2 * projection == p + q(-x)
        if k == 1:
            assert p == 1 + x and q == 1 - x
            continue
        assert p == 2 * pp[k - 2] + (power - 1) * qq[k - 1]
        if k == 2:
            assert projection == 1 - x**3
        else:
            e = 2 ** (k - 1) + 1
            f = pp[k - 2]
            f_reverse = fmpz_poly(list(f)[::-1])
            assert projection == f(x*x) + sign * x**e * f_reverse(x*x)
            assert projection == (2*x**e*projections[k - 2](x*x)
                                   + (1 - x**e)*f(x*x))
        shifted_p = p(x + 1)
        shifted_s = projection(x + 1)
        p_hull, s_hull = lower_hull(shifted_p), lower_hull(shifted_s)
        assert p_hull == expected_p(k), (k, "P", p_hull, expected_p(k))
        assert s_hull == expected_s(k), (k, "S", s_hull, expected_s(k))
        common = root_valuations(p_hull) & root_valuations(s_hull)
        assert common == ({Fraction(1)} if k % 2 else set())
        if k % 2:
            assert p(-1) == projection(-1) == 0
            residual, remainder = divmod(p, x + 1)
            assert not remainder and residual(-1) != 0
            m = k // 2
            assert lower_hull(residual(x + 1)) == [
                (2 * (4**j - 1), m - j) for j in range(m + 1)
            ]
        else:
            assert projection(1) == 0 and p(1) != 0
            assert projection.derivative()(1) != 0
        rows.append({
            "level": k,
            "degree": degree,
            "p_hull": p_hull,
            "s_hull": s_hull,
            "p_sides": sides(p_hull),
            "s_sides": sides(s_hull),
            "common_positive_root_valuations": sorted(map(str, common)),
        })
    return {
        "scope": "Finite exact regression; the all-level proof is symbolic.",
        "arithmetic": "Integer coefficients, exact v_2, rational slopes",
        "max_level": max_level,
        "checks": [
            "Defining P,Q recurrence and binary coefficient identity",
            "Projection/reversal sign and P two-step recurrence",
            "Both exact S two-step identities",
            "Complete shifted P and S lower hulls",
            "Odd residual hull and simple forced roots",
            "Disjoint positive root valuations except the odd forced root",
        ],
        "cases": rows,
        "status": "PASS",
    }


def main() -> None:
    if not __debug__:
        raise SystemExit("Do not run this regression with python -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-level", type=int, default=12)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("rudin_newton_checks.json"))
    args = parser.parse_args()
    if args.max_level < 2:
        parser.error("--max-level must be at least two")
    report = verify(args.max_level)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(f"PASS: exact identities and full P/S hulls at levels 2..{args.max_level}; "
          f"report={args.output}")


if __name__ == "__main__":
    main()
