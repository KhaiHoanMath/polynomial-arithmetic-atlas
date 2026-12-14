#!/usr/bin/env python3
"""Exact algebra and permutation certificates for the cubic continuation."""
from pathlib import Path
from itertools import product
from math import gcd,lcm
import json,hashlib
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
HERE=Path(__file__).resolve().parent
q,a,Y,B=S.symbols('q a Y B');ss=q*q+q+1;checks={};cert={}
def check(name,test):
    assert test,name
    checks[name]=checks.get(name,0)+1
def zero(expr):return S.cancel(expr)==0
f=Y**3-ss*(a+1)*Y**2+ss*(q*a*a+(q+1)*a+q)*Y-q*(a+1)*(q*q*a*a+(q+1)*a+q*q)
newton=-q**3*a**3+q*ss*(Y-1)*a*a-ss*(Y-1)*(Y-q)*a+(Y-1)*(Y-q)*(Y-q*q)
check('symbolic_identities',zero(f-newton))
Delta=S.discriminant(f,Y)
DD=4096*q**9*(q-1)**42*(q+1)**6*ss**9*(q**3+6*q*q+3*q-1)**6*(9*q**4+10*q**3+6*q*q+3*q-1)
check('symbolic_identities',zero(S.discriminant(Delta,a)-DD))
N=S.Poly(f.subs(Y,B),a);c3,c2,c1,c0=N.all_coeffs()
check('symbolic_identities',zero(c2*c2-3*c3*c1-q*q*(B-1)*(q-1)*ss*(B*(q-1)+2*q+1)))
BT=-(2*q+1)/(q-1)
check('symbolic_identities',zero((c2**3-27*c3*c3*c0).subs(B,BT)-27*q**6*(2*q+1)*ss))
check('symbolic_identities',zero(f.subs(Y,1)+q**3*a**3))
check('symbolic_identities',zero(f.subs(Y,q)-q*a*a*(-q*q*a+ss*(q-1))))
check('symbolic_identities',zero(S.discriminant(S.cancel(f.subs(Y,q*q)/a),a)-q*q*(q-1)**2*(q+1)*ss*(q**3-2*q*q+2*q+1)))
for poly,p in [(q**3+6*q*q+3*q-1,2),(9*q**4+10*q**3+6*q*q+3*q-1,2),(q**3-2*q*q+2*q+1,3)]:
    check('modular_irreducibility_certificates',S.Poly(poly,q,modulus=p).is_irreducible)
f4=S.expand(f.subs(q,S.I));D4=S.expand(Delta.subs(q,S.I)/16)
check('seed_branch_resultant',zero(S.resultant(a**4+1,D4,a)-(S.Rational(9129,64)+230*S.I)))
rem=S.Poly(S.rem(f4.subs(Y,B)*D4,a**4-B**4+1,a),a)
P=S.Poly(S.expand(4*rem.nth(2)),B);Q=S.Poly(S.expand(4*S.I*rem.nth(3)),B)
def mod5(poly):return S.Poly.from_list([int(S.re(c))+2*int(S.im(c)) for c in poly.all_coeffs()],B,modulus=5)
PP,QQ=mod5(P),mod5(Q)
UP=S.Poly(2*B**5-2*B**4-B**3-B*B-B-1,B,modulus=5)
VQ=S.Poly(-2*B**6-2*B**4+2*B**3+B*B+2*B,B,modulus=5)
check('private_radical_bezout',PP.degree()==7 and QQ.degree()==6)
check('private_radical_bezout',(UP*PP+VQ*QQ).as_expr()==1)
check('private_radical_bezout',int(S.resultant(PP,QQ))%5==2)
cert['private_branch']={'P_mod5':str(PP.as_expr()),'Q_mod5':str(QQ.as_expr()),'U':str(UP.as_expr()),'V':str(VQ.as_expr()),'identity':'U*P+V*Q=1 mod5'}
for b,power,poly,res,dis in [
 (S.I,2,a-1-S.I,-3,1),
 (-1,1,a*a-2*S.I*a-2-2*S.I,-79-16*S.I,4+8*S.I),
 (-S.I,0,a**3+(1-S.I)*a*a+(2-2*S.I)*a+4,477-80*S.I,-352-192*S.I)]:
    check('root_shift_identities',zero(f4.subs(Y,b)-S.I*a**power*poly))
    check('root_shift_resultants',zero(S.resultant(poly,a**4+1,a)-res))
    check('root_shift_discriminants',zero(S.discriminant(poly,a)-dis))
