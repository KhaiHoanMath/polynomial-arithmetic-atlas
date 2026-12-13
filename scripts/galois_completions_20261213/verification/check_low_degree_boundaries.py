#!/usr/bin/env python3
"""Exact diagnostics for the separately proved quadratic and linear cases."""
from pathlib import Path
import json
import sympy as s

x = s.symbols("x")
checks = []
for a in [2, -2, 3, -3]:
    for m in range(1, 9):
        polynomial = s.Poly(x**(2*m) - a*x**m - 2, x)
        assert polynomial.is_irreducible
        checks.append({"coefficient": a, "power": m, "irreducible": True})
    for m in (2, 3):
        polynomial = s.Poly(x**(2*m) - a*x**m - 2, x)
        group, _ = s.polys.numberfields.galois_group(polynomial)
        expected = 2*m*m*s.totient(m)
        assert group.order() == expected
        checks.append({"coefficient": a, "power": m,
                       "exact_group_order": int(group.order())})
for epsilon in [1, -1]:
    for m in range(1, 13):
        assert s.Poly(x**m - 6*epsilon, x).is_irreducible
        checks.append({"linear_coefficient_sign": epsilon,
                       "power": m, "irreducible": True})

Path(__file__).with_name("quadratic_and_linear_boundary_checks.json").write_text(
    json.dumps({"status": "passed", "exact_diagnostics": len(checks),
                "checks": checks}, indent=2) + "\n")
print(f"Passed {len(checks)} exact low-degree boundary diagnostics.")
