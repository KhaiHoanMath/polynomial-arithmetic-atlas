#!/usr/bin/env python3
"""Exact finite certificates for all-order Charlier block disjointness.

The theorem is proved in the TeX manuscript.  These computations verify its
normalizations, concrete inertia words and arithmetic root permutations.
"""
from collections import defaultdict, deque
from itertools import product
from math import gcd, lcm
from pathlib import Path
from hashlib import sha256
import json
import sympy as S
from sympy.combinatorics import Permutation, PermutationGroup

HERE = Path(__file__).resolve().parent
q, B, z, u, A = S.symbols('q B z u A')

def clean(f):
    return {k:v for k,v in f.items() if v}

def shifted(f, ell, dy=0, da=0, dq=0, scale=1):
    out=defaultdict(int)
    for (iy,ia,iq),v in f.items():
        out[iy+dy,ia+da,(iq+dq)%ell]+=scale*v
    return clean(out)

def add(f,g):
    out=defaultdict(int,f)
    for k,v in g.items():out[k]+=v
    return clean(out)

def mul(f,g,ell):
    out=defaultdict(int)
    for (iy,ia,iq),v in f.items():
        for (jy,ja,jq),w in g.items():
            out[iy+jy,ia+ja,(iq+jq)%ell]+=v*w
    return clean(out)

def zero_in_cyclotomic(f,ell):
    phi=S.Poly(S.cyclotomic_poly(ell,q),q)
    coefficients=defaultdict(dict)
    for (iy,ia,iq),v in f.items():coefficients[iy,ia][(iq,)]=v
    return all(S.Poly.from_dict(c,q).rem(phi).is_zero for c in coefficients.values())

def gaussian_row(n,ell):
    one={(0,0,0):1}
    row=[one]
    for m in range(1,n+1):
        row=[add(row[k-1] if k else {},
                 shifted(row[k],ell,dq=k) if k<len(row) else {})
             for k in range(m+1)]
    return row

