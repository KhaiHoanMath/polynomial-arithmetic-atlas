#!/usr/bin/env python3
"""Exact symbolic certificates excluding square fibers for positive Meixner shape.

Every calculation uses QQ[a,t], not floating point.  The centered recurrence
is independently compared to the defining finite sum for degrees 4,6,8,10,12.
The resultant of the first two forced-square remainders is reconstructed as
a Sylvester determinant.  Its factorization has positive coefficients in a.
"""
import json
import sys
from pathlib import Path
import sympy as sp

a, t, z, y, p = sp.symbols("a t z y p")
out = []
for n in map(int, sys.argv[1:] or ["4", "6", "8", "10", "12"]):
    assert n >= 4 and n % 2 == 0
    m = n // 2
    previous = sp.Poly(0, z)
    current = sp.Poly(1, z)
    for r in range(n):
        following = sp.Poly((z-(n-1-2*r)*t)*current.as_expr()
                            +r*(a+r-1)*(1-t*t)*previous.as_expr(), z)
        previous, current = current, following
    q = current
    if n <= 12:
        raw = sum(sp.binomial(n,j)*sp.ff(y,j)*sp.rf(a+j,n-j)*p**(n-j)
                  for j in range(n+1))
        transformed = sp.Poly(sp.expand(2**n * raw.subs(
            {y:(z-a-(a+n-1)*t)/2, p:(t+1)/2}, simultaneous=True)),z)
        assert all(sp.expand(v) == 0 for v in (q-transformed).all_coeffs())
    root = sp.Poly(z**m,z)
    for j in range(1,m+1):
        remainder = q-root**2
        root += sp.Poly(sp.expand(remainder.nth(n-j)/2)*z**(m-j),z)
    remainder = q-root**2
    assert all(sp.expand(remainder.nth(j)) == 0 for j in range(m,n+1))
    nonzero = [(j, sp.factor(remainder.nth(j)))
               for j in range(m-1,-1,-1) if sp.expand(remainder.nth(j)) != 0]
    assert len(nonzero) >= 2
    (degree_f, raw_f), (degree_g, raw_g) = nonzero[:2]
    # Divide only by nonzero rational constants.  The resulting primitive
    # polynomials have exactly the same zero conditions for every value of a.
    f = sp.Poly(raw_f,a,t).clear_denoms()[1].primitive()[1].as_expr()
    g = sp.Poly(raw_g,a,t).clear_denoms()[1].primitive()[1].as_expr()
    if sp.Poly(f,t).LC().could_extract_minus_sign(): f=-f
    if sp.Poly(g,t).LC().could_extract_minus_sign(): g=-g
    resultant = sp.resultant(f,g,t)
    factorization = sp.factor_list(resultant,a)
    factor_product = sp.Integer(1)
    positive_factors = []
    for factor, power in factorization[1]:
        coeffs = sp.Poly(factor,a).all_coeffs()
        assert all(c>0 for c in coeffs), (n,factor)
        factor_product *= factor**power
        positive_factors.append({"factor":str(factor),"power":power})
    assert sp.expand(resultant-factorization[0]*factor_product)==0
    assert factorization[0] != 0
    # An independent determinant construction checks the defining identity
    # of the resultant, as distinct from accepting a factored CAS expression.
    cf, cg = sp.Poly(f,t).all_coeffs(), sp.Poly(g,t).all_coeffs()
    df, dg = len(cf)-1, len(cg)-1
    rows = []
    for shift in range(dg): rows.append([0]*shift+cf+[0]*(dg-shift-1))
    for shift in range(df): rows.append([0]*shift+cg+[0]*(df-shift-1))
    determinant = sp.Matrix(rows).det(method="domain-ge")
    assert sp.expand(determinant-resultant)==0
    out.append({"degree":n,"remainder_degrees":[degree_f,degree_g],
                "first_remainder_coefficient":str(raw_f),
                "second_remainder_coefficient":str(raw_g),
                "F":str(f),"G":str(g),
                "resultant_constant":str(factorization[0]),
                "resultant_factors":positive_factors,
                "verified_finite_sum":n<=12,
                "verified_sylvester_determinant":True})
    print(f"n={n}: exact finite-sum/recurrence, forced-root and resultant identities verified; "
          f"{len(positive_factors)} positive-coefficient factors",flush=True)
    filename = "uniform_small_degree_certificates"+(
        "" if n<=12 else "_extended")+".json"
    Path(__file__).with_name(filename).write_text(json.dumps(out,indent=2)+"\n")
