#!/usr/bin/env python3
"""Exact diagnostics for the all-degree proof, not a substitute for that proof.

For every stated shape and n <= 12, verify monicity, total degree, the
completely split fiber, the exact simple-zero derivative, the constant term,
and the rational Jacobi limit. Also replay both exceptional formulas.
"""

import json
from pathlib import Path
import sympy as sp

X, N, Y = sp.symbols("X N Y")


def monic_hahn(n, a, b):
    c = sp.rf(a + 1, n) / sp.rf(n + a + b + 1, n)
    terms = []
    for k in range(n + 1):
        coefficient = (
            c * sp.rf(-n, k) * sp.rf(n + a + b + 1, k)
            / (sp.rf(a + 1, k) * sp.factorial(k))
        )
        terms.append(coefficient * sp.rf(-X, k) * sp.rf(-N + k, n - k))
    return sp.Poly(sp.Add(*terms).expand(), X, N), c


records = []
for j in range(1, 10):
    for a, b in [(j, 0), (0, j)]:
        for n in range(1, 13):
            F, c = monic_hahn(n, a, b)
            expression = F.as_expr()
            assert sp.Poly(expression, X).LC() == 1
            assert F.total_degree() == n
            split = sp.prod(X - r for r in range(n))
            assert sp.expand(expression.subs(N, n - 1) - split) == 0
            constant = expression.subs(X, 0)
            assert sp.expand(constant - c * sp.rf(-N, n)) == 0
            dN = sp.diff(expression, N).subs({X: 0, N: n - 1})
            dX = sp.diff(expression, X).subs({X: 0, N: n - 1})
            assert dN == (-1) ** n * c * sp.factorial(n - 1)
            assert dX == (-1) ** (n - 1) * sp.factorial(n - 1)
            assert sp.cancel(-dN / dX) == c and c != 0
            limit = sp.Add(*[
                coefficient * Y ** powerX
                for (powerX, powerN), coefficient in F.terms()
                if powerX + powerN == n
            ])
            expected = (
                (-1) ** n * sp.factorial(n)
                / sp.rf(n + a + b + 1, n)
                * sp.jacobi(n, a, b, 1 - 2 * Y)
            )
            assert sp.expand(limit - expected) == 0
            assert sp.degree(limit, Y) == n
            assert sp.gcd(sp.Poly(limit, Y), sp.Poly(sp.diff(limit, Y), Y)).degree() == 0
            records.append({
                "shape": [a, b], "degree": n, "passed": True,
                "simple_zero_root_derivative": str(c),
            })

exceptions = []
for a, b, sign in [(4, 0, 1), (0, 4, -1)]:
    F, _ = monic_hahn(3, a, b)
    target = X * (5 * X**2 + sign * 6 * X + 3) / 5
    assert sp.expand(F.as_expr().subs(N, 0) - target) == 0
    assert sp.discriminant(5 * X**2 + sign * 6 * X + 3, X) == -24
    exceptions.append({"shape": [a, b], "degree": 3, "passed": True})

for a, b in [(6, 0), (0, 6)]:
    F, _ = monic_hahn(2, a, b)
    D = sp.factor(sp.discriminant(F.as_expr(), X))
    expected = (16 * N**2 + 128 * N + 81) / 225
    assert sp.cancel(D - expected) == 0
    assert sp.discriminant(16 * N**2 + 128 * N + 81, N) == 11200
    exceptions.append({"shape": [a, b], "degree": 2, "passed": True})

result = {
    "purpose": "Exact diagnostics of identities used in an all-degree proof",
    "sympy_version": sp.__version__,
    "scope": "All 18 ordered endpoint shapes, every n from 1 through 12",
    "family_checks": len(records),
    "exception_checks": len(exceptions),
    "all_passed": True,
    "records": records,
    "exceptions": exceptions,
}
destination = Path(__file__).with_name("hahn_fixed_edge_verification.json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: result[key] for key in [
    "scope", "family_checks", "exception_checks", "all_passed"
]}))

