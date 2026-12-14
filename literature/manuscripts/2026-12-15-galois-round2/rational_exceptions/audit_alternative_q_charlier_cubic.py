#!/usr/bin/env python3
"""Independent checks of the cubic alternative q-Charlier boundary proof."""
import hashlib, json, math
from pathlib import Path
from datetime import datetime, timezone
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
HERE=Path(__file__).resolve().parent
q,u,Y,Z,B=S.symbols('q u Y Z B')
ss=q*q+q+1
R=1-ss/q**2*(1-u)*Y+ss/q**3*(1-u)*(1-q*u)*Y**2-(1-u)*(1-q*u)*(1-q*q*u)*Y**3/q**3
f=S.expand(q**3*Z**3-q*ss*(1-u)*Z**2+ss*(1-u)*(1-q*u)*Z-(1-u)*(1-q*u)*(1-q*q*u))
NB=S.expand(q**3*R.subs(Y,B))
H=S.expand(q*(2*q+1)**3*(2*q*q+q+1)*u**3+(q-1)*(2*q+1)**2*(2*q**3+4*q*q+2*q+1)*u**2+(q-1)**2*(q+1)*(q+2)*(3*q*q+2*q+1)*u+(q-1)**3*(q+1)**2)

def symbolic():
    assert S.factor(S.discriminant(f,Z)+q*q*(q-1)**3*(u-1)**2*(q*u-1)*H)==0
    hd=-16*q*q*(q-1)**6*(q+1)**3*(2*q+1)**3*ss**3*(9*q**4+10*q**3+6*q*q+3*q-1)
    assert S.factor(S.discriminant(H,u)-hd)==0
    pole=(q-1)**6*(q+1)**3*ss**3*(q**3-2*q*q+2*q+1)/q**8
    assert S.factor(S.discriminant(f.subs(u,q**-2),Z)-pole)==0
    assert S.factor(R.subs({Y:q**3/(q**3-1),u:q**-2})+1/(q*ss))==0
    P=27*(q**10+1)+106*(q**9+q)+199*(q**8+q*q)+1393*(q**7+q**3)+4954*(q**6+q**4)+7378*q**5
    reciprocal=S.expand(q**6*u**3*H.subs({u:1/u,q:1/q}, simultaneous=True))
    assert S.factor(S.resultant(H,reciprocal,u)-108*q*(q+1)**2*ss**11*P)==0
    cyclo=[]
    for n in range(1,201):
        if S.totient(n)<=10:
            assert S.resultant(P,S.cyclotomic_poly(n,q),q)!=0
            cyclo.append(n)
    return {'exact_cubic_identities':5,'excluded_cyclotomic_orders':cyclo}

def fourth_root():
    NN=S.expand(NB.subs(q,S.I));HH=S.expand(H.subs(q,S.I))
    T=S.expand(NN.subs(u,S.I))
    assert S.expand(T-(-4*B**3+2*(1+S.I)*B**2+(1-S.I)*B-S.I))==0
    def mod(expr):
        a,b=S.expand(expr).as_real_imag();return (int(a)+2*int(b))%5
    assert mod(S.resultant(T,S.discriminant(NN,u),B))==2
    assert mod(S.resultant(T,S.resultant(HH,NN,u),B))==2
    expected=[(-1,-128+128*S.I),(-5,704+1728*S.I),(47-16*S.I,-45632+15552*S.I),(91+48*S.I,-163936+225504*S.I)]
    rows=[]
    for bb,pair in zip((1,S.I,-1,-S.I),expected):
        n=S.expand(NN.subs(B,bb))
        a=S.expand(S.resultant(n,u**4-1,u));b=S.expand(S.resultant(n,HH,u))
        assert S.expand(a-pair[0])==0 and S.expand(b-pair[1])==0
        rows.append({'B':str(bb),'seed_resultant':str(a),'H_resultant':str(b)})
    assert S.degree(S.cancel(NN.subs(B,1)/u**3),u)==0
    assert S.degree(S.cancel(NN.subs(B,S.I)/(u**2*(u-1+S.I))),u)==0
    assert NN.subs({B:-1,u:0})==0 and S.diff(NN,u).subs({B:-1,u:0})!=0
    assert S.expand(S.discriminant(NN.subs(B,-S.I),u)-(352+192*S.I))==0
    # The repaired zero-inertia comparison is strict in every nontrivial case.
    comparisons=[]
    for order in (2,4):
        full=order//math.gcd(order,6)
        for valuation in (1,3):
            residual=order//math.gcd(order,valuation)
            assert full!=residual
            comparisons.append({'quotient_order':order,'norm_valuation':valuation,
                                'full_inertia_order':full,'residual_inertia_order':residual})
    return {'generic_exception_resultants_mod5':[2,2],'root_shift_rows':rows,
            'repaired_zero_inertia_comparisons':comparisons}

