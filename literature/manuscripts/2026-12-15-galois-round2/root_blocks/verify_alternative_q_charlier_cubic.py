#!/usr/bin/env python3
"""Exact certificates for all shifted cubic alternative q-Charlier blocks."""
from pathlib import Path
from math import gcd,lcm
import json,hashlib
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
HERE=Path(__file__).resolve().parent
q,u,Z,Y,B=S.symbols('q u Z Y B');ss=q*q+q+1;checks={};cert={}
def check(name,test):
    assert bool(test),name
    checks[name]=checks.get(name,0)+1
def zero(x):return S.cancel(x)==0
f=q**3*Z**3-q*ss*(1-u)*Z**2+ss*(1-u)*(1-q*u)*Z-(1-u)*(1-q*u)*(1-q*q*u)
N=q**3-q*ss*(1-u)*B+ss*(1-u)*(1-q*u)*B*B-(1-u)*(1-q*u)*(1-q*q*u)*B**3
H=q*(2*q+1)**3*(2*q*q+q+1)*u**3+(q-1)*(2*q+1)**2*(2*q**3+4*q*q+2*q+1)*u*u+(q-1)**2*(q+1)*(q+2)*(3*q*q+2*q+1)*u+(q-1)**3*(q+1)**2
check('symbolic_discriminants',zero(S.discriminant(f,Z)+q*q*(q-1)**3*(u-1)**2*(q*u-1)*H))
check('symbolic_discriminants',zero(S.discriminant(f,Z).subs(u,q**-2)-(q-1)**6*(q+1)**3*ss**3*(q**3-2*q*q+2*q+1)/q**8))
check('symbolic_discriminants',zero(S.discriminant(H,u)+16*q*q*(q-1)**6*(q+1)**3*(2*q+1)**3*ss**3*(9*q**4+10*q**3+6*q*q+3*q-1)))
check('symbolic_discriminants',zero(S.discriminant(q**3*Z**3+q*ss*Z*Z+q*ss*Z+q**3,Z)+q**4*(q-1)**3*(2*q+1)**3*(2*q*q+q+1)))
Bc=q**3/(q**3-1)
check('private_exceptional_pole',zero((N/q**3).subs({B:Bc,u:q**-2})+1/(q*ss)))
for P,p in [(q**3-2*q*q+2*q+1,3),(9*q**4+10*q**3+6*q*q+3*q-1,2)]:check('modular_irreducibility',S.Poly(P,q,modulus=p).is_irreducible)
PP=27*(q**10+1)+106*(q**9+q)+199*(q**8+q*q)+1393*(q**7+q**3)+4954*(q**6+q**4)+7378*q**5
star=S.cancel(q**6*u**3*H.subs({q:1/q,u:1/u},simultaneous=True))
check('unit_circle_resultant',zero(S.resultant(H,star,u)-108*q*(q+1)**2*ss**11*PP))
ct=[(n,2,1) for n in [7,9,11,14,15,18,22,30]]+[(n,5,1) for n in [1,3,4,5,10,16,20]]+[(n,5,4) for n in [2,6,8,12,24]]
check('complete_cyclotomic_enumeration',sorted(n for n,p,r in ct)==[n for n in range(1,201) if S.totient(n)<=10])
for n,p,r in ct:check('cyclotomic_nonvanishing',int(S.resultant(PP,S.cyclotomic_poly(n,q),q))%p==r)
cert['cyclotomic_exclusion']=[{'n':n,'p':p,'residue':r} for n,p,r in sorted(ct)]

EE=S.Poly(S.expand(H*N),u)
rows=[
 (4,13,8,0,3,1,4,6,3,5*B*B-6*B+5,B**5-6*B**4-B**3-6*B*B+6*B-3,7),
 (5,11,4,0,4,2,6,6,2,5-5*B,5*B**5+B**4-2*B**3+5*B-4,6),
 (6,7,3,1,3,6,6,3,3,-3*B*B-3*B-2,B*B+2*B,2)]
