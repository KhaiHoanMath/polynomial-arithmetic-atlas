#!/usr/bin/env python3
"""Exact certificates for the all-shift alternative q-Charlier residual two."""
from pathlib import Path
from math import gcd,lcm
from itertools import product
from functools import lru_cache
import hashlib,json
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
HERE=Path(__file__).resolve().parent
q,u,Y,B,a,Z=S.symbols('q u Y B a Z');checks={};results=[];groups=[]
def check(label,test):
    assert test,label
    checks[label]=checks.get(label,0)+1
def zero(expr):return S.cancel(expr)==0
R=q-(q+1)*(1-u)*Y+(1-u)*(1-q*u)*Y*Y
recip=q*Z*Z-(q+1)*(1-u)*Z+(1-u)*(1-q*u)
D=(q-1)*(1-u)*((q-1)+(3*q+1)*u)
N=R.subs(Y,B);Bc=q*q/(q*q-1);beta=(-q*q+q+1)/q**3;delta=-(q-1)/(3*q+1)
for expr in [S.discriminant(recip,Z)-D,
 N.subs(B,Bc)/((1-u)*(1-q*u))-q*(q**3*u+q*q-q-1)/((q-1)**2*(q+1)**2*(u-1)),
 beta-1/q+(q-1)*(2*q+1)/q**3,beta-delta-(q*q-2*q-1)**2/(q**3*(3*q+1)),
 beta-1+(q-1)*(q+1)**2/q**3,
 S.discriminant(N,u)-B*B*(q-1)**2*(B-1)*(B+(3*q+1)/(q-1))]:
    check('symbolic_norm_and_discriminant',zero(expr))
expected={(4,1):16*q-47,(4,2):-48*q-63,
 (5,1):-70*q**3-60*q*q-30*q-39,(5,2):-215*q**3-170*q*q+65*q+171,
 (6,1):15*q-47,(6,2):96*q-1532,
 (7,1):497*q**5-448*q**4-504*q**3+462*q*q+77*q-671,
 (7,2):-427*q**5-1043*q**4-1204*q**3-644*q*q-42*q+127,
 (8,1):-928*q**3+176*q*q+672*q-1135,
 (8,2):928*q**3+112*q*q-736*q-1215}
for ell,j in expected:
    phi=S.cyclotomic_poly(ell,q)
    coeff=[S.rem(c,phi,q) for c in S.Poly(N.subs(u,q**j),B).all_coeffs()]
    rr=S.rem(S.resultant(B**ell-1,S.Poly.from_list(coeff,B).as_expr(),B),phi,q)
    check('small_order_resultants',S.expand(rr-expected[(ell,j)])==0)
    check('small_order_nonvanishing',rr!=0 and S.degree(rr,q)<S.degree(phi,q))
    results.append(dict(ell=ell,j=j,remainder=str(rr)))
for b,ans in [(1,1),(q,-3*q-2),(q*q,6*q+1)]:
    check('cubic_boundary_values',S.rem(S.expand(N.subs({B:b,u:q})-ans),q*q+q+1,q)==0)
check('cubic_boundary_values',S.rem(S.expand(N.subs({B:S.Rational(1,3),u:q})-(2*q-1)/3),q*q+q+1,q)==0)
def red(expr,ell):
    ring=S.QQ.poly_ring(a,Y)
    return S.Poly(expr,q,domain=ring).rem(S.Poly(S.cyclotomic_poly(ell,q),q,domain=ring)).as_expr()
@lru_cache(None)
def gauss(n,j,ell):
    if j<0 or j>n:return S.Integer(0)
    if j==0 or j==n:return S.Integer(1)
    return red(gauss(n-1,j-1,ell)+q**j*gauss(n-1,j,ell),ell)
