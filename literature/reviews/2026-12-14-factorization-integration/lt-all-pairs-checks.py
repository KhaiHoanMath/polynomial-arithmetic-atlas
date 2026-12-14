#!/usr/bin/env python3
"""Exact diagnostics for the all-pairs LT reciprocity/trace proof.

The finite checks supplement the written all-parameter argument.  They do
not certify irreducibility or groups outside the explicitly checked range.
"""

from collections import Counter
from math import gcd
import json
from pathlib import Path
import sympy as sp


X, Y = sp.symbols("X Y")
BOUND = 32
S = [sp.Poly(2, Y), sp.Poly(Y, Y)]
for _ in range(1, BOUND):
    S.append(sp.Poly(Y, Y) * S[-1] - S[-2])


def lt(a, b):
    return sp.Poly(X ** (2 * b) - X ** (b + a) - X ** b - X ** (b - a) + 1, X)


def lift(q):
    """Expand without symbolic Laurent simplification."""
    d = q.degree()
    out = sp.Poly(0, X)
    for (j,), c in q.terms():
        for k in range(j + 1):
            out += sp.Poly(c * sp.binomial(j, k) * X ** (d + j - 2 * k), X)
    return out


def key(q):
    return tuple(map(int, q.monic().all_coeffs()))


records = []
for b in range(2, BOUND + 1):
    for a in range(1, b):
        L = lt(a, b)
        Q = S[b] - S[a] - sp.Poly(1, Y)
        assert lift(Q) == L, (a, b, "trace identity")
        norm = sum(abs(c) for c in (L * L).all_coeffs())
        assert norm == (13 if b == 2 * a else 21 if b == 3 * a else 25), (a, b, "norm")
        assert L.eval(1) == -1
        minus_one = -1 if a % 2 == 0 and b % 2 == 0 else 1 if a % 2 and b % 2 else 3 if a % 2 else 5
        assert L.eval(-1) == minus_one, (a, b, "sign at minus one")
        _, qf = Q.factor_list()
        _, lf = L.factor_list()
        expected = {key(lift(q)): e for q, e in qf}
        observed = {key(f): e for f, e in lf}
        assert expected == observed, (a, b, "irreducible correspondence")
        for f, e in lf:
            assert f.degree() % 2 == 0, (a, b, "odd factor")
            assert f.all_coeffs() == f.all_coeffs()[::-1], (a, b, "nonreciprocal factor")
        records.append({"a": a, "b": b, "gcd": gcd(a, b), "square_norm": int(norm),
                        "trace_factor_degrees": [q.degree() for q, _ in qf],
                        "lift_factor_degrees": [f.degree() for f, _ in lf],
                        "multiplicities": [int(e) for _, e in qf]})

# The collision calculation is also checked directly in the sparse support,
# independently of polynomial factorization, over a substantially larger box.
for b in range(2, 501):
    for a in range(1, b):
        signed = {0: 1, b - a: -1, b: -1, b + a: -1, 2 * b: 1}
        coefficients = Counter()
        for i, c in signed.items():
            for j, d in signed.items():
                coefficients[i + j] += c * d
        assert sum(abs(v) for v in coefficients.values()) == (13 if b == 2 * a else 21 if b == 3 * a else 25)

# Scope regression: the three coprime cyclotomic orders do not persist
# unchanged when arbitrary common divisors of the parameters are allowed.
assert lt(3, 18).rem(sp.Poly(sp.cyclotomic_poly(18, X), X)).is_zero
assert lt(5, 30).rem(sp.Poly(sp.cyclotomic_poly(30, X), X)).is_zero
assert not lt(1, 6).rem(sp.Poly(sp.cyclotomic_poly(6, X), X))

small_groups = []
for a, b, expected_order in [(1, 2, 8), (1, 3, 24)]:
    group, _ = sp.polys.numberfields.galois_group(lt(a, b))
    assert group.order() == expected_order
    small_groups.append({"a": a, "b": b, "degree": 2 * b, "group_order": int(group.order())})

report = {
    "date": "2026-12-14",
    "scope": f"All integer pairs 0<a<b<={BOUND}; exact rational factorizations of both the trace and the original polynomial",
    "factorization_pairs_checked": len(records),
    "noncoprime_pairs_checked": sum(r["gcd"] > 1 for r in records),
    "sparse_collision_pairs_checked": 500 * 499 // 2,
    "passed": True,
    "small_group_checks": small_groups,
    "limitations": "Finite diagnostics only. The all-pairs theorem is proved in the accompanying written argument; unrestricted trace factorization and Galois classifications remain unresolved.",
    "records": records,
}
destination = Path(__file__).with_name("lt-all-pairs-checks.json")
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({k: v for k, v in report.items() if k != "records"}, indent=2))
