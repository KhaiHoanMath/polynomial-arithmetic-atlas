#!/usr/bin/env python3
"""Integer unit certificate and exact identities for cyclic_cubic_all_powers.tex."""
import json,math,itertools
from pathlib import Path
import sympy as s
x=s.symbols('x');g=x**3-3*x+1
red=lambda h:s.rem(h,g,x)
u=x;v=x*x-2;w=2-x-x*x;alpha=1+x
assert s.discriminant(g,x)==81
assert red(u*v-(u-1))==0 and red(u*v*w+1)==0
assert red(1+v-alpha*u*v)==0 and red(1+w+alpha*v)==0
assert red(alpha*(1+v)*(1+w)+3)==0
expected={(1,0,0),(0,1,0),(-2,0,1),(2,-1,-1),(3,0,-1),(-1,1,1),(1,-1,0)}
expected|={tuple(-a for a in t) for t in list(expected)}
found=set();rows=[]
for T,B,C in itertools.product(range(-2,3),range(-2,3),range(-1,2)):
 A=T-2*C;trace2=3*T*T+6*B*B-6*B*C+6*C*C
 norm=A**3+6*A*A*C-3*A*B*B+3*A*B*C+9*A*C*C-B**3+3*B*C*C+C**3
 assert norm==s.resultant(g,A+B*x+C*x*x,x)
 if trace2<18 and abs(norm)==1:
  found.add((A,B,C));rows.append({'A':A,'B':B,'C':C,'norm':norm,'trace_square':trace2})
assert found==expected
# Rational endpoints prove the three root and sign intervals exactly.
intervals=[(s.Rational(3,2),s.Rational(8,5)),(s.Rational(1,3),s.Rational(2,5)),(-2,s.Rational(-9,5))]
for a,b in intervals:assert g.subs(x,a)*g.subs(x,b)<0
f=x**3-3*x*x+3
irred=[];groups=[]
for eps in (1,-1):
 for m in range(1,25):
  fm=s.expand(eps**3*f.subs(x,eps*x**m))
  assert s.Poly(fm,x).is_irreducible
  irred.append([eps,m])
  if m<=2:
   G,_=s.polys.numberfields.galois_group(fm,x)
   kap=2 if (eps==1 and m%6==0) or(eps==-1 and m%12==0) else 1
   pred=3*m**3*int(s.totient(m))//((3 if m%9==0 else 1)*kap)
   assert G.order()==pred
   groups.append({'epsilon':eps,'m':m,'order':int(G.order())})
out={'status':'PASS','enumerated_integer_triples':75,'unit_certificate':rows,'power_irreducibility_checks':irred,'small_group_checks':groups}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('unit_certificate','power_irreducibility_checks')},indent=2))
