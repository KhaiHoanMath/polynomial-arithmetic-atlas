#!/usr/bin/env python3
"""Independent normalization checks; not numerical evidence for all-degree groups."""
import json
from pathlib import Path
import sympy as s

x, a, b, y, eps = s.symbols("x a b y eps")
indices = [(1,1),(1,2),(2,1),(2,2),(1,3),(3,1),(1,1,1),(1,2,1)]
records = []

for ns in indices:
    N = sum(ns)
    alphas = s.symbols(f"A0:{len(ns)}")
    cs = s.symbols(f"c0:{len(ns)}")
    shifts, offset = {}, 0
    for A, n in zip(alphas, ns):
        shifts[A] = a+offset
        offset += n
    operator_constants = [A+j for A,n in zip(alphas,ns) for j in range(1,n+1)]
    # First-kind Laguerre: conjugated Euler factors acting on 1.
    LI = s.Integer(1)
    for c in operator_constants:
        LI = s.expand(x*s.diff(LI,x)+(c-x)*LI)
    LI = s.expand((-1)**N*LI)
    lag = s.expand((-1)**N*s.factorial(N)*s.assoc_laguerre(N,a,x))
    assert s.expand(LI.subs(shifts)-lag) == 0
    # Jacobi-Pineiro: cancel powers (1-x) exactly at every step.
    JP = s.Integer(1)
    for k,c in enumerate(operator_constants):
        JP = s.expand(x*(1-x)*s.diff(JP,x)+(c*(1-x)-x*(N+b-k))*JP)
    leading = (-1)**N*s.prod(s.rf(N+b+A+1,n) for A,n in zip(alphas,ns))
    assert s.expand(s.Poly(JP,x).LC()-leading) == 0
    jac = s.Poly(s.jacobi(N,b,a,2*x-1),x)
    assert s.expand(JP.subs(shifts)*jac.LC()-jac.as_expr()*leading.subs(shifts)) == 0
    # Second-kind Laguerre: a polynomial in the ordinary derivative.
    Q = s.Poly(s.prod((y-c)**n for c,n in zip(cs,ns)), y)
    numerator = sum(Q.nth(k)*s.ff(N+a,k)*x**(N-k) for k in range(N+1))
    denom = (-1)**N*s.prod(c**n for c,n in zip(cs,ns))
    LII_spec = s.expand(numerator.subs({c:1 for c in cs})/denom.subs({c:1 for c in cs}))
    assert s.expand(LII_spec-lag) == 0
    records.append({"multi_index":ns,"degree":N,
                    "laguerre_I":True,"jacobi_pineiro":True,
                    "jacobi_leading_coefficient":True,"laguerre_II":True})
    print(json.dumps({"checked_multi_index":ns}), flush=True)

for N in range(1,7):
    jac = s.Poly(s.jacobi(N,b,a,2*x-1),x)
    formula = sum(
        (-1)**(N+j)*s.binomial(N,j)*s.rf(a+j+1,N-j)*x**j
        /s.prod(1+eps*(N+a+1+ell) for ell in range(j,N))
        for j in range(N+1)
    )
    for j in range(N+1):
        actual = (jac.nth(j)/jac.LC()).subs(b,1/eps)*eps**(j-N)
        expected_coefficient = (
            (-1)**(N+j)*s.binomial(N,j)*s.rf(a+j+1,N-j)
            /s.prod(1+eps*(N+a+1+ell) for ell in range(j,N))
        )
        assert s.cancel(actual-expected_coefficient) == 0
    expected = s.expand((-1)**N*s.factorial(N)*s.assoc_laguerre(N,a,x))
    assert s.expand(formula.subs(eps,0)-expected) == 0
    print(json.dumps({"checked_jacobi_limit_degree":N}), flush=True)

out={"review_date":"2026-12-06","all_checks_passed":True,
     "scope":"Exact normalization and specialization identities only",
     "multi_indices":records,
     "explicit_jacobi_limit_degrees":[1,6]}
path=Path(__file__).with_name("multiple_orthogonal_certificate.json")
path.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"output":str(path),"multi_indices":len(records),
                  "explicit_limit_degrees":6,"all_checks_passed":True}))
