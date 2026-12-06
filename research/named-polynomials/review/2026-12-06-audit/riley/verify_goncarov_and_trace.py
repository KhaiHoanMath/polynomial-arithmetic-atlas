#!/usr/bin/env python3
"""Exact regression checks for the two accompanying all-degree proofs.

These finite checks verify normalization and identities. They are not a
replacement for the all-degree monodromy and ramification arguments.
"""
import json
from pathlib import Path
import sympy as s

OUT = Path(__file__).with_name("goncarov_trace_certificate.json")
x, a, t, u, v, z = s.symbols("x a t u v z")


def goncarov(nodes):
    """Monic derivative interpolation by triangular elimination."""
    n = len(nodes)
    coefficients = {n: s.Integer(1)}
    for j in range(n - 1, -1, -1):
        coefficients[j] = s.expand(-sum(
            s.binomial(r, j) * coefficients[r] * nodes[j] ** (r-j)
            for r in range(j + 1, n + 1)
        ))
    return s.Poly(sum(coefficients[j] * x**j for j in range(n+1)), x)


def indexed_recurrence(initial0, initial1, multiplier, bound):
    out = {0: s.expand(initial0), 1: s.expand(initial1)}
    for q in range(1, bound):
        out[q+1] = s.expand(multiplier*out[q] - out[q-1])
    for q in range(0, -bound, -1):
        out[q-1] = s.expand(multiplier*out[q] - out[q+1])
    return out


results = {"review_date": "2026-12-06", "arithmetic": "exact rational/integer",
           "status": "unpublished companion arguments, independently audited",
           "limitations": "Finite checks verify identities; all-degree conclusions use the proofs."}

node_checks = 0
examples = {}
for n in range(1, 9):
    nodes = s.symbols(f"b0:{n}")
    g = goncarov(nodes)
    assert g.LC() == 1 and g.degree() == n
    for j in range(n):
        assert s.expand(g.diff((x, j)).as_expr().subs(x, nodes[j])) == 0
        node_checks += 1
    assert s.rem(g.as_expr(), x-nodes[0], x) == 0
    if n in (2, 3, 4):
        examples[str(n)] = str(g.as_expr())
results["independent_node_conditions"] = {"degrees": [1, 8], "conditions": node_checks,
                                        "passed": True, "examples": examples}

for n in range(2, 31):
    g = goncarov([a, s.Integer(1)] + [s.Integer(0)]*(n-2))
    target = x**n-n*x-(a**n-n*a)
    assert s.expand(g.as_expr()-target) == 0
    residual = s.Poly(s.div(target, x-a, x)[0], x)
    assert s.gcd(residual, residual.diff()).degree() == 0
results["rational_morse_specialization"] = {
    "degrees": [2, 30], "polynomials": 29, "passed": True,
    "grid": "z1=1; z2=...=z_(n-1)=0; z0=a transcendental",
    "formula": "g_n=x^n-n*x-(a^n-n*a)",
    "critical_points": "xi^(n-1)=1",
    "critical_values": "-(n-1)*xi (pairwise distinct)",
}

witness_checks = 0
for n in range(3, 31):
    g = s.Poly(x*(x-1)**2*s.prod(x-j for j in range(2, n-1)), x)
    f = g.exquo(s.Poly(x, x))
    assert s.gcd(f, f.diff()).degree() == 1
    for j in range(1, n):
        q = g.diff((x, j))
        assert s.gcd(q, q.diff()).degree() == 0
        witness_checks += 1
results["discriminant_divisor_witness"] = {
    "degrees": [3, 30], "derivative_checks": witness_checks, "passed": True,
    "formula": "x*(x-1)^2*product(x-j,j=2,...,n-2)",
}

bound = 15
T = u**2+(4-t**2)*u+2
B = u**2-(u+1)*(t**2-5)
H = indexed_recurrence(1, t**2-3-u, T, bound)
P = indexed_recurrence(1, 1-u, u**2+2, bound)
S = indexed_recurrence(0, 1, z, bound+1)
for q in range(-bound, bound+1):
    h = H[q]
    assert s.expand(h.subs(t, 2)-P[q]) == 0
    yoon = S[q+1].subs(z, T)-B*S[q].subs(z, T)
    assert s.expand(h-yoon) == 0
    # Clear (v-1); negative powers are legitimate Laurent monomials.
    tracezero = s.expand(
        (v-1)*h.subs(t, 0).subs(u, v+1/v-2)
        + v**(2*q)-v**(1-2*q)
    )
    assert tracezero == 0
    if q:
        d = 2*q-1 if q > 0 else -2*q
        assert s.Poly(h, u).degree() == d
        assert s.Poly(h, u).LC() == (-1 if q > 0 else 1)
        assert abs(4*q-1) == 2*d+1
results["twist_variable_trace_normalization"] = {
    "signed_indices": [-bound, bound], "polynomials": 2*bound+1,
    "passed": True,
    "checks": ["Yoon equations (5)-(6)", "parabolic t=2",
               "trace-zero Laurent identity", "degree and unit leading coefficient",
               "N=abs(4*q-1)=2*d+1"],
    "examples": {str(q): str(H[q]) for q in (-1, 0, 1, 2)},
}
OUT.write_text(json.dumps(results, indent=2, ensure_ascii=False)+"\n")
print(json.dumps({"output": str(OUT), "all_checks_passed": True,
                  "node_conditions": node_checks,
                  "witness_derivatives": witness_checks,
                  "trace_polynomials": 2*bound+1}))
