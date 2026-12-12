#!/usr/bin/env python3
"""Exact diagnostics for the proved all-index Carlitz formulas.

This script checks finite identities and the explicit finite permutation
descriptions; the proof of the infinite theorem is in carlitz_power_groups.md.
"""
import itertools as it
import json
import math
import random
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parent

def units(n):
    return [1] if n==1 else [h for h in range(1,n) if math.gcd(h,n)==1]

def fundamental_discriminant(d):
    sf=(-1 if d<0 else 1)
    for p,e in s.factorint(abs(d)).items():
        if e%2: sf*=int(p)
    return sf if sf%4==1 else 4*sf

def constants(n,a,kappa):
    if n%2 or a%2:
        return [(h,0) for h in units(kappa)]
    k=n//2
    d=(-1)**(k-1)*math.comb(2*k-1,k)
    D=fundamental_discriminant(d)
    if kappa%abs(D)==0:
        return [(h,(1-int(s.kronecker_symbol(D,h)))//2) for h in units(kappa)]
    return [(h,t) for h in units(kappa) for t in (0,1)]

def permutations(n,a,b,arithmetic=False,raw=False):
    m=(n-1)//2
    k=n//2
    h0=k*(k-1)//2
    kappa=2*a if raw and n%2==0 else a
    gamma=constants(n,a,kappa) if arithmetic else [(1,0)]
    size=2*m*a+(a if raw and n%2==0 else 0)
    out=set()
    for pi in it.permutations(range(m)):
        for eps in it.product((0,1),repeat=m):
            se=sum(eps)
            for u in it.product(range(a),repeat=m):
                su=sum(u)
                for v in range(a):
                    for c,tau in gamma:
                        if n%2==0 and a%2==0 and (su+b*h0*v-se-tau)%2:
                            continue
                        p=[None]*size
                        for i in range(m):
                            for j in range(a):
                                p[(2*i)*a+j]=(2*pi[i]+eps[i])*a+(c*j+u[i])%a
                                p[(2*i+1)*a+j]=(2*pi[i]+1-eps[i])*a+(c*j-u[i]-b*n*v)%a
                        if raw and n%2==0:
                            for j in range(a):
                                p[2*m*a+j]=2*m*a+(c*j+(c-1)//2-b*k*v)%a
                        assert sorted(p)==list(range(size))
                        out.add(tuple(p))
    return out

def orbit_sizes(group):
    degree=len(next(iter(group)))
    unseen=set(range(degree)); out=[]
    while unseen:
        i=min(unseen)
        orb={p[i] for p in group}
        out.append(len(orb)); unseen-=orb
    return sorted(out)

def check_group(group,rng):
    degree=len(next(iter(group)))
    assert tuple(range(degree)) in group
    seq=sorted(group)
    for _ in range(min(120,len(seq)**2)):
        p=rng.choice(seq);q=rng.choice(seq)
        assert tuple(p[q[j]] for j in range(degree)) in group
    for p in rng.sample(seq,min(40,len(seq))):
        inv=[0]*degree
        for j,k in enumerate(p): inv[k]=j
        assert tuple(inv) in group

def exact_identities(max_n=20):
    q,T=s.symbols('q T')
    coeff=[s.Integer(1)]
    checks=[]
    for n in range(2,max_n+1):
        nxt=[]
        for j in range(n):
            left=coeff[j] if j<len(coeff) else 0
            right=coeff[j-1] if j else 0
            qj=sum(q**h for h in range(j+1))
            qnj=sum(q**h for h in range(n-j))
            nxt.append(s.expand(qj*left+q**j*qnj*right))
        coeff=nxt
        C=sum(c*T**j for j,c in enumerate(coeff))
        for j,c in enumerate(coeff):
            assert s.expand(c-q**(n*j-n*(n-1)//2)*coeff[n-1-j])==0
            lead=math.comb(n-1,j)
            P=s.Poly(c,q)
            assert P.nth(j*(j+1)//2)==lead
        if n%2==0:
            k=n//2;h=k*(k-1)//2
            lhs=s.expand(sum(c*q**(-k*j+h) for j,c in enumerate(coeff)))
            qfac=s.prod(sum(q**u for u in range(r)) for r in range(1,k+1))
            rhs=s.expand(math.comb(2*k,k)*qfac**2)
            assert s.expand(lhs-rhs)==0
            assert s.expand(sum(c*(-q**(-k))**j for j,c in enumerate(coeff)))==0
            checks.append({'n':n,'central_identity':True,'forced_factor':True})
        print('identity',n,flush=True)
    return checks

def finite_groups():
    rng=random.Random(20261212)
    checks=[]
    for n in range(3,9):
        m=(n-1)//2
        for a in range(1,5):
            for b in range(1,5):
                g=math.gcd(a,b*n);e=a//g
                base=2**m*math.factorial(m)*a**m*e
                parity=n%2==0 and a%2==0
                h0=(n//2)*(n//2-1)//2
                loss=2 if parity and b*h0*e%2==0 else 1
                expected=base//loss
                geo=permutations(n,a,b)
                assert len(geo)==expected,(n,a,b,len(geo),expected)
                want=[a,a] if n==4 and a%2==0 and b%2==0 else [2*m*a]
                assert orbit_sizes(geo)==want,(n,a,b,orbit_sizes(geo),want)
                check_group(geo,rng)
                ar=permutations(n,a,b,arithmetic=True)
                ext=len(units(a))
                if parity and b*h0*e%2==0:
                    ext=len(constants(n,a,a))
                assert len(ar)==expected*ext,(n,a,b,len(ar),expected*ext)
                assert orbit_sizes(ar)==[2*m*a]
                assert geo<=ar
                check_group(ar,rng)
                checks.append({'n':n,'a':a,'b':b,'geometric_order':len(geo),
                               'arithmetic_order':len(ar),'geometric_orbits':want})
        print('groups',n,flush=True)
    raw=[]
    for n in (4,6,8):
        for a,b in ((1,1),(2,1),(2,2),(3,2),(4,1),(4,2)):
            for arithmetic in (False,True):
                G=permutations(n,a,b,arithmetic=arithmetic,raw=True)
                check_group(G,rng)
                raw.append({'n':n,'a':a,'b':b,'arithmetic':arithmetic,
                            'order':len(G),'orbits':orbit_sizes(G)})
        print('raw',n,flush=True)
    return checks,raw

if __name__=='__main__':
    identities=exact_identities()
    groups,raw=finite_groups()
    result={'scope':'Finite diagnostics only; infinite assertions use the written proofs.',
            'central_identities':identities,'residual_groups':groups,'raw_groups':raw,
            'status':'all checks passed'}
    (ROOT/'carlitz_verification_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'residual_cases':len(groups),'raw_cases':len(raw)}))