def finite_charlier(n,ell):
    row=gaussian_row(n,ell)
    result={}
    poch={(0,0,0):1}
    for j in range(n+1):
        term=mul(row[j],poch,ell)
        result=add(result,shifted(term,ell,dy=j,
                                 dq=j*(j-1)//2-(n-1)*j,scale=(-1)**j))
        poch=mul(poch,{(0,0,0):1,(0,1,(n+j)%ell):1},ell)
    return result

report={'status':'running','factorizations':[], 'inertia_groups':[],
        'arithmetic_groups':[], 'branch_exclusions':0,
        'source_sha256':sha256((HERE/'alternative_q_charlier_higher_root_blocks.tex').read_bytes()).hexdigest()}

for ell in range(3,17):
    block={(0,0,0):1,(ell,0,0):-1,(ell,ell,0):(-1)**ell}
    residual={(0,0,0):1,(1,0,0):-1,(1,1,1):-1}
    power={(0,0,0):1}
    for m in (1,2):
        power=mul(power,block,ell)
        for r in (0,1):
            n=m*ell+r
            expected=mul(power,residual,ell) if r else power
            difference=add(finite_charlier(n,ell),shifted(expected,ell,scale=-1))
            assert zero_in_cyclotomic(difference,ell),(ell,n)
            report['factorizations'].append([ell,n])
print(f'{len(report["factorizations"])} full finite-series identities verified.',flush=True)

def phase_perm(ell,d,j):
    return tuple(i*d+(r+int(i==j))%d for i in range(ell) for r in range(d))

def top_perm(ell,d):
    return tuple(((i+1)%ell)*d+(r+int(i==0))%d
                 for i in range(ell) for r in range(d))

def compose(f,g):
    return tuple(f[g[i]] for i in range(len(f)))

def inverse(f):
    out=[0]*len(f)
    for i,j in enumerate(f):out[j]=i
    return tuple(out)

def power(f,k):
    if k<0:return power(inverse(f),-k)
    out=tuple(range(len(f)))
    while k:
        if k&1:out=compose(out,f)
        f=compose(f,f);k//=2
    return out

def conjugate(f,g):
    return compose(compose(f,g),inverse(f))

# These are actual permutations on all ell*d roots, not abstract phase counts.
for ell in range(3,11):
    for d in range(1,9):
        aa=phase_perm(ell,d,0)
        tt=top_perm(ell,d)
        h=gcd(ell,d)
        assert Permutation(list(tt)).order()==ell*d
        inertia=[conjugate(power(aa,k),tt) for k in range(ell+1)]
        difference=compose(inertia[1],inverse(inertia[0]))
        expected=compose(phase_perm(ell,d,0),inverse(phase_perm(ell,d,1)))
        assert difference==expected
        generators=[tt]+[conjugate(power(tt,j),difference) for j in range(ell)]
        group=PermutationGroup([Permutation(list(g)) for g in generators])
        expected_order=ell*d**ell//h
        assert group.order()==expected_order,(ell,d,group.order(),expected_order)
        # Killing adjacent inertia kills the phase differences and one top
        # generator. Verify the constructive normal-closure generating set.
        for k in range(ell):
            first=inertia[k]
            second=inertia[k+1]
            dd=compose(second,inverse(first))
            assert dd==difference
            normal_generators=[first]+[conjugate(power(tt,j),dd) for j in range(ell)]
            normal=PermutationGroup([Permutation(list(g)) for g in normal_generators])
            assert normal.order()==expected_order,(ell,d,k)
        report['inertia_groups'].append({'ell':ell,'d':d,'order':expected_order,
                                         'adjacent_pairs_checked':ell})
print(f'{len(report["inertia_groups"])} inertia groups and all adjacent pairs verified.',flush=True)

# The only simultaneous conditions B^ell=1 and (1-1/B)^ell=1 occur at
# primitive sixth roots, and only when six divides ell.
for ell in range(3,65):
    common=S.Poly(S.gcd(B**ell-1,(B-1)**ell-B**ell),B).monic().as_expr()
    expected=B**2-B+1 if ell%6==0 else S.Integer(1)
    assert S.expand(common-expected)==0,(ell,common)
    report['branch_exclusions']+=1

def root_action(ell,d,mult,b,v,w):
    full=tuple(((mult*j+b)%ell)*d+(mult*r+v[j])%d
               for j in range(ell) for r in range(d))
    residual=tuple(ell*d+(mult*r+w)%d for r in range(d))
    return full+residual

def closure(generators):
    identity=tuple(range(len(generators[0])))
    seen={identity};queue=deque([identity])
    while queue:
        f=queue.popleft()
        for g in generators:
            h=compose(g,f)
            if h not in seen:seen.add(h);queue.append(h)
    return seen

# Exact arithmetic characters and all generated root permutations at B=1.
for ell,d in ((3,2),(3,3),(4,2),(4,4),(5,2),(6,2)):
    h=gcd(ell,d)
    N=lcm(ell,d,2*h if ell%2==0 else 1)
    allowed=set();generators=[]
    units=[v for v in range(N) if gcd(v,N)==1]
    for mult in units:
        target=(mult-1)//2%h if ell%2==0 else 0
        local=[]
        for b in range(ell):
            for v in product(range(d),repeat=ell):
                if (sum(v)-b)%h!=target:continue
                for w in range(d):
                    action=root_action(ell,d,mult,b,v,w)
                    allowed.add(action)
                    local.append(action)
        assert len(local)==ell*d**(ell+1)//h
        # One lift per constant automorphism, with all geometric elements.
        generators.extend(local if mult==1 else local[:1])
    expected=ell*d**(ell+1)//h*int(S.totient(N))
    assert len(allowed)==expected
    # Schreier-Sims first reduces the long generating set to a short strong
    # generating set; a separate exact closure checks the displayed set.
    pg=PermutationGroup([Permutation(list(g)) for g in generators])
    pg.schreier_sims()
    small=[tuple(g(i) for i in range((ell+1)*d)) for g in pg.strong_gens]
    generated=closure(small)
    assert generated==allowed,(ell,d)
    report['arithmetic_groups'].append({'ell':ell,'d':d,'constant_conductor':N,
                                       'geometric_order':ell*d**(ell+1)//h,
                                       'arithmetic_order':expected})
print('Full arithmetic character groups verified in all example cases.',flush=True)

report['status']='passed'
(HERE/'alternative_q_charlier_higher_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('All higher-order Charlier verification checks passed.',flush=True)
