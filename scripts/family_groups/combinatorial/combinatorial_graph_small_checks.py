"""Exact diagnostic checks for the graph all-power group theorem.

These examples and identities are not inputs to the uniform proof.
"""
import json
from pathlib import Path
import sympy as s

X, z1, z2, a, t1, t2, c1, c2, gamma = s.symbols(
    "X z1 z2 a t1 t2 c1 c2 gamma"
)
M = s.Matrix([[z1**2, a], [a, z2**2]])
F = s.expand((X**2 * s.eye(2) - M).det())
expected = X**4 - (z1**2 + z2**2) * X**2 + z1**2 * z2**2 - a**2
assert s.expand(F - expected) == 0
assert s.expand(F.subs(X, 0) - (z1 * z2 - a) * (z1 * z2 + a)) == 0

H = (X - c1 - t1) * (X - c2 - t2) - a**2
at = {X: gamma, t1: gamma - c1 + s.I*a, t2: gamma - c2 - s.I*a}
assert s.simplify(H.subs(at)) == 0
assert s.simplify(s.diff(H, X).subs(at)) == 0
assert s.diff(H, X, 2) == 2
J = s.Matrix([[s.diff(H, t1), s.diff(H, t2)],
              [s.diff(H, X, t1), s.diff(H, X, t2)]]).subs(at)
assert s.simplify(J.det() - 2*s.I*a) == 0

results = []
for d in (1, 2, 3):
    f = X**(2*d) - 5*X**d + 3
    G, alternating = s.polys.numberfields.galois_group(f, X)
    expected_order = {1: 2, 2: 8, 3: 36}[d]
    assert int(G.order()) == expected_order
    assert s.Poly(f, X).is_irreducible
    results.append({
        "d": d,
        "polynomial": str(f),
        "irreducible": True,
        "arithmetic_group_order": int(G.order()),
        "alternating": bool(alternating),
    })

result = {
    "purpose": "Illustrations and symbolic identity checks; not inputs to the uniform proof",
    "two_by_two_power_determinant": str(F),
    "factorable_constant_term": str(s.factor(F.subs(X, 0))),
    "double_root_jacobian": str(s.simplify(J.det())),
    "specializations": results,
}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
