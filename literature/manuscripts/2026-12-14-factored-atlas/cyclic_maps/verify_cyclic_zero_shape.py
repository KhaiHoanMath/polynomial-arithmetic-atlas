#!/usr/bin/env python3
"""Exact finite checks for the infinite theorems proved in the companion TeX."""
from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path
import hashlib, json, time
import sympy as S
from sympy.matrices.normalforms import smith_normal_form

BASE = Path(__file__).resolve().parent
started = time.monotonic()
checks = Counter()
def check(ok, name, detail=None):
    assert ok, (name, detail)
    checks[name] += 1

def incidence(ell, h, r):
    M = S.zeros(ell, r)
    for j in range(1, r+1):
        M[j % ell, j-1] += 1
        M[(j-h) % ell, j-1] -= 1
    return M

# Integer Smith form detects torsion relevant to composite radical degrees.
for ell in range(2, 19):
    for h in range(1, ell):
        h0 = gcd(ell, h)
        for r in range(1, ell+1):
            M = incidence(ell, h, r)
            c = max(0, r-ell+h0)
            expected = r-c
            D = smith_normal_form(M, domain=S.ZZ)
            diagonal = [abs(int(D[j,j])) for j in range(min(M.shape)) if D[j,j]]
            check(diagonal == [1]*expected, 'integer_smith_incidence', (ell,h,r))
            for a in range(1,c+1):
                v = S.Matrix([int(j in range(a,ell+1,h0)) for j in range(1,r+1)])
                check(M*v == S.zeros(ell,1), 'cycle_relation_integral', (ell,h,r,a))

for d in (2,3,4,6,8,9):
    for ell in range(2,7):
        for h in range(1,ell):
            h0 = gcd(ell,h)
            for r in range(1,ell+1):
                if d**r > 50000:
                    continue
                c = max(0,r-ell+h0)
                cycles = [set(range(a,ell+1,h0)) for a in range(1,c+1)]
                observed = set()
                for v in product(range(d),repeat=r):
                    sums = [0]*ell
                    for j,a in enumerate(v,1):
                        sums[j%ell] += a
                        sums[(j-h)%ell] -= a
                    if all(z%d == 0 for z in sums):
                        observed.add(v)
                expected = set(tuple(sum(a for a,E in zip(coeff,cycles) if j in E)%d
                                     for j in range(1,r+1))
                               for coeff in product(range(d),repeat=c))
                check(observed == expected, 'exact_modular_cycle_kernel', (d,ell,h,r))

x,t,Z = S.symbols('x t Z')
for d in range(2,13):
    Y = ((x+1)/(x-2))**d
    G = S.cancel((3*Y-5)/(2*Y+7))
    check(S.cancel((7*G+5)/(3-2*G)-Y)==0, 'mobius_normal_form', d)
for s in range(1,17):
    R = lambda y: 2*(1+y)/(1-y)
    check(S.cancel(R(t**s)*R(-t**s)) == 4, 'paired_cycle_constant', s)

sources = ((x, S.Integer(1)), (x+1,x-2))
targets = ((1,-2,1,-1), (1,-2,1,2), (2,3,0,1), (1,0,1,2))
def map_polys(d, source, target):
    L1,L0=source
    a,b,c,e=target
    return S.expand(a*L1**d+b*L0**d),S.expand(c*L1**d+e*L0**d)

for d in range(2,8):
    for source in sources:
        for target in targets:
            U,V=map_polys(d,source,target)
            check(S.degree(S.gcd(U,V),x)==0,'mobius_maps_coprime')
            for q in (S.Integer(2),S.Integer(-1),S.Rational(1,2)):
                for s in range(1,4):
                    for j in (1,2):
                        f=S.Poly(U-q**j*t**s*V,x,domain=S.QQ.frac_field(t))
                        _,fac=S.factor_list(f)
                        check(len(fac)==1 and fac[0][1]==1 and fac[0][0].degree()==d,
                              'nonboundary_exact_irreducibility',(d,source,target,q,s,j))

