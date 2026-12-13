#!/usr/bin/env python3
"""Exact certificates for the completed zero-shape manuscript."""
import json, math
from pathlib import Path
import sympy as S
Y,a,q,Z,t,X=S.symbols('Y a q Z t X')
checks=[]
def ck(name,ok,**meta):
    assert bool(ok),(name,meta)
    checks.append({'name':name,'passed':True,**meta})
def poch(b,qq,n):return S.sympify(S.prod(1-b*qq**j for j in range(n)))
for qq in [S.Rational(1,2),S.Rational(2,3),S.Integer(2),S.Rational(3,2),S.Integer(-2)]:
    for n in range(1,9):
        canceled=sum(poch(qq**(-n),qq,j)*poch(Y,qq,j)/poch(qq,qq,j)
                     *qq**j*poch(a*qq**(j+1),qq,n-j)
                     for j in range(n+1))
        target=S.prod(Y-a*qq**j for j in range(1,n+1))
        ck('terminating_big_q_laguerre_product',S.cancel(canceled-target)==0,q=str(qq),n=n)
for ell in range(1,31):
    for n in range(1,61):
        r=min(n,ell)
        multiplicities=[1+(n-j)//ell for j in range(1,r+1)]
        brute=[sum(1 for i in range(1,n+1) if (i-j)%ell==0) for j in range(1,r+1)]
        ck('root_of_unity_multiplicities',multiplicities==brute and sum(multiplicities)==n,n=n,order=ell)
for d in range(1,61):
    for power in range(1,61):
        g=math.gcd(d,power);e=d//g;s0=power//g
        ck('geometric_binomial_coprimality',math.gcd(e,s0)==1,d=d,s=power)
        for character in range(g):
            count=sum(1 for v in range(d) if v%g==character)
            ck('arithmetic_lift_count',count==e,d=d,s=power,character=character)
for g in range(1,25):
    # Exact rational form of the product over the constant gth roots.
    ck('geometric_factor_product',S.expand(S.prod(S.cyclotomic_poly(r,Z) for r in S.divisors(g)))==Z**g-1,g=g)
report={'status':'PASS','checks':checks,'total_checks':len(checks),
        'scope':'Finite exact certificates only; the manuscript proves all degrees, bases, shifts and powers.'}
output=Path(__file__).with_suffix('.json')
output.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'PASS','total_checks':len(checks),'output':str(output)}))