for qval in [S.I,-S.I]:
    seq=[S.Integer(1),Y-a-1]
    for j in range(1,11):seq.append(S.expand((Y-(a+1)*qval**j)*seq[-1]+a*qval**(j-1)*(1-qval**j)*seq[-2]))
    for m in [1,2]:check('full_factor_identities',zero(seq[4*m+3]-(Y**4-a**4-1)**m*seq[3]))
    check('joint_norm_identities',qval**4==1 and qval*qval==-1)
    check('joint_norm_identities',-1/qval**3==qval**3)
for d,s in product(range(1,97),range(1,33)):
    h4,h3,g=gcd(d,4*s),gcd(d,3*s),gcd(d,s)
    check('intersection_degree_identities',gcd(h4,h3)==g)
    check('intersection_degree_identities',(4*d**4//h4)*(6*d**3//h3)//(d//lcm(h4,h3))==24*d**6//g)

def joint_perm(d,v=(0,0,0,0),w=(0,0,0),rot=0,sigma=(0,1,2),unit=1):
    ans=[0]*(7*d)
    for j in range(4):
        for k in range(d):ans[j*d+k]=((j+rot)%4)*d+(unit*k+v[j])%d
    for j in range(3):
        for k in range(d):ans[(4+j)*d+k]=(4+sigma[j])*d+(unit*k+w[j])%d
    return Permutation(ans)

def geom_generators(d,s):
    g=gcd(d,s)
    gens=[joint_perm(d,rot=1),joint_perm(d,sigma=(1,0,2)),joint_perm(d,sigma=(0,2,1))]
    for j in range(3):
        v=[0]*4;v[j]=1;v[3]=-1;gens.append(joint_perm(d,v=v))
    for j in range(2):
        w=[0]*3;w[j]=1;w[2]=-1;gens.append(joint_perm(d,w=w))
    gens.append(joint_perm(d,v=(0,0,0,4*g),w=(0,0,3*g)))
    return gens

group_orders=[]
for d,s in product(range(1,11),range(1,7)):
    G=PermutationGroup(geom_generators(d,s));expected=24*d**6//gcd(d,s)
    check('actual_joint_geometric_orders',G.order()==expected)
    check('factor_orbits',sorted(map(len,G.orbits()))==[3*d,4*d])
    group_orders.append({'d':d,'s':s,'order':int(G.order())})
cert['actual_joint_geometric_groups']=group_orders

arithmetic=[]
for d,s in [(2,1),(3,1),(4,1),(4,2),(6,2),(8,1),(8,2),(9,3),(12,3),(12,4)]:
    g=gcd(d,s);L=lcm(4,2*d,4*g//gcd(3,4*g))
    units=[u for u in range(L) if gcd(u,L)==1 and u%4==1]
    gens=geom_generators(d,s)
    for u in units:
        ach=(u-1)//2 % d;bch=(3*(u-1)//4)%g
        V=(4*bch-ach)%d;W=(3*bch-ach)%d
        check('arithmetic_phase_conditions',(3*V-4*W-ach)%d==0 and (V-W-bch)%g==0)
        gens.append(joint_perm(d,v=(0,0,0,V),w=(0,0,W),unit=u))
    G=PermutationGroup(gens);expected=24*d**6//g*len(units)
    check('actual_joint_arithmetic_orders',G.order()==expected)
    check('arithmetic_factor_orbits',sorted(map(len,G.orbits()))==[3*d,4*d])
    arithmetic.append({'d':d,'s':s,'conductor':L,'constant_degree_over_Q_i':len(units),'order':int(G.order())})
cert['actual_joint_arithmetic_groups']=arithmetic
example=next(x for x in arithmetic if x['d']==8 and x['s']==1)
check('new_joint_constant_example',example['conductor']==16 and example['constant_degree_over_Q_i']==4 and example['order']==25165824)

source=HERE/'carlitz_cubic_fourth_root_all_shifts.tex'
result={'status':'PASS','source':source.name,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'checks':checks,'total_checks':sum(checks.values()),'certificates':cert}
out=HERE/'carlitz_cubic_fourth_root_verification.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'total_checks':result['total_checks'],'checks':checks,'json':str(out)},indent=2))