private=[]
for ell,p,q0,j,k,aa,bb,dp,dq,U,V,res in rows:
    out=[];phi=S.cyclotomic_poly(ell,q)
    for index,power,degree in [(j,aa,dp),(k,bb,dq)]:
        r=S.Poly(S.rem(B**ell*EE.nth(index)+(B**ell-1)*EE.nth(index+ell),phi,q),B)
        check('exact_removed_B_orders',min(e[0] for e,c in r.terms())==power)
        quotient=S.cancel(r.as_expr()/B**power)
        check('retained_characteristic_zero_degree',S.Poly(quotient,B).degree()==degree)
        out.append(S.Poly(quotient.subs(q,q0),B,modulus=p))
    P,Q=out
    check('retained_modular_degree',P.degree()==dp and Q.degree()==dq)
    check('private_radical_bezout',(S.Poly(U,B,modulus=p)*P+S.Poly(V,B,modulus=p)*Q).as_expr()==1)
    check('private_radical_resultant',int(S.resultant(P,Q))%p==res)
    private.append({'ell':ell,'p':p,'q0':q0,'indices':[j,k],'removed_powers':[aa,bb],'P':str(P.as_expr()),'Q':str(Q.as_expr()),'U':str(U),'V':str(V),'resultant_mod_p':res})
cert['private_radical_certificates']=private
for ell,target in [(5,-25*(3*q**3+6*q*q+5*q+1)),(6,S.Integer(144))]:
    res=S.rem(S.resultant(N.subs(u,q),N.subs(u,q*q),B),S.cyclotomic_poly(ell,q),q)
    check('generic_private_seed_pair',zero(res-target))
rootrows=[(5,31,16,9,9),(6,19,8,2,13),(7,29,16,25,11),(8,17,9,15,5),(9,19,4,10,12),(10,31,27,3,1),(11,67,64,56,66),(12,37,8,4,4)]
for ell,p,q0,r1,r2 in rootrows:
    check('primitive_modular_q',S.n_order(q0,p)==ell)
    for power,expected in [(1,r1),(2,r2)]:
        pol=S.Poly(N.subs({q:q0,u:pow(q0,power,p)}),B,modulus=p)
        check('root_shift_private_seed_resultant',int(S.resultant(pol,S.Poly(B**ell-1,B,modulus=p)))%p==expected)
cert['root_shift_seed_pair_table']=rootrows

N4=S.expand(N.subs(q,S.I));H4=S.expand(H.subs(q,S.I));T=S.expand(N4.subs(u,S.I))
check('fourth_candidate_polynomial',zero(T+4*B**3-2*(1+S.I)*B*B-(1-S.I)*B+S.I))
fourth=[]
for name,pol in [('norm_discriminant',S.discriminant(N4,u)),('H_norm_resultant',S.resultant(H4,N4,u))]:
    rr=S.expand(S.resultant(T,pol,B));res=(int(S.re(rr))+2*int(S.im(rr)))%5
    check('fourth_generic_exception_resultant',res==2)
    fourth.append({'name':name,'exact_resultant':str(rr),'residue_mod_5_i_2':res})
check('fourth_Bc_exclusion',zero(T.subs(B,(1+S.I)/2)-(1-S.I)))
for b,rseed,rH in [(1,-1,-128+128*S.I),(S.I,-5,704+1728*S.I),(-1,47-16*S.I,-45632+15552*S.I),(-S.I,91+48*S.I,-163936+225504*S.I)]:
    nb=S.expand(N4.subs(B,b))
    check('fourth_root_seed_norm_table',zero(S.resultant(nb,u**4-1,u)-rseed))
    check('fourth_root_H_norm_table',zero(S.resultant(nb,H4,u)-rH))
check('fourth_last_norm_discriminant',zero(S.discriminant(N4.subs(B,-S.I),u)-(352+192*S.I)))
cert['fourth_generic_certificates']=fourth

def full_perm(ell,d,v=None,rot=0):
    if v is None:v=[0]*ell
    return Permutation([((j+rot)%ell)*d+(r+v[j])%d for j in range(ell) for r in range(d)])
def full_generators(ell,d):
    h=gcd(ell,d);v=[0]*ell;v[0]=1
    gens=[full_perm(ell,d,v,1)]
    for j in range(1,ell):
        v=[0]*ell;v[j]=1;v[0]=-1;gens.append(full_perm(ell,d,v))
    v=[0]*ell;v[0]=h;gens.append(full_perm(ell,d,v))
    return gens
