#!/usr/bin/env python3
"""Exact diagnostics for cubic Al-Salam--Carlitz coordinate-power theorems.

The proof is in cubic_carlitz_coordinate_powers.tex.  No floating-point
root calculation is used here, and finite checks are not substitutes for
the unbounded valuation and field-intersection arguments.
"""
import itertools
import json
import math
from pathlib import Path

import sympy as sp

Y, a, q, r, x, A = sp.symbols('Y a q r x A')
S = q*q + q + 1
U1 = Y-a-1
U2 = Y**2-(q+1)*(a+1)*Y+q*a*a+(q+1)*a+q
U3 = (Y**3-S*(a+1)*Y**2+S*(q*a*a+(q+1)*a+q)*Y
      -q*(a+1)*(q*q*a*a+(q+1)*a+q*q))
checks = []

def check(name, expression):
    assert sp.cancel(expression) == 0, name
    checks.append(name)

check('standard recurrence', U3-((Y-(a+1)*q*q)*U2+a*q*(1-q*q)*U1))
check('Newton expansion', U3-(-q**3*a**3+q*S*(Y-1)*a*a
      -S*(Y-1)*(Y-q)*a+(Y-1)*(Y-q)*(Y-q*q)))
Delta = sp.discriminant(U3, Y)
L6 = q*q*(q-1)**6*(q+1)**2
L5 = 2*q*(q-1)**5*(q+1)*(2*q+1)*S
L4 = (q-1)**4*(2*q+1)*S*(4*q**3+3*q*q+q+1)
L3 = 2*(q-1)**3*(q+1)*(5*q**6+4*q**5+9*q**4+6*q**3+2*q*q+1)
check('discriminant expansion', Delta-(L6*(a**6+1)+L5*(a**5+a)
                                     +L4*(a**4+a*a)+L3*a**3))
b = L5/(2*L6)
c = (L4/L6-b*b)/2
e = (L3/L6-2*b*c)/2
defect = -4*(2*q+1)*S**4/(q**3*(q-1)**4*(q+1)**3)
check('nonsquare discriminant obstruction', L4/L6-c*c-2*b*e-defect)
exceptional = sp.Rational(-1, 2)
check('exceptional discriminant', Delta.subs(q, exceptional)
      -sp.Rational(729, 1024)*(a**6-6*a**3+1))
assert sp.gcd(a**6-6*a**3+1, sp.diff(a**6-6*a**3+1, a)) == 1
checks.append('six simple exceptional discriminant zeros')
norm = q*(a+1)*(q*q*a*a+(q+1)*a+q*q)
check('root norm', norm+U3.subs(Y, 0))
check('exceptional norm cube', norm.subs(q, exceptional)/A**3
      -(-(a+1)/(2*A))**3)
check('private simple zero seed', U3.subs(a, -1)-Y*(Y*Y-(1-q**3)))
check('private point discriminant', Delta.subs(a, -1)-4*(1-q**3)**3)
check('seed specialization at zero', U3.subs(a, 0)-(Y-1)*(Y-q)*(Y-q*q))
check('q=-1 factorization', U3.subs(q, -1)-(Y*Y-a*a-1)*(Y-a-1))
check('q=1 factorization', U3.subs(q, 1)-(Y-a-1)**3)
assert sp.rem(sp.Poly(U3-(Y**3-a**3-1), q), sp.Poly(S, q)) == 0
checks.append('primitive cube-root factorization')
check('displayed exceptional nonic', 8*U3.subs({q:exceptional,Y:x**3})
      -(8*x**9-6*(a+1)*x**6-3*(a*a-a+1)*x**3+(a+1)**3))

# Explicit private branch points for the residual quadratic block.
norm2 = q*a*a+(q+1)*a+q
disc2 = sp.discriminant(U2, Y)
check('quadratic odd-order private norm', norm2.subs(a,-1)-(q-1))
check('quadratic odd-order private discriminant',disc2.subs(a,-1)-4*(1-q))
check('quadratic even-order private norm',norm2.subs({q:r*r,a:r})
      -(r*r+1)*r*(r+1))