def finite_K(n,ell):
    poch=S.Integer(1);out=S.Integer(0)
    for j in range(n+1):
        if j:poch=red(poch*(1+a*q**((n+j-1)%ell)),ell)
        coeff=(-1)**j*q**((j*(j-1)//2-(n-1)*j)%ell)*gauss(n,j,ell)*poch
        out+=red(coeff,ell)*Y**j
    return red(out,ell)
for ell,m in [(ell,1) for ell in range(3,11)]+[(3,2),(4,2),(5,2)]:
    check('root_of_unity_factorization',zero(red(finite_K(m*ell+2,ell)-(1-(1-(-a)**ell)*Y**ell)**m*finite_K(2,ell),ell)))
def pfull(ell,d,v=None,b=0,z=1):
    v=[0]*ell if v is None else v
    return Permutation([((j+b)%ell)*d+(z*k+v[j])%d for j,k in product(range(ell),range(d))])
def jgens(ell,d):
    v=[0]*ell;v[0]=1;out=[pfull(ell,d,v,b=1)]
    for j in range(1,ell):
        v=[0]*ell;v[j]=1;v[0]=-1;out.append(pfull(ell,d,v))
    return out
for ell,d in product(range(3,10),range(1,7)):
    J=PermutationGroup(jgens(ell,d));order=ell*d**ell//gcd(ell,d)
    check('actual_J_orders',J.order()==order)
    v=[0]*ell;v[0]=1;aa=pfull(ell,d,v);tt=pfull(ell,d,v,b=1)
    for c in range(1,ell):
        if gcd(c,ell)!=1:continue
        check('primitive_step_normal_closures',J.normal_closure([tt,aa**c*tt*aa**(-c)]).order()==order)
    groups.append(dict(ell=ell,d=d,order=order))
for d in range(1,25):
    J=PermutationGroup(jgens(3,d));aa=pfull(3,d,[1,0,0]);tt=pfull(3,d,[1,0,0],b=1)
    for k in range(3):
        nc=J.normal_closure([aa**k*tt*aa**(-k)])
        check('single_cubic_inertia_quotients',J.order()//nc.order()==gcd(d,3))
        for j in range(3):
            w=[0]*3;w[j]=3;check('zero_inertia_killed',nc.contains(pfull(3,d,w)))
def joint_perm(ell,d,v=None,w=None,b=0,swap=False,z=1):
    v=[0]*ell if v is None else v;w=[0,0] if w is None else w
    arr=[((j+b)%ell)*d+(z*k+v[j])%d for j,k in product(range(ell),range(d))]
    arr += [(ell+(1-i if swap else i))*d+(z*k+w[i])%d for i,k in product(range(2),range(d))]
    return Permutation(arr)
ar=[]
for ell,d in [(3,3),(3,4),(3,6),(4,2),(4,4),(4,6),(5,5),(6,4),(6,6),(8,4)]:
    h=gcd(ell,d);v=[0]*ell;v[0]=1
    gen=[joint_perm(ell,d,v=v,b=1),joint_perm(ell,d,swap=True),joint_perm(ell,d,w=[1,0]),joint_perm(ell,d,w=[0,1])]
    for j in range(1,ell):
        v=[0]*ell;v[j]=1;v[0]=-1;gen.append(joint_perm(ell,d,v=v))
    conductor=lcm(ell,d,2*h if ell%2==0 else 1)
    units=[z for z in range(conductor) if gcd(z,conductor)==1 and (z-1)%ell==0]
    for z in units:
        chi=(z-1)//2 if ell%2==0 else 0;v=[0]*ell;v[0]=chi;gen.append(joint_perm(ell,d,v=v,z=z))
    order=2*ell*d**(ell+2)//h*len(units);G=PermutationGroup(gen)
    check('actual_joint_arithmetic_groups',G.order()==order)
    check('actual_joint_factor_orbits',sorted(map(len,G.orbits()))==sorted([ell*d,2*d]))
    ar.append(dict(ell=ell,d=d,conductor=conductor,constant_degree=len(units),order=order))
report=dict(status='passed',checks=checks,total_checks=sum(checks.values()),resultants=results,geometric_groups=groups,arithmetic_groups=ar,source_sha256=hashlib.sha256((HERE/'alternative_q_charlier_quadratic_residual.tex').read_bytes()).hexdigest())
(HERE/'alternative_q_charlier_quadratic_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(status='passed',checks=checks,total_checks=sum(checks.values())),indent=2))
