#!/usr/bin/env python3
"""Checks the essential auxiliary-coefficient Frobenius twist, not the all-rank proof."""
import json
from pathlib import Path
import sympy as s
X,b1,b2,c1,c2=s.symbols('X b1 b2 c1 c2')
M=s.Matrix([[0,b1*c1,b2*c2,2*b1*c2+2*b2*c1],
            [b1,0,2*b2,4*b1+b2*c2],
            [b2,2*b1,0,b1*c1+4*b2],
            [0,b2,b1,0]])
f=M.charpoly(X).as_expr()
e=(X**2-b1**2*c1-b2**2*c2)**2
assert s.Poly(f-e,X,b1,b2,c1,c2,modulus=2).is_zero
# The A2 m=3 coefficient map reduces to (s1^3,s2^3) in characteristic 3.
basis=[(i,j) for i in range(3) for j in range(3)]
N=s.zeros(9)
for col,(i,j) in enumerate(basis):
 for di,dj,b in [(1,0,b1),(0,1,b2)]:
  ii,jj=i+di,j+dj
  cf=b*(c1 if ii==3 else 1)*(c2 if jj==3 else 1)
  N[basis.index((ii%3,jj%3)),col]+=cf
f3=N.charpoly(X).as_expr()
e3=(X**3-b1**3*c1-b2**3*c2)**3
assert s.Poly(f3-e3,X,b1,b2,c1,c2,modulus=3).is_zero
out={'purpose':'Exact coefficient-twist certificates; the all-rank assertion is proved separately',
     'A2_m2_integral_generic_linear_form':str(s.expand(f)),
     'A2_m2_mod2':str(e),'A2_m3_mod3':str(e3),'checks_passed':2}
Path(__file__).with_name('general_folding_frobenius_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: 2 independent generic-linear-form Frobenius-twist norm certificates')