def low_order_certificates():
    out=[]
    E=S.Poly(S.expand(H*NB),u)
    for ell,p,q0,j,k,a,b in ((4,13,8,0,3,1,4),(5,11,4,0,4,2,6),(6,7,3,1,3,6,6)):
        pair=[]
        for index,power in ((j,a),(k,b)):
            rr=B**ell*E.nth(index)+(B**ell-1)*E.nth(index+ell)
            rr=S.Poly(rr,q).rem(S.Poly(S.cyclotomic_poly(ell,q),q)).as_expr().expand()
            assert S.rem(rr,B**power,B)==0
            div=S.cancel(rr/B**power)
            P=S.Poly(div.subs(q,q0),B,modulus=p)
            assert P.degree()==S.degree(div,B)
            pair.append(P)
        result=int(S.resultant(*pair))%p
        assert result
        out.append({'ell':ell,'p':p,'resultant':result})
    roots=[]
    for ell,p,q0 in ((5,31,16),(6,19,8),(7,29,16),(8,17,9),(9,19,4),(10,31,27),(11,67,64),(12,37,8)):
        assert S.n_order(q0,p)==ell
        values=[]
        for r in (1,2):
            P=S.Poly(NB.subs({q:q0,u:pow(q0,r,p)}),B,modulus=p)
            Q=S.Poly(B**ell-1,B,modulus=p)
            assert P.degree()==3
            result=int(S.resultant(P,Q))%p
            assert result
            values.append(result)
        roots.append({'ell':ell,'modular_resultants':values})
    return {'private_radical_certificates':out,'root_shift_certificates':roots}

def inertia_groups():
    def perm(ell,d,v,b):
        return Permutation([((j+b)%ell)*d+(r+v[j])%d for j in range(ell) for r in range(d)])
    rows=[]
    for ell,d in ((4,2),(4,4),(4,6),(5,3),(5,5),(6,2),(6,4),(6,6)):
        h=math.gcd(ell,d);v=[1]+[0]*(ell-1)
        a=perm(ell,d,v,0);t=perm(ell,d,v,1)
        gens=[t,perm(ell,d,[h]+[0]*(ell-1),0)]
        for j in range(1,ell):
            v=[0]*ell;v[0]=-1;v[j]=1;gens.append(perm(ell,d,v,0))
        G=PermutationGroup(gens);assert G.order()==ell*d**ell//h
        N=G.normal_closure(PermutationGroup([t]));index=int(G.order()//N.order())
        assert h%index==0
        both=G.normal_closure(PermutationGroup([t,a*t*~a]));assert both.order()==G.order()
        rows.append({'ell':ell,'d':d,'one_inertia_quotient_order':index,
                     'adjacent_inertias_generate_normally':True})
    return rows

def main():
    out={'status':'PASS','timestamp_utc':datetime.now(timezone.utc).isoformat(),
         'symbolic':symbolic(),'low_order':low_order_certificates(),
         'fourth_root':fourth_root(),'normal_closure_groups':inertia_groups()}
    source=HERE.parent/'root_blocks/alternative_q_charlier_cubic_all_shifts.tex'
    out['source_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
    out['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (HERE/'alternative_q_charlier_cubic_independent_audit.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: cubic identities, unit-circle exclusions, low-order certificates, repaired fourth-root boundaries, and normal closures')

if __name__=='__main__': main()
