#!/usr/bin/env python3
"""Exact identity and permutation checks; infinite claims are proved in TeX."""
from pathlib import Path
from math import gcd,lcm
from itertools import product
import hashlib,json
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
HERE=Path(__file__).resolve().parent
q,a,y,B,z=S.symbols('q a y B z')
checks={};records=[];arithmetic=[]
def check(name,assertion):
    assert assertion,name
    checks[name]=checks.get(name,0)+1
def zero(expr):return S.cancel(expr)==0
U=y*y-(q+1)*(a+1)*y+q*a*a+(q+1)*a+q
Delta=(q-1)**2*a*a+2*(q*q-1)*a+(q-1)**2
N=q*a*a+(q+1)*(1-B)*a+(B-1)*(B-q)
Bs=-(3*q+1)/(q-1);ast=-2*(q+1)/(q-1)
for expr in [S.discriminant(U,y)-Delta,S.discriminant(Delta,a)-16*q*(q-1)**2,
             U.subs(y,B)-N,S.discriminant(N,a)-(q-1)**2*(B-1)*(B-Bs),
             N.subs(B,1)-q*a*a,N.subs(B,Bs)-q*(a-ast)**2,
             Delta.subs(a,ast)-(q-1)**2]:check('symbolic_identities',zero(expr))
az=(q-1)*z/((z-1)*(z-q))
for expr in [U.subs({a:az,y:1+az*z}),U.subs({a:az,y:1+az*q/z}),az.subs(z,q/z)-az]:
    check('symbolic_identities',zero(expr))
sr=-(q+1)*(1-B)/q
check('unit_circle_algebra',zero(sr/sr.subs({q:1/q,B:1/B},simultaneous=True)+B/q))
check('unit_circle_algebra',zero((B-1)*(B-q)+B-(B*B-q*B+q)))
def red(expr,ell):
    ring=S.ZZ.poly_ring(y,a)
    return S.Poly(expr,q,domain=ring).rem(S.Poly(S.cyclotomic_poly(ell,q),q,domain=ring)).as_expr()
for ell in range(3,13):
    seq=[S.Integer(1),y-a-1]
    for j in range(1,ell+2):
        seq.append(red((y-(a+1)*q**j)*seq[-1]+a*q**(j-1)*(1-q**j)*seq[-2],ell))
    full=y**ell-a**ell-1
    check('cyclotomic_factor_identities',zero(seq[ell]-full))
    check('cyclotomic_factor_identities',zero(red(seq[ell+2]-full*U,ell)))
    e=gcd(ell,2);uu,vv=(1,(1-ell)//2) if e==1 else (0,1)
    check('bezout_norm_identities',ell*uu+2*vv==e)
    check('bezout_norm_identities',gcd(2//e,ell//e)==1)
    check('bezout_norm_identities',red((-1)**((ell-1)*(2//e))-q**(ell//e),ell)==0)
for d,ell,s in product(range(1,65),range(3,33),range(1,17)):
    hf,hr=gcd(d,s*ell),gcd(d,2*s);g=gcd(d,s*gcd(ell,2))
    check('intersection_integer_identities',gcd(hf,hr)==g)
    check('intersection_integer_identities',gcd(d//hf,d//hr)==d//lcm(hf,hr))
    check('intersection_integer_identities',(d//hf)*(d//hr)//(d//lcm(hf,hr))==d//g)
def perm(ell,d,v=None,w=None,b=0,swap=False,u=1):
    v=[0]*ell if v is None else v;w=[0,0] if w is None else w
    p=list(range((ell+2)*d))
    for j,k in product(range(ell),range(d)):p[j*d+k]=((j+b)%ell)*d+(u*k+v[j])%d
    for i,k in product(range(2),range(d)):p[(ell+i)*d+k]=(ell+(1-i if swap else i))*d+(u*k+w[i])%d
    return Permutation(p)
def geogens(ell,d,s):
    e=gcd(ell,2);g=gcd(d,e*s);out=[perm(ell,d,b=1),perm(ell,d,swap=True)]
    for j in range(ell-1):
        v=[0]*ell;v[j]=1;v[-1]=-1;out.append(perm(ell,d,v=v))
    out.append(perm(ell,d,w=[1,-1]))
    v=[0]*ell;v[-1]=(ell//e)*g
    out.append(perm(ell,d,v=v,w=[0,(2//e)*g]))
    return out
for ell,d,s in product(range(3,9),range(1,7),[1,2,3]):
    expected=2*ell*d**(ell+1)//gcd(d,s*gcd(ell,2))
    G=PermutationGroup(geogens(ell,d,s))
    check('actual_geometric_permutation_groups',G.order()==expected)
    check('actual_factor_orbits',sorted(map(len,G.orbits()))==sorted([ell*d,2*d]))
    records.append(dict(ell=ell,d=d,s=s,geometric_order=expected))
for ell,d,s in [(3,4,1),(3,4,2),(3,5,1),(3,6,3),(4,3,1),(4,4,1),
                (4,6,1),(4,8,2),(5,4,2),(5,6,3),(6,4,2),(6,6,3)]:
    e=gcd(ell,2);g=gcd(d,e*s);vv=(1-ell)//2 if e==1 else 1
    conductor=lcm(ell,d,ell*g//gcd(abs(vv),ell*g))
    units=[u for u in range(conductor) if gcd(u,conductor)==1 and (u-1)%ell==0]
    gens=geogens(ell,d,s)
    for u in units:
        chi=(vv*((u-1)//ell))%g;v=[0]*ell;v[-1]=(ell//e)*chi
        gens.append(perm(ell,d,v=v,w=[0,(2//e)*chi],u=u))
    expected=2*ell*d**(ell+1)//g*len(units)
    check('actual_arithmetic_permutation_groups',PermutationGroup(gens).order()==expected)
    check('cyclotomic_constant_degree',len(units)==S.totient(conductor)//S.totient(ell))
    arithmetic.append(dict(ell=ell,d=d,s=s,A=1,D=1,conductor=conductor,
                           constant_degree=len(units),arithmetic_order=expected))
report=dict(status='passed',checks=checks,total_checks=sum(checks.values()),geometric_groups=records,
            arithmetic_groups=arithmetic,source_sha256=hashlib.sha256((HERE/'carlitz_quadratic_residual_all_shifts.tex').read_bytes()).hexdigest())
(HERE/'carlitz_quadratic_residual_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(status='passed',checks=checks,total_checks=sum(checks.values())),indent=2))
