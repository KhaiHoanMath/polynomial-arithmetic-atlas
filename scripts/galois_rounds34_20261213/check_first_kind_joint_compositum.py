#!/usr/bin/env python3
"""Independent exact regression for a residual/full first-kind splitting field.

Run with Python 3 and SymPy.  No atlas source or supplied output is read or
modified; the exact defining polynomials and generators are written below.
The field degrees come from primitive-element minimal polynomials, not from
the proposed Kummer order formula.

For n=3, epsilon=-1, D_3(Y)+2D_2(Y)=(Y+1)(Y^2+Y-4).
If a=(-1+sqrt(17))/2 and a*b=-4, the residual splitting fields are
  m=2: Q(i, sqrt(a)),       sqrt(b)=2*i/sqrt(a);
  m=4: Q(i, fourthroot(a)), fourthroot(b)=(1+i)/fourthroot(a).
They contain all roots, and conversely i is a ratio of roots (m=4), or
is recovered from sqrt(a)*sqrt(b)/2 (m=2).  The full polynomial adds
X^m+1.  For m=2 its roots are already present.  For m=4 adjoining a
primitive eighth root is equivalent to adjoining sqrt(2), because i is
already present.  These facts identify the fields before degree computation.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from time import perf_counter

import sympy as sp
from sympy.polys.numberfields import to_number_field


def run() -> dict:
    x = sp.Symbol("x")
    y = sp.Symbol("y")
    a = (sp.sqrt(17) - 1) / 2
    b = -(sp.sqrt(17) + 1) / 2
    assert sp.expand(a * b) == -4
    assert sp.expand((y + 1) * (y**2 + y - 4)) == y**3 + 2*y**2 - 3*y - 4
    cases = []
    for m, residual_degree, full_degree in [(2, 8, 8), (4, 16, 32)]:
        residual = x**(2*m) + x**m - 4
        raw = (x**m + 1) * residual
        assert sp.expand(raw) == x**(3*m) + 2*x**(2*m) - 3*x**m - 4
        root_a = a ** sp.Rational(1, m)
        root_b = (2*sp.I/root_a) if m == 2 else ((1+sp.I)/root_a)
        assert sp.simplify(root_a**m - a) == 0
        assert sp.simplify(root_b**m - b) == 0
        assert sp.simplify(residual.subs(x, root_a)) == 0
        assert sp.simplify(residual.subs(x, root_b)) == 0
        for full, expected in [(False, residual_degree), (True, full_degree)]:
            generators = [sp.I, root_a]
            if full and m == 4:
                generators.append(sp.sqrt(2))
            start = perf_counter()
            primitive = to_number_field(generators)
            polynomial = primitive.minpoly
            degree = int(polynomial.degree())
            assert degree == expected, (m, full, degree, expected)
            # The computed primitive element must really contain each generator.
            for generator in generators:
                to_number_field(generator, primitive)
            cases.append({
                "n": 3, "epsilon": -1, "m": m,
                "adjoin_removed_factor_roots": full,
                "degree": degree,
                "primitive_minpoly_coefficients": [str(c) for c in polynomial.all_coeffs()],
                "seconds": round(perf_counter() - start, 4),
            })
    return {
        "status": "passed",
        "sympy_version": sp.__version__,
        "method": "Exact primitive-element minimal polynomials and exact generator containment; no Kummer order formula",
        "cases": cases,
    }


if __name__ == "__main__":
    result = run()
    rendered = json.dumps(result, indent=2) + "\n"
    if len(sys.argv) == 1:
        print(rendered, end="")
    elif len(sys.argv) == 3 and sys.argv[1] == "--json":
        Path(sys.argv[2]).write_text(rendered, encoding="utf-8")
    else:
        raise SystemExit("Usage: check_first_kind_joint_compositum.py [--json OUTPUT]")