for d in range(2,10):
    for s in range(1,11):
        g=gcd(d,s); f=d//g
        for j in range(1,5):
            const=2**(j-1)
            _,cf=S.factor_list(Z**g-const,Z)
            expected=sorted(S.degree(p,Z)*f for p,m in cf for _ in range(m))
            for L1,L0 in sources:
                P=S.Poly(S.expand(L1**d-const*t**s*L0**d),x,domain=S.QQ.frac_field(t))
                _,pf=S.factor_list(P)
                observed=sorted(p.degree() for p,m in pf for _ in range(m))
                check(observed==expected,'power_boundary_factor_degrees',(d,s,j,L1,L0))

for ell in (1,2,3,4,5,6,8):
    for d in (2,3,4):
        for s in (1,2):
            for target in targets[:2]:
                U,V=map_polys(d,sources[0],target); W=t**s*V
                factors=[]
                for a in S.divisors(ell):
                    C=S.Poly(S.cyclotomic_poly(a,Z),Z)
                    cp=S.expand(sum(coef*U**mon[0]*W**(C.degree()-mon[0]) for mon,coef in C.terms()))
                    P=S.Poly(cp,x,domain=S.QQ.frac_field(t))
                    _,fac=S.factor_list(P)
                    check(len(fac)==1 and fac[0][1]==1 and fac[0][0].degree()==d*S.totient(a),
                          'rational_norm_irreducible_cyclotomic_factor',(ell,d,s,target,a))
                    factors.append(cp)
                check(S.expand(S.prod(factors)-(U**ell-W**ell))==0,
                      'rational_norm_factorization_identity',(ell,d,s,target))

# The rational full-orbit power boundary is one binomial of degree d*ell.
for d in (2,3,4):
    for ell in (2,3):
        for s in (1,2):
            for c0 in (1,2):
                g0=gcd(d,s); f=d//g0; g=ell*g0
                _,cf=S.factor_list(Z**g-c0**ell,Z)
                expected=sorted(S.degree(p,Z)*f for p,m in cf for _ in range(m))
                _,pf=S.factor_list(S.Poly(x**(d*ell)-c0**ell*t**(s*ell),x,domain=S.QQ.frac_field(t)))
                observed=sorted(p.degree() for p,m in pf for _ in range(m))
                check(observed==expected,'rational_norm_boundary_factor_degrees',(d,ell,s,c0))

def perm_pair(d,u,v):
    return tuple(j*d+(u*r+v[j])%d for j in range(len(v)) for r in range(d))
def compose(p,q):
    return tuple(p[q[j]] for j in range(len(p)))
paired={perm_pair(4,u,(v,w)) for u in (1,3) for v,w in product(range(4),repeat=2) if (v+w)%2==0}
check(len(paired)==16,'paired_quartic_arithmetic_order')
for p in paired:
    for q in paired:
        check(compose(p,q) in paired,'paired_quartic_permutation_closure')
geo={perm_pair(4,1,(v,-v)) for v in range(4)}
check(len(geo)==4 and geo<=paired,'paired_quartic_geometric_kernel')

# d=4, q=2, a=1. Constants Q(i,2^(1/4)), with automorphisms
# i -> i^u and xi -> i^c xi; all eight (u,c) occur.
for s in (1,2,4):
    g=gcd(4,s); f=4//g
    group={perm_pair(4,u,tuple((w+j*c)%4 for j in range(3)))
           for u in (1,3) for c in range(4) for w in range(4) if w%g==0}
    check(len(group)==8*f,'boundary_arithmetic_order',s)
    for p in group:
        for q in group:
            check(compose(p,q) in group,'boundary_permutation_closure',s)

result={
    'status':'PASS','checks':dict(checks),'total_checks':sum(checks.values()),
    'runtime_seconds':round(time.monotonic()-started,3),
    'proof':'cyclic_zero_shape_chapter.tex',
    'proof_sha256':hashlib.sha256((BASE/'cyclic_zero_shape_chapter.tex').read_bytes()).hexdigest(),
    'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'qualification':'Exact finite checks; the companion proof establishes all unbounded parameter ranges.'
}
(BASE/'cyclic_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
