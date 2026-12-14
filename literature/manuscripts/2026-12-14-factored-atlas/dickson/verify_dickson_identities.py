#!/usr/bin/env python3
"""Exact supplementary checks; unbounded results use the written proof."""
import json, math
from pathlib import Path
import sympy as S
x,a,u,z,w=S.symbols('x a u z w')
D=[S.Integer(2),x]
for e in range(2,19): D.append(S.expand(x*D[-1]-a*D[-2]))
counts={}
for e in range(1,19):
    assert S.cancel(D[e].subs(x,u+a/u)-u**e-(a/u)**e)==0
counts['symbolic_Laurent_identities']=18
for n in range(1,25):
    product=S.Integer(1)
    for r in S.divisors(n):
        phi=S.Poly(S.cyclotomic_poly(r,z),z)
        product*=sum(co*z**i*w**(phi.degree()-i) for (i,),co in phi.terms())
    assert S.expand(product-z**n+w**n)==0
counts['homogeneous_cyclotomic_identities']=24
count=0
for e in range(3,49):
    for n in range(1,61):
        M=e if n%2 else 2*e
        L=math.lcm(n,M)
        fix=[b for b in range(L) if math.gcd(b,L)==1 and b%n==1%n
             and (b%M==1%M or b%M==(-1)%M)]
        expected=2 if math.gcd(n,M)<=2 else 1
        assert len(fix)==expected,(e,n,fix)
        assert int(S.totient(L))%expected==0
        count+=1
counts['cyclotomic_CRT_fixed_subgroups']=count
p,q,t=S.symbols('p q t')
expr=S.expand(D[4].subs(a,1).subs(x,(p+q)/S.sqrt(2))+t)
gb=S.groebner([p**2+q**2-4,p**2*q**2-(2-t)],p,q,t,domain=S.QQ)
assert gb.reduce(expr)[1]==0
counts['quartic_opposite_level_identity']=1
result={'status':'PASS','arithmetic':'exact integer/rational/symbolic','checks':counts,
 'scope':'Finite consistency checks; not an induction proof.',
 'independent_group_checks':'../graph/audit_dickson_permutations.json'}
Path(__file__).with_name('dickson_identity_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
