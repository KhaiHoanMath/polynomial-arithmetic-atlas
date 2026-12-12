#!/usr/bin/env python3
"""Exact diagnostics for cubic_seed_all_powers_complete_algorithm.md.

The construction never calls a Galois-group routine on the composed polynomial.
For small d this diagnostic accelerates the proof's bounded minimal-polynomial
enumeration by factoring Z^d-A^w in the degree-at-most-six seed field. Tests over
the cyclotomic compositum have degree at most three. The final comparison with
SymPy's degree<=6 Galois routine is independent and optional, after construction.
"""
from __future__ import annotations
import argparse
import itertools
import json
import math
import random
import time
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.numberfields import primitive_element
from verify_dyadic_group_algorithm import linear_roots, sfpart, coeff_key

X=sp.Symbol('X')


def sign_perm(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def horner(cs, value, field):
    out=field.zero
    for c in cs: out=out*value+field.convert(c)
    return out


def construct(a,c,d,direct=False,seed_polynomial=None):
    started=time.monotonic()
    f=sp.Poly(X**3+a*X-c if seed_polynomial is None else seed_polynomial,X,domain=sp.QQ).monic()
    fac=f.factor_list()[1]
    cubic=next((g for g,e in fac if g.degree()==3),None)
    quad=next((g for g,e in fac if g.degree()==2),None)
    disc=sp.discriminant(f.as_expr(),X)
    dn,dd=map(int,sp.fraction(disc))
    seedgens=[]
    if cubic is not None:
        seedkind='C3' if disc>0 and math.isqrt(dn)**2==dn and math.isqrt(dd)**2==dd else 'S3'
        rootexpr=sp.CRootOf(f.as_expr(),0)
        seedgens=[rootexpr]
        if seedkind=='S3': seedgens.append(sp.sqrt(disc))
    elif quad is not None:
        seedkind='C2'; seedgens=[sp.sqrt(quad.discriminant())]
    else:
        seedkind='1'
    if seedgens:
        _,lcoeffs=primitive_element(seedgens,X)
        thetaL=sp.expand(sum(b*g for b,g in zip(lcoeffs,seedgens)))
        L=sp.QQ.algebraic_field(thetaL)
    else:
        lcoeffs=[]; L=sp.QQ
    lfac=sp.Poly(f.as_expr(),X,domain=L).factor_list()[1]
    roots=[]; mult=[]; zero_mult=0
    for g,e in lfac:
        assert g.degree()==1
        cs=g.rep.to_list(); r=-cs[1]/cs[0]
        if r==L.zero: zero_mult=e
        else: roots.append(r); mult.append(e)
    s=len(roots)
    assert s>0
    if seedkind=='S3': G=list(itertools.permutations(range(s)))
    elif seedkind=='C3': G=[p for p in itertools.permutations(range(s)) if sign_perm(p)==1]
    elif seedkind=='C2':
        inds=[i for i,r in enumerate(roots) if horner(quad.all_coeffs(),r,L)==L.zero]
        assert len(inds)==2
        pp=list(range(s));pp[inds[0]],pp[inds[1]]=pp[inds[1]],pp[inds[0]]
        G=[tuple(range(s)),tuple(pp)]
    else: G=[tuple(range(s))]
    if cubic is not None:
        origin=roots.index(L.convert(rootexpr))
    quadratic_class=(sfpart(dn*dd) if seedkind=='S3' else
                     sfpart(int(sp.numer(quad.discriminant())*sp.denom(quad.discriminant()))) if seedkind=='C2' else None)
    w0=4 if quadratic_class==-1 else 6 if quadratic_class==-3 else 2
    w=math.gcd(d,w0);h=d//w

    zeta=sp.expand_complex(sp.exp(2*sp.pi*sp.I/d))
    egens=seedgens+[zeta]
    _,ecoeffs=primitive_element(egens,X)
    thetaE=sp.expand(sum(b*g for b,g in zip(ecoeffs,egens)))
    E=sp.QQ if thetaE.is_Rational else sp.QQ.algebraic_field(thetaE)
    gensE=[E.convert(g) for g in egens]
    ze=gensE[-1]
    thetaLe=sum((E.convert(b)*g for b,g in zip(lcoeffs,gensE)),E.zero)
    def embed(z):
        return E.convert(z) if L==sp.QQ else horner(z.to_list(),thetaLe,E)
    ae=[embed(r) for r in roots]
    zpow=[ze**j for j in range(d)]
    logs={coeff_key(z):j for j,z in enumerate(zpow)}
    def zlog(z): return logs[coeff_key(z)]
    wk=[L.convert(sp.expand_complex(sp.exp(2*sp.pi*sp.I*j/w))) for j in range(w)]

    # Explicit compatible-pair construction, including cyclic cubic intersections.
    Gamma=[]
    for sigma in G:
        for u in range(d):
            if math.gcd(u,d)!=1: continue
            if cubic is not None:
                imgs=[ae[sigma[origin]]]
                if seedkind=='S3':imgs.append(sign_perm(sigma)*gensE[1])
            elif quad is not None:imgs=[sign_perm(sigma)*gensE[0]]
            else:imgs=[]
            imgs.append(ze**u)
            point=sum((E.convert(b)*v for b,v in zip(ecoeffs,imgs)),E.zero)
            def apply(z): return z if E==sp.QQ else horner(z.to_list(),point,E)
            if E!=sp.QQ and horner(E.ext.minpoly.all_coeffs(),point,E)!=E.zero:continue
            if apply(ze)!=ze**u: continue
            if any(apply(ae[i])!=ae[sigma[i]] for i in range(s)):continue
            Gamma.append((sigma,u,point))
    degreeE=1 if E==sp.QQ else E.ext.minpoly.degree()
    assert len(Gamma)==degreeE

    relation_roots={}; bounded_tests=0; direct_tests=0
    for v in itertools.product(range(d),repeat=s):
        A=L.one
        for al,vi in zip(roots,v):A*=al**vi
        if all(w*vi%d==0 for vi in v):
            bs=[L.one]
            for al,vi in zip(roots,v):bs[0]*=al**(w*vi//d)
        else:bs=linear_roots(L,d,A**w)
        passed=False
        if bs:
            b=bs[0]; kap=A/b**h
            j=next(j for j in range(w) if wk[j]==kap)
            z=embed(b)*zpow[j%d]
            bounded_tests+=1
            if w==4:
                us=linear_roots(E,2,z)
                rs=linear_roots(E,2,us[0]) if us else []
            elif w==6:
                us=linear_roots(E,2,z)
                vs=linear_roots(E,3,z) if us else []
                rs=[vs[0]**2/us[0]] if vs else []
            else:rs=linear_roots(E,w,z)
            if rs:
                rr=rs[0];assert rr**d==embed(A)
                relation_roots[v]=rr;passed=True
        if direct:
            direct_tests+=1
            assert bool(linear_roots(E,d,embed(A)))==passed,(a,c,d,v)
    R=sorted(relation_roots)
    cols=[sp.eye(s)[:,i]*d for i in range(s)]+[sp.Matrix(v) for v in R]
    H=hermite_normal_form(sp.Matrix.hstack(*cols));Hi=H.inv()
    vbase=[tuple(int(H[i,j]) for i in range(s)) for j in range(s)]
    ll=[]
    for v in vbase:
        rem=tuple(vi%d for vi in v);root=relation_roots[rem]
        for i in range(s):root*=ae[i]**((v[i]-rem[i])//d)
        ll.append(root)
    M=Hi*(d*sp.eye(s));assert all(x.q==1 for x in M)
    coeffs=[[int(M[j,i]) for j in range(s)] for i in range(s)]
    targets=[]
    for i in range(s):
        prod=E.one
        for j in range(s):prod*=ll[j]**coeffs[i][j]
        targets.append(-zlog(prod/ae[i])%d)
    phases=next((t for t in itertools.product(range(d),repeat=s)
                 if all(sum(coeffs[i][j]*t[j] for j in range(s))%d==targets[i]
                        for i in range(s))),None)
    assert phases is not None
    ll=[z*zpow[t] for z,t in zip(ll,phases)]
    def lam(v):
        vv=Hi*sp.Matrix(v);assert all(x.q==1 for x in vv)
        ans=E.one
        for z,k in zip(ll,vv):ans*=z**int(k)
        return ans
    for i in range(s):assert lam(tuple(d*int(j==i) for j in range(s)))==ae[i]
    perms=set();cosets=[]
    for sigma,u,point in Gamma:
        def apply(z):return z if E==sp.QQ else horner(z.to_list(),point,E)
        qs=[]
        for v,z in zip(vbase,ll):
            pv=[0]*s
            for i in range(s):pv[sigma[i]]=v[i]
            qs.append(zlog(apply(z)/lam(pv)))
        count=0
        for t in itertools.product(range(d),repeat=s):
            if any((sum(vi*ti for vi,ti in zip(v,t))-q)%d for v,q in zip(vbase,qs)):continue
            perm=tuple(sigma[i]*d+(u*j+t[i])%d for i in range(s) for j in range(d))
            perms.add(perm);count+=1
        assert count==d**s//len(R)
        cosets.append({'permutation':sigma,'unit':u,'congruences':qs,'lifts':count})
    expected=len(Gamma)*d**s//len(R)
    assert len(perms)==expected
    pp=sorted(perms);rng=random.Random(a*101+c*17+d)
    for _ in range(min(100,len(pp)**2)):
        p=rng.choice(pp);q=rng.choice(pp)
        assert tuple(p[q[i]] for i in range(s*d)) in perms
    unseen=set(range(s*d));orbits=[]
    while unseen:
        j=min(unseen);orb={p[j] for p in pp};unseen-=orb
        mm=mult[j//d];assert all(mult[i//d]==mm for i in orb)
        orbits.append((len(orb),mm))
    if zero_mult:orbits.append((1,d*zero_mult))
    composed=sp.Poly(f.as_expr().subs(X,X**d),X)
    cf=composed.factor_list()[1]
    degrees=sorted((g.degree(),e) for g,e in cf)
    assert sorted(orbits)==degrees,(a,c,d,orbits,degrees)
    independent=None
    if len(cf)==1 and composed.degree() in [2,3,4,5,6]:
        independent=int(sp.polys.numberfields.galois_group(composed)[0].order())
        assert independent==expected,(a,c,d,independent,expected)
    return {'a':a,'c':c,'d':d,'seed_polynomial':str(f.as_expr()),'seed_discriminant':str(disc),'seed_group':seedkind,
            'roots_of_unity_order':w0,'w':w,'coefficient_field_degree':len(Gamma),
            'relations':R,'lattice_basis':vbase,'group_order':expected,
            'factor_degrees_and_multiplicities':degrees,'arithmetic_cosets':cosets,
            'independent_small_degree_group_order':independent,
            'bounded_degree_tests':bounded_tests,'direct_comparison_tests':direct_tests,
            'elapsed_seconds':round(time.monotonic()-started,3)}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--a',type=int);ap.add_argument('--c',type=int)
    ap.add_argument('--d',type=int);ap.add_argument('--direct',action='store_true')
    args=ap.parse_args()
    cases=[(args.a,args.c,args.d)] if args.a is not None else [
        (-1,2,1),(-1,2,2),(-1,2,3),
        (-7,7,1),(-7,7,2),(-7,7,3),
        (-3,4,1),(-3,4,2),(-3,4,4),
        (6,2,1),(6,2,2),(6,2,3),
        (1,2,1),(1,2,2),(1,2,3),
        (-3,2,1),(-3,2,2),(-3,2,4),
        (-7,-6,1),(-7,-6,2),(-7,-6,3)]
    rows=[];out=Path(__file__).with_name('cubic_group_verification.json')
    for a,c,d in cases:
        row=construct(a,c,d,args.direct)
        rows.append(row);out.write_text(json.dumps({'passed':True,'cases':rows},indent=2)+'\n')
        print(json.dumps({k:row[k] for k in ['a','c','d','seed_group','w','group_order','factor_degrees_and_multiplicities','elapsed_seconds']}),flush=True)
    print('PASS',len(rows),'cases',flush=True)

if __name__=='__main__':main()
