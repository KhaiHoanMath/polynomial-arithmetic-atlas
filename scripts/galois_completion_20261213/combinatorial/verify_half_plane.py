#!/usr/bin/env python3
"""Exact finite diagnostics for the independent all-degree written proof."""
import json
from pathlib import Path
import sympy as s
x,c,t=s.symbols('x c t')
p=[s.Integer(1),x]
for n in range(2,26):p.append(s.expand(x*p[-1]-p[-2]))
checked=[]
for n in range(2,26):
    A,Q=p[n]-c*p[n-2],p[n-1]
    rhs=2*n*c*x*x*Q*Q+((2*n+1)-(2*n-1)*c)*x*A*Q-2*n*A*A-2*(1+c)*((n+1)+(n-1)*c)*Q*Q
    lhs=(1+c)*(x*x-4)*(s.diff(A,x)*Q-A*s.diff(Q,x))
    assert s.expand(lhs-rhs)==0
    endpoint=s.Rational(2*n+1,2*n-1)
    H=s.Poly(A.subs(c,endpoint),x)
    assert H.gcd(H.diff()).degree()==0 and H.gcd(s.Poly(Q,x)).degree()==0
    checked.append(n)
f=x**3-t*x*x-9*x+t
assert s.expand(s.discriminant(f,x)-4*(t*t+27)**2)==0
general=x**3-t*x*x-(c+2)*x+t
delta=4*t**4+(c*c+22*c+13)*t*t+4*(c+2)**3
assert s.expand(s.discriminant(general,x)-delta)==0
assert s.expand((c*c+22*c+13)**2-64*(c+2)**3-(c-7)**3*(c+1))==0
assert s.expand(general.subs(c,-1)-(x*x-1)*(x-t))==0
assert s.expand(delta.subs(c,-2)-t*t*(4*t*t-27))==0
g=(x-3)/(x+1);r=x*(x*x-9)/(x*x-1)
assert s.cancel(r.subs(x,g)-r)==0
assert s.cancel(g.subs(x,g).subs(x,g)-x)==0
M=s.zeros(17);M[0,0]=t
for j in range(8):
    a=1+2*j;b=a+1
    M[0,a]=M[a,0]=M[a,b]=M[b,a]=1
assert s.expand(M.charpoly(x).as_expr()-(x*x-1)**7*f)==0
result=dict(scope='Finite diagnostics only; proof is in half_plane_criterion.md',
            symbolic_critical_identity_degrees=checked,endpoint_squarefree_coprime_degrees=checked,
            cyclic_cubic_discriminant=True,complete_cubic_discriminant_identity=True,
            cubic_parameter_exceptions=True,eight_arm_graph_characteristic_polynomial=True)
Path(__file__).with_name('half_plane_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(passed=True,symbolic_degrees=len(checked),endpoint_degrees=len(checked),
                     cyclic_cubic=True,eight_arm_graph=True)))
