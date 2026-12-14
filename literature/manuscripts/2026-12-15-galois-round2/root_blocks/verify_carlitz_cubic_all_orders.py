#!/usr/bin/env python3
"""Exact finite certificates for the all-order cubic Carlitz theorem."""
from pathlib import Path
from itertools import product
from fractions import Fraction
from math import gcd,lcm
import json,hashlib
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
HERE=Path(__file__).resolve().parent
q,a,Y,B,w=S.symbols('q a Y B w');ss=q*q+q+1
checks={};cert={}
def check(name,test):
    assert bool(test),name
    checks[name]=checks.get(name,0)+1
def zero(x):return S.cancel(x)==0
f=Y**3-ss*(a+1)*Y**2+ss*(q*a*a+(q+1)*a+q)*Y-q*(a+1)*(q*q*a*a+(q+1)*a+q*q)
Delta=S.Poly(S.discriminant(f,Y),a)
c=[S.factor(Delta.nth(i)) for i in range(4)]
C=S.cancel((c[0]*(w**3-3*w)+c[1]*(w*w-2)+c[2]*w+c[3])/(q-1)**3)
H=9*(q**14+1)+10*(q**13+q)+123*(q**12+q*q)+613*(q**11+q**3)+1409*(q**10+q**4)+5690*(q**9+q**5)+17499*(q**8+q**6)+25470*q**7
check('reciprocal_identity',zero(Delta.as_expr()-a**6*Delta.as_expr().subs(a,1/a)))
check('reciprocal_identity',zero(Delta.as_expr()-(q-1)**3*a**3*C.subs(w,a+1/a)))
check('conjugate_resultant',zero(S.resultant(C,S.cancel(q**7*C.subs(q,1/q)),w)-4*(q-1)**9*(q+1)**5*ss**7*H))
rows={2:([7,9,11,13,14,15,18,21,22,26,28,30,36,42],1),5:([1,3,4,5,8,10,20],1)}
table=[(n,p,r) for p,(ns,r) in rows.items() for n in ns]
table += [(n,5,4) for n in [2,12,16,24]]+[(6,7,1)]
eligible=[n for n in range(1,393) if S.totient(n)<=14]
check('complete_cyclotomic_enumeration',sorted(n for n,p,r in table)==eligible)
for n,p,r in table:check('cyclotomic_resultant_certificates',int(S.resultant(H,S.cyclotomic_poly(n,q),q))%p==r)
cert['cyclotomic_exclusion']=[{'n':n,'p':p,'resultant_mod_p':r} for n,p,r in sorted(table)]
E=S.Poly(S.expand(f.subs(Y,B)*Delta.as_expr()),a)
private_rows=[
 (4,5,2,9,6,B**5+B**4+2*B**3-B+2,2*B**8+B**7+B**6+2*B**5+2*B**4-2*B**3+B*B-B+2,1),
 (5,11,3,8,6,5*B**5-2*B**3+5*B*B+5*B-2,3*B**7+5*B**6+4*B**5-3*B**4+2*B**3-5*B*B+4,5),
 (6,7,3,9,6,2*B**5+2*B**4-2*B**3+2,-2*B**8+3*B**7-B**6-B**5+3*B**4+B**3-3*B*B-2*B-3,3)]
private=[]
for ell,p,q0,degp,degq,U,V,res in private_rows:
    R=[]
    for j in [0,3]:
        rr=S.expand(sum(E.nth(j+r*ell)*(B**ell-1)**r for r in range(3)))
        R.append(S.Poly(rr.subs(q,q0),B,modulus=p))
    P,Q=R
    check('private_branch_degrees',P.degree()==degp and Q.degree()==degq)
    check('primitive_modular_specialization',int(S.cyclotomic_poly(ell,q).subs(q,q0))%p==0)
    check('private_branch_bezout',(S.Poly(U,B,modulus=p)*P+S.Poly(V,B,modulus=p)*Q).as_expr()==1)
    check('private_branch_resultant',int(S.resultant(P,Q))%p==res)
    private.append({'ell':ell,'p':p,'q0':q0,'P':str(P.as_expr()),'Q':str(Q.as_expr()),'U':str(U),'V':str(V),'resultant_mod_p':res})
cert['private_radical_certificates']=private
for ell,expected in [(4,[1,-3,-79-16*q,477-80*q]),(6,[1,65,528*q-1775,20352*q-5683,75325-21696*q,-912*q-1603])]:
    phi=S.cyclotomic_poly(ell,q)
    for j,value in enumerate(expected):
        res=S.rem(S.resultant(f.subs(Y,q**j),a**ell+1,a),phi,q)
        check('root_shift_resultants',zero(res-value))
        check('root_shift_nonvanishing',S.gcd(S.Poly(value,q),S.Poly(phi,q)).degree()==0)

def full_perm(ell,d,v=None,rot=0):
    if v is None:v=[0]*ell
    return Permutation([((j+rot)%ell)*d+(k+v[j])%d for j in range(ell) for k in range(d)])
