#!/usr/bin/env python3
"""Exact corroboration of the all-degree coprime-shape Jack proof.

Checks the three possible symmetric factors and an independent Newton-sum
calculation of the nondivisibility witness. Requires SymPy; no network or floats.
"""
import math
import sympy as S

X,q,A,B,C=S.symbols('X q A B C')
Phi=X**2+X+1
# Symmetric polynomials of coordinate degree at most two and total degree 2,4.
for H in [A*(X**2+2)+B*(2*X+1),A*(2*X**2+1)+B*(X**2+2*X)]:
    equations=S.Poly(H-C*Phi,X).all_coeffs()
    assert S.solve(equations,[A,B,C])=={A:0,B:0,C:0}
assert S.solve(S.Poly(2*A*Phi+B*X-C*Phi,X).all_coeffs(),[B,C])=={B:0,C:2*A}
print('Unique candidate symmetric quadratic-coordinate factor is m_(2,1), PASS',flush=True)

# On e1=3,e2=e3=q, independent Newton sums p_j=sum roots^j.
p=[S.Integer(3),S.Integer(3),9-2*q]
for j in range(3,61):
    p.append(S.expand(3*p[-1]-q*p[-2]+q*p[-3]))
for a in range(4,31,2):
    for b in range(1,a//2,2):
        m=S.Poly(S.expand(p[a]*p[b]-p[a+b]),q)
        order=min(monomial[0] for monomial,_ in m.terms())
        j=(b-1)//2
        assert order==j+1,(a,b,order)
        assert m.nth(j+1)==2*(-1)**j*b*3**(a-j-2),(a,b,'leading coefficient')
print('m_(2,1) nondivisibility witness and exact leading coefficient through a=30, PASS',flush=True)

# Independent finite check of the precise Ljunggren specialization used.
for a in range(4,23,2):
    for b in range(1,a//2,2):
        if math.gcd(a,b)>1:
            continue
        factors=S.factor_list(X**a+X**b+1)[1]
        degrees=sorted(S.degree(f,X) for f,e in factors for _ in range(e))
        assert degrees==([2,a-2] if (a+b)%3==0 else [a]),(a,b,degrees)
        if (a+b)%3==0:
            assert any(S.expand(f-Phi)==0 for f,e in factors)
print('Ljunggren factor pattern for coprime even-first-part shapes through a=22, PASS',flush=True)
