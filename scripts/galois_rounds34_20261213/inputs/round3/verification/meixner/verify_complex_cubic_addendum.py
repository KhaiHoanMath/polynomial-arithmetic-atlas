#!/usr/bin/env python3
"""Exact normalization checks for the all-complex Meixner cubic addendum."""
from pathlib import Path
import json
import sympy as s

Y,p,a,u,c,x=s.symbols('Y p a u c x')
Q=s.expand(sum(s.binomial(3,j)*s.ff(Y,j)*s.rf(a+j,3-j)*p**(3-j)
               for j in range(4)))
Delta=s.discriminant(Q,Y)
D=108*(a+1)*(a+2)**2*u**3+81*(a+2)**2*u**2+36*(a+2)*u+4
assert s.expand(Delta-D.subs(u,p*(p-1)))==0
assert s.expand(Delta.subs(p,1-p)-Delta)==0
square=(4*u+1)*(c*u+2)**2
linear_defect=s.Poly(square-D,u).nth(1)
assert s.expand(linear_defect-4*(c-9*a-14))==0
quadratic_defect=s.expand(s.Poly(square-D,u).nth(2).subs(c,9*a+14))
assert quadratic_defect==72*a+96
assert s.Poly(D.subs(a,-s.Rational(4,3)),u).nth(3)==-16
assert s.Poly(square.subs(c,2),u).nth(3)==16
assert s.expand(Q.subs(Y,0)-s.rf(a,3)*p**3)==0
assert s.expand(Q.subs(p,0)-s.ff(Y,3))==0
assert s.expand(Q.subs(p,1)-s.rf(Y+a,3))==0
assert s.expand(Q+Q.subs({Y:-a-Y,p:1-p},simultaneous=True))==0
ode=p*(1-p)*s.diff(Q,p,2)+(1+Y-3+(a+4)*p)*s.diff(Q,p)-3*(a+2)*Q
assert s.expand(ode)==0
assert s.simplify((-1)**3/(-s.I)**3)==s.I
assert s.simplify(1/(-s.I)**3)==-s.I

laguerre=[]
for n in range(1,9):
    L=s.assoc_laguerre(n,a-1,x)
    assert s.expand(x*s.diff(L,x,2)+(a-x)*s.diff(L,x)+n*L)==0
    assert s.simplify(L.subs(x,0)-s.rf(a,n)/s.factorial(n))==0
    laguerre.append({'n':n,'ode':'passed','value_at_zero':'passed'})

result={'status':'PASS','exact_cubic_checks':13,
        'laguerre_identity_checks':16,
        'discriminant_in_u':str(D),
        'forced_c':'9*a+14','forced_a':'-4/3',
        'incompatible_cubic_coefficients':[-16,16],
        'laguerre_checks':laguerre,
        'scope':'Exact identities supporting the written uniform proofs; not a numerical group extrapolation.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