normal=[]
for ell,d in [(4,d) for d in range(1,13)]+[(ell,d) for ell in [5,6,7,8] for d in [4,6,8]]:
    h=gcd(ell,d);gens=full_generators(ell,d);G=PermutationGroup(gens)
    NN=G.normal_closure([gens[0]]);quot=int(G.order()//NN.order())
    vx=[0]*ell;vx[1]=1;vx[0]=-1;xx=full_perm(ell,d,vx)
    check('one_private_inertia_order',h%quot==0)
    check('one_private_inertia_cyclic',PermutationGroup(list(NN.generators)+[xx]).order()==G.order())
    if ell==4:
        vz=[0]*ell;vz[0]=4;zero_inertia=full_perm(ell,d,vz)
        inertia_order=next(k for k in range(1,quot+1) if NN.contains(zero_inertia**k))
        check('fourth_zero_inertia_comparison',inertia_order==quot//gcd(quot,2))
        check('fourth_zero_inertia_relation',NN.contains(zero_inertia*xx**6))
        if quot>1:check('fourth_odd_norm_inertia_obstruction',inertia_order<quot and gcd(quot,3)==1)
    normal.append({'ell':ell,'d':d,'quotient_order':quot})
cert['actual_one_private_inertia_quotients']=normal

def joint_perm(ell,d,v=None,w=None,rot=0,sigma=(0,1,2),unit=1):
    if v is None:v=[0]*ell
    if w is None:w=[0]*3
    ans=[((j+rot)%ell)*d+(unit*r+v[j])%d for j in range(ell) for r in range(d)]
    ans += [(ell+sigma[j])*d+(unit*r+w[j])%d for j in range(3) for r in range(d)]
    return Permutation(ans)
arith=[]
for ell,d in [(4,2),(4,4),(4,8),(5,5),(6,6),(7,3),(8,4),(8,8),(9,3),(12,8)]:
    h=gcd(ell,d);v=[0]*ell;v[0]=1
    gens=[joint_perm(ell,d,v=v,rot=1),joint_perm(ell,d,sigma=(1,0,2)),joint_perm(ell,d,sigma=(0,2,1))]
    for j in range(1,ell):
        v=[0]*ell;v[j]=1;v[0]=-1;gens.append(joint_perm(ell,d,v=v))
    v=[0]*ell;v[0]=h;gens.append(joint_perm(ell,d,v=v))
    for j in range(3):
        wv=[0]*3;wv[j]=1;gens.append(joint_perm(ell,d,w=wv))
    GG=PermutationGroup(gens);geo=6*ell*d**(ell+3)//h
    check('actual_joint_geometric_groups',GG.order()==geo)
    check('joint_factor_orbits',sorted(map(len,GG.orbits()))==[3*d,ell*d])
    conductor=lcm(ell,d,2*h if ell%2==0 else 1)
    units=[z for z in range(conductor) if gcd(z,conductor)==1 and z%ell==1]
    for z in units:
        phase=(z-1)//2 % h if ell%2==0 else 0
        v=[0]*ell;v[0]=phase;gens.append(joint_perm(ell,d,v=v,unit=z))
    GG=PermutationGroup(gens)
    check('actual_joint_arithmetic_groups',GG.order()==geo*len(units))
    arith.append({'ell':ell,'d':d,'constant_conductor':conductor,'constant_degree_over_Q_q':len(units),'geometric_order':geo,'arithmetic_order':int(GG.order())})
cert['actual_joint_groups']=arith

def finite_block(ell,n):
    phi=S.cyclotomic_poly(ell,q);gauss=[S.Integer(1)]
    for nn in range(1,n+1):
        gauss=[S.rem((gauss[j] if j<nn else 0)+q**(nn-j)*(gauss[j-1] if j else 0),phi,q) for j in range(nn+1)]
    pol=S.Integer(0);poch=S.Integer(1)
    for j in range(n+1):
        if j:poch=S.rem(S.expand(poch*(1-u*q**(j-1))),phi,q)
        exponent=(j*(j-1)//2-(n-1)*j)%ell
        pol += S.rem(S.expand((-1)**j*q**exponent*gauss[j]*poch),phi,q)*Y**j
    return S.expand(pol)
for ell,m in [(4,1),(4,2),(5,1),(6,1)]:
    phi=S.cyclotomic_poly(ell,q)
    actual=finite_block(ell,m*ell+3)
    cubic=finite_block(ell,3)
    expected=(1-(1-u**ell)*Y**ell)**m*cubic
    check('cancelled_finite_series_factorization',S.rem(S.expand(actual-expected),phi,q)==0)

source=HERE/'alternative_q_charlier_cubic_all_shifts.tex'
result={'status':'PASS','source':source.name,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'checks':checks,'total_checks':sum(checks.values()),'certificates':cert}
out=HERE/'alternative_q_charlier_cubic_verification.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'total_checks':result['total_checks'],'checks':checks,'json':str(out)},indent=2))
