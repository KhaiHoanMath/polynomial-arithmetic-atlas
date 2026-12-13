#!/usr/bin/env python3
"""Exact low-rank checks; the unbounded assertions are proved in folding_proofs.md."""
from __future__ import annotations

import itertools
import json
from math import gcd
from pathlib import Path
import sympy as sp

X, Y, c1, c2 = sp.symbols('X Y c1 c2')
out = {'purpose': 'Exact examples and low-modulus action kernels, not an all-rank proof',
       'polynomials': {}, 'action_checks': []}

def checked_resultant(name, d1, d2, expected):
    result = sp.resultant(d1-c1, d2-c2, Y)
    result = sp.Poly(result, X).monic().as_expr()
    assert sp.expand(result-expected) == 0, name
    out['polynomials'][name] = str(sp.expand(expected))
    return sp.Poly(result, X, c1, c2)

a2 = checked_resultant('A2_m2', X**2-2*Y, Y**2-2*X,
                       (X**2-c1)**2-8*X-4*c2)
N = X**3+3-c1
a3 = checked_resultant('A2_m3', X**3-3*X*Y+3, Y**3-3*X*Y+3,
                       N**3-27*X**3*N+27*X**3*(3-c2))
d4x = (X**2-2*Y)**2-2*(Y**2-2*X)
d4y = (Y**2-2*X)**2-2*(X**2-2*Y)
a4raw = sp.resultant(d4x-c1, d4y-c2, Y)
a4 = sp.Poly(sp.Poly(a4raw,X).monic().as_expr(),X,c1,c2)
assert a4.degree(X)==16
assert sp.Poly(a2.as_expr()-(X**2-c1)**2,X,c1,c2,modulus=2).is_zero
assert sp.Poly(a3.as_expr()-(X**3-c1)**3,X,c1,c2,modulus=3).is_zero
assert sp.Poly(a4.as_expr()-(X**4-c1)**4,X,c1,c2,modulus=2).is_zero
out['inseparable_reductions'] = {
    'A2_m2_mod2': '(X^2-c1)^2', 'A2_m3_mod3': '(X^3-c1)^3',
    'A2_m4_mod2': '(X^4-c1)^4'}

c2poly = checked_resultant('C2_m2', X**2-2*Y-4, Y**2-2*X**2+4*Y+4,
                          X**4-2*(c1+4)*X**2+c1**2-4*c2)
N = X**3-3*X-c1
c3poly = checked_resultant('C2_m3', X**3-3*X*Y-3*X,
                          Y**3+6*Y**2-3*X**2*Y+9*Y,
                          N**3+18*X*N**2+(81*X**2-27*X**4)*N-27*X**3*c2)
assert sp.Poly(c2poly.as_expr()-(X**2-c1)**2,X,c1,c2,modulus=2).is_zero
assert sp.Poly(c3poly.as_expr()-(X**3-c1)**3,X,c1,c2,modulus=3).is_zero
out['inseparable_reductions'].update({'C2_m2_mod2':'(X^2-c1)^2',
                                     'C2_m3_mod3':'(X^3-c1)^3'})

def units(m):
    return [a for a in range(m) if gcd(a,m)==1]

for d in range(3,6):
    for m in range(2,7):
        # The d-1 independent differences are a basis of the sum-zero module.
        basis = [tuple((1 if j==i else (-1 if j==d-1 else 0))%m
                       for j in range(d)) for i in range(d-1)]
        ker=[]
        for p in itertools.permutations(range(d)):
            for a in units(m):
                if all(tuple(a*v[p[j]]%m for j in range(d)) == v for v in basis):
                    ker.append((p,a))
        assert ker==[(tuple(range(d)),1)]
        out['action_checks'].append({'type':f'A{d-1}','m':m,
                                     'arithmetic_complement_kernel':len(ker)})

for r in range(2,5):
    for m in range(2,7):
        mats=set(); geom=set(); ker=[]
        for p in itertools.permutations(range(r)):
            for signs in itertools.product([-1,1],repeat=r):
                def matrix(a):
                    return tuple(tuple((a*signs[i] if j==p[i] else 0)%m
                                       for j in range(r)) for i in range(r))
                geom.add(matrix(1))
                for a in units(m):
                    M=matrix(a);mats.add(M)
                    if M==tuple(tuple(int(i==j) for j in range(r)) for i in range(r)):
                        ker.append((p,signs,a))
        expected_kernel=2**r if m==2 else 2
        assert len(ker)==expected_kernel
        expected_geom=sp.factorial(r) if m==2 else 2**r*sp.factorial(r)
        expected_arith=expected_geom if m==2 else expected_geom*sp.totient(m)//2
        assert len(geom)==expected_geom
        assert len(mats)==expected_arith
        out['action_checks'].append({'type':f'C{r}','m':m,
              'arithmetic_complement_kernel':len(ker),
              'geometric_group_order':int(m**r*len(geom)),
              'arithmetic_group_order_over_Q':int(m**r*len(mats))})

dest=Path(__file__).with_name('folding_certificates.json')
dest.write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: 5 exact eliminants, 5 inseparable reductions, {len(out["action_checks"])} action kernels')
print(dest)