check('quadratic even-order private discriminant',disc2.subs({q:r*r,a:r})
      -(r**4-1)*(r*r-1+2*r))

# Exact reciprocal-polynomial certificates for residual cubic blocks.
R = x**7-7*x**6+15*x**5-5*x**4-20*x**3+8*x*x-4
P = (x**12+6*x**11+15*x**10+22*x**9+20*x**8+8*x**7
     -7*x**6-8*x**5-7*x**4+3*x*x+2*x-1)
check('cubic odd-order private norm',norm.subs(a,-q)-q*q*(1-q)*(q**3-1))
check('cubic odd-order discriminant factor',Delta.subs(a,-q)
      -q*q*(q-1)**3*S*S*R.subs(x,q))
check('cubic even-order private norm',norm.subs({q:r*r,a:r})
      -r**3*(r+1)**2*(r*r+1)*(r*r-r+1))
check('cubic even-order discriminant factor',Delta.subs({q:r*r,a:r})
      -r*r*(r-1)**3*(r+1)**3*(r*r+1)*(r*r-r+1)**2*P.subs(x,r))
uR = -x**5-2*x**4+x**3+2*x*x-x+2
vR = x**5+2*x**3-x-1
uP = 2*x**11+x**10-x**9+2*x**8-x**6-2*x**4+2*x**3-x*x+2*x+2
vP = 2*x**11+2*x**10+x**8+2*x**7-2*x**5-2*x**4-2*x**3-x*x-2
for name, F, u, v in [('R',R,uR,vR), ('P',P,uP,vP)]:
    reciprocal = sp.expand(x**sp.degree(F,x)*F.subs(x,1/x))
    assert sp.Poly(sp.expand(u*F+v*reciprocal-1),x,modulus=5).is_zero
    assert sp.gcd(F,reciprocal) == 1
    checks.append(name+' reciprocal Bezout certificate mod 5')

# The finite example is exactly augmentation(F_3^3) semidirect S_3.
perms = list(itertools.permutations(range(3)))
vectors = [v for v in itertools.product(range(3), repeat=3) if sum(v)%3==0]
group = [(v,p) for v in vectors for p in perms]
ident = ((0,0,0),(0,1,2))

def mult(g,h):
    # (v,p) maps (i,j) to (p(i),j+v_i), and g*h means g after h.
    v,p=g; w,z=h
    return (tuple((w[i]+v[z[i]])%3 for i in range(3)),
            tuple(p[z[i]] for i in range(3)))

Gset=set(group)
assert len(Gset)==54
assert all(mult(g,h) in Gset for g in group for h in group)
central_kernel=[((j,j,j),(0,1,2)) for j in range(3)]
assert all(mult(z,g)==mult(g,z) for z in central_kernel for g in group)
lines=set()
for v in vectors:
    if any(v):
        lines.add(frozenset(tuple(k*w%3 for w in v) for k in range(3)))
stable_lines=[]
for line in lines:
    if all(tuple(v[p[i]] for i in range(3)) in line for v in line for p in perms):
        stable_lines.append(line)
assert len(stable_lines)==1
assert stable_lines[0]==frozenset([(0,0,0),(1,1,1),(2,2,2)])

kernel_counts=[]
for d in range(1,25):
    h=math.gcd(d,3)
    count=sum(sum(v)%h==0 for v in itertools.product(range(d), repeat=3))
    assert count == d**3//h
    kernel_counts.append({'d':d,'h':h,'kernel_order':count,'group_order':6*count})

result={'status':'PASS','sympy_version':sp.__version__,
        'symbolic_identity_checks':checks,
        'exceptional_nonics':{'geometric_order':54,'arithmetic_order':108,
                              'stable_augmentation_lines':len(stable_lines)},
        'kernel_count_checks':kernel_counts,
        'proof_note':'Infinite conclusions are proved in the companion TeX/PDF article.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','identity_checks':len(checks),
                  'kernel_count_cases':len(kernel_counts),
                  'geometric_nonic_group_order':len(Gset)},indent=2))
