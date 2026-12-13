#!/usr/bin/env python3
"""Exact identity diagnostics for the all-base quadratic ASC proof."""
import json
import math
from pathlib import Path
import sympy as s

Y,a,q,B,z,A=s.symbols('Y a q B z A')
f=Y**2-(q+1)*(a+1)*Y+q*a*a+(q+1)*a+q
rec=(Y-(a+1)*q)*(Y-a-1)+a*(1-q)
assert s.expand(f-rec)==0
Delta=(q-1)**2*a*a+2*(q*q-1)*a+(q-1)**2
assert s.expand(s.discriminant(f,Y)-Delta)==0
assert s.factor(s.discriminant(Delta,a))==16*q*(q-1)**2
Bstar=-(3*q+1)/(q-1)
astar=-2*(q+1)/(q-1)
norm=q*a*a+(q+1)*(1-B)*a+(B-1)*(B-q)
assert s.expand(f.subs(Y,B)-norm)==0
assert s.cancel(s.discriminant(norm,a)-(q-1)**2*(B-1)*(B-Bstar))==0
assert s.cancel(norm.subs(B,1)-q*a*a)==0
assert s.cancel(norm.subs(B,Bstar)-q*(a-astar)**2)==0
assert s.cancel(Delta.subs(a,astar)-(q-1)**2)==0
az=(q-1)*z/((z-1)*(z-q))
Y1=1+az*z
Y2=1+az*q/z
assert s.cancel(f.subs({Y:Y1,a:az}))==0
assert s.cancel(f.subs({Y:Y2,a:az}))==0
assert s.cancel(az.subs(z,q/z)-az)==0
alpha1=az*z/A
alpha2=az*q/(A*z)
assert s.cancel(alpha1*alpha2-q*az*az/A**2)==0
zstar=2*q/(q+1)
assert s.cancel(az.subs(z,zstar)-astar)==0
assert s.cancel(Y1.subs(z,zstar)-Bstar)==0
a1=q-1/q
assert s.cancel(norm.subs(B,q)-q*a*(a-a1))==0
assert s.cancel(s.diff(f,Y).subs({Y:q,a:a1})-(1-q**3)/q)==0
assert s.factor(s.cancel(Bstar-1))==-4*q/(q-1)
assert s.factor(s.cancel(Bstar-q))==-(q+1)**2/(q-1)

intersection_checks=[]
for d in range(1,33):
    g=math.gcd(d,2)
    r=d//g
    for power in range(1,33):
        e=math.gcd(power,r)
        h=g*e
        assert h==math.gcd(d,2*power)
        admissible=[j for j in range(1,power+1) if power%j==0 and r%j==0]
        assert max(admissible)==e
        intersection_checks.append({'d':d,'s':power,'intersection':e,'h':h})

result={'status':'PASS','sympy_version':s.__version__,
        'symbolic_identity_checks':18,
        'intersection_checks':intersection_checks,
        'proof_note':'These are diagnostics; full unbounded proofs are in quadratic_carlitz_all_bases.tex.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','symbolic_identity_checks':18,
                  'intersection_cases':len(intersection_checks)},indent=2))