normal=[]
for ell,d,s,step in [(5,d,s,2) for d in [2,4,6,10] for s in [1,2,3]]+[(ell,d,s,1) for ell in [4,6,7,9] for d,s in [(3,1),(4,2),(6,3)]]:
    h=gcd(d,s*ell);gens=[full_perm(ell,d,rot=1)]
    for j in range(ell-1):
        v=[0]*ell;v[j]=1;v[-1]=-1;gens.append(full_perm(ell,d,v))
    v=[0]*ell;v[0]=h;gens.append(full_perm(ell,d,v))
    G=PermutationGroup(gens)
    va=[0]*ell;va[0]=1;aa=full_perm(ell,d,va);gg=full_perm(ell,d,rot=1)
    killed=[aa**k*gg*aa**(-k) for r in range(s) for k in [r*ell,r*ell+step]]
    check('private_inertia_membership',all(G.contains(x) for x in killed))
    N=G.normal_closure(killed)
    check('actual_private_inertia_normal_closures',G.order()//N.order()==d//h)
    normal.append({'ell':ell,'d':d,'s':s,'step':step,'quotient_order':int(G.order()//N.order())})
cert['normal_closure_groups']=normal

def bezout(ell):
    e=gcd(ell,3);L,M=ell//e,3//e
    u=0 if M==1 else pow(L,-1,M)
    v=(1-u*L)//M
    return e,L,M,u,v

def joint_perm(ell,d,p=None,w=None,rot=0,sigma=(0,1,2),unit=1):
    if p is None:p=[0]*ell
    if w is None:w=[0]*3
    ans=[((j+rot)%ell)*d+(unit*k+p[j])%d for j in range(ell) for k in range(d)]
    ans += [(ell+sigma[j])*d+(unit*k+w[j])%d for j in range(3) for k in range(d)]
    return Permutation(ans)

def joint_geometric_generators(ell,d,s):
    e,L,M,u,v=bezout(ell);g=gcd(d,s*e)
    gens=[joint_perm(ell,d,rot=1),joint_perm(ell,d,sigma=(1,0,2)),joint_perm(ell,d,sigma=(0,2,1))]
    for j in range(ell-1):
        p=[0]*ell;p[j]=1;p[-1]=-1;gens.append(joint_perm(ell,d,p=p))
    for j in range(2):
        w=[0]*3;w[j]=1;w[-1]=-1;gens.append(joint_perm(ell,d,w=w))
    p=[0]*ell;p[-1]=L*g
    gens.append(joint_perm(ell,d,p=p,w=[0,0,M*g]))
    return gens

examples=[(4,8,1),(5,2,1),(5,4,2),(6,2,1),(6,4,2),(6,6,1),(7,3,1),(7,3,3),(8,4,1),(8,6,2),(9,3,1),(9,4,2),(10,5,1),(10,6,3),(12,4,1),(12,6,2)]
arithmetic=[]
for ell,d,s in examples:
    e,L,M,u,v=bezout(ell);g=gcd(d,s*e)
    h1,h2=gcd(d,s*ell),gcd(d,3*s)
    check('bezout_and_intersection',u*L+v*M==1 and gcd(h1,h2)==g)
    check('individual_constant_inclusion',(g*L)%h1==0 and (g*M)%h2==0)
    gens=joint_geometric_generators(ell,d,s)
    G=PermutationGroup(gens);geo=6*ell*d**(ell+2)//g
    check('actual_joint_geometric_orders',G.order()==geo)
    check('geometric_factor_orbits',sorted(map(len,G.orbits()))==[3*d,ell*d])
    cphase=Fraction(u*(ell-1),2)+Fraction(3*v,ell)
    lamphase=cphase/g
    conductor=lcm(ell,d,2*d if ell%2==0 else 1,lamphase.denominator)
    units=[z for z in range(conductor) if gcd(z,conductor)==1 and z%ell==1]
    for z in units:
        ac=(z-1)//2 % d if ell%2==0 else 0
        bc=cphase*(z-1)
        check('constant_character_integrality',bc.denominator==1)
        bc=int(bc)%g
        V=(v*ac+L*bc)%d;W=(-u*ac+M*bc)%d
        check('joint_phase_conditions',(M*V-L*W-ac)%d==0 and (u*V+v*W-bc)%g==0)
        p=[0]*ell;p[-1]=V
        gens.append(joint_perm(ell,d,p=p,w=[0,0,W],unit=z))
    G=PermutationGroup(gens)
    check('actual_joint_arithmetic_orders',G.order()==geo*len(units))
    check('arithmetic_factor_orbits',sorted(map(len,G.orbits()))==[3*d,ell*d])
    arithmetic.append({'ell':ell,'d':d,'s':s,'e':e,'g':g,'u':u,'v':v,'C_phase':str(cphase),'constant_conductor':conductor,'constant_degree_over_Q_q':len(units),'geometric_order':geo,'arithmetic_order':int(G.order())})
cert['actual_joint_groups']=arithmetic

source=HERE/'carlitz_cubic_all_orders_all_shifts.tex'
result={'status':'PASS','source':source.name,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'checks':checks,'total_checks':sum(checks.values()),'certificates':cert}
out=HERE/'carlitz_cubic_all_orders_verification.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'total_checks':result['total_checks'],'checks':checks,'json':str(out)},indent=2))
