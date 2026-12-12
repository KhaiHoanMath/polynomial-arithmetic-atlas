#!/usr/bin/env python3
"""Exact checks of every displayed Gegenbauer degeneration through n=24.

These are diagnostics for the symbolic all-index proof, not finite evidence
standing in place of the proof.
"""
import json
from pathlib import Path
import sympy as sp

X, Y, Z, lam = sp.symbols("X Y Z lam")
records = []
for n in range(2, 25):
    m, eps = divmod(n, 2)
    s = m + eps
    P = sp.Poly(sum(
        (-1) ** (m - j) * 2 ** (2*j + eps) * sp.rf(lam + s, j)
        / (sp.factorial(m-j) * sp.factorial(2*j + eps)) * Y**j
        for j in range(m + 1)
    ).expand(), Y, lam)
    p0 = (-1)**m * 2**eps / sp.factorial(m)
    expected = sp.gegenbauer(n, lam, X)
    rebuilt = sp.rf(lam, s) * X**eps * P.as_expr().subs(Y, X**2)
    assert sp.expand(expected - rebuilt) == 0
    F = sp.Poly(sum(
        coefficient * Z**(m-powerY) * lam**powerL / p0
        for (powerY, powerL), coefficient in P.terms()
    ), Z, lam)
    assert sp.Poly(F.as_expr(), Z).LC() == 1
    constant = F.as_expr().subs(Z, 0)
    expected_constant = (-1)**m * 4**m * sp.factorial(m) / sp.factorial(n) * sp.rf(lam+s, m)
    assert sp.expand(constant - expected_constant) == 0
    for j in range(1, m+1):
        K = n-j
        q = n-2*j
        Cn = expected.subs(lam, -K)
        Cq = sp.gegenbauer(q, lam, X).subs(lam, -K)
        assert sp.expand(Cn-Cq) == 0
        assert sp.degree(Cq, X) == q
        assert Cq.subs(X, 1) != 0 and Cq.subs(X, -1) != 0
        assert sp.gcd(sp.Poly(Cq, X), sp.Poly(sp.diff(Cq, X), X)).degree() == 0
        fiber = sp.Poly(F.as_expr().subs(lam, -K), Z)
        B = sp.Poly(sp.div(fiber, sp.Poly(Z**j, Z))[0], Z)
        assert fiber == sp.Poly(Z**j, Z)*B
        assert B.degree() == m-j and B.eval(0) != 0
        assert sp.gcd(B, B.diff()).degree() == 0
        derivative = sp.diff(constant, lam).subs(lam, -K)
        assert derivative != 0
        records.append({"degree":n,"cluster_size":j,"parameter":-K,"passed":True})

data = {
    "purpose":"Exact diagnostics of the complete all-index proof",
    "sympy_version":sp.__version__,
    "degrees":"2 through 24",
    "degree_checks":23,
    "cluster_checks":len(records),
    "all_passed":True,
    "records":records,
}
Path(__file__).with_name("gegenbauer_generic_verification.json").write_text(json.dumps(data,indent=2)+"\n")
print(json.dumps({k:data[k] for k in ["degrees","degree_checks","cluster_checks","all_passed"]}))

