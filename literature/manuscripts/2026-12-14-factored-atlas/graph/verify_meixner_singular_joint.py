#!/usr/bin/env python3
"""Exact diagnostics for the singular Meixner joint-field theorem.

The infinite claims are proved in the accompanying TeX.  This program checks
the factor identity, independently enumerates the conductor relation space,
checks quadratic Gauss sums in cyclotomic quotient rings, and compares the
predicted fixed-root orbits with exact rational factorization.  No floating
point roots or numerical Galois-group guesses are used.
"""
from pathlib import Path
from itertools import product
from math import prod, factorial, gcd
import json
import sympy as S

HERE=Path(__file__).resolve().parent
Y,p,X=S.symbols('Y p X')

def Q(n,a):
    return S.Poly(sum(S.binomial(n,r)*S.ff(Y,r)*S.rf(a+r,n-r)*p**(n-r)
                      for r in range(n+1)),Y,p).as_expr()

def primes(M):
    return list(S.primerange(1,M+1))

def fundamental(h):
    return h if h%4==1 else 4*h

def rank_closed(M,d,N):
    if d%2:
        return 0
    eligible=[q for q in primes(M) if q>2 and N%q==0]
    v2=0
    z=N
    while z%2==0:
        z//=2;v2+=1
    if v2==1:
        return len(eligible)-int(any(q%4==3 for q in eligible))
    if v2==2:
        return len(eligible)
    return len(eligible)+int(M>=2)

def relations(M,d,N):
    ps=primes(M)
    if d%2:
        return [((),1)]
    out=[]
    for bits in product((0,1),repeat=len(ps)):
        h=prod(q for q,e in zip(ps,bits) if e)
        if N%fundamental(h)==0:
            out.append((tuple(i for i,e in enumerate(bits) if e),h))
    return out

def allowed_tuples(M,d,N):
    rel=[(ix,h) for ix,h in relations(M,d,N) if h!=1]
    for u in range(1,N+1):
        if gcd(u,N)!=1:
            continue
        for v in product(range(d),repeat=len(primes(M))):
            if all((-1)**sum(v[i] for i in ix)==int(S.kronecker_symbol(fundamental(h),u))
                   for ix,h in rel):
                yield u,v

class Disjoint:
    def __init__(self,n):self.parent=list(range(n))
    def root(self,a):
        while self.parent[a]!=a:
            self.parent[a]=self.parent[self.parent[a]]
            a=self.parent[a]
        return a
    def union(self,a,b):self.parent[self.root(a)]=self.root(b)
    def sizes(self):
        d={}
        for a in range(len(self.parent)):
            r=self.root(a);d[r]=d.get(r,0)+1
        return sorted(d.values())

result={'claims':'finite exact certificates only; infinite proofs are in the TeX',
        'factor_identity':[], 'rank_checks':0, 'gauss_sum_checks':0,
        'fixed_orbits':[], 'examples':[]}

# The uncomposed polynomial identity implies every power/affine substitution.
for n in range(1,14):
    for j in range(n):
        s=n-j-1
        difference=S.Poly(Q(n,-j)-S.ff(Y,j+1)*Q(s,j+2).subs(Y,Y-j-1),Y,p)
        assert difference.is_zero,(n,j)
        result['factor_identity'].append([n,j,s])
print('Singular factor identity checked exactly through degree 13.',flush=True)

# Independent exhaustive enumeration of the quadratic relation space.
for M in range(0,20):
    for d in range(1,257):
        for N in (d,2*d):
            rr=relations(M,d,N)
            expected=2**rank_closed(M,d,N)
            assert len(rr)==expected,(M,d,N,len(rr),expected)
            result['rank_checks']+=1
print('Closed conductor-rank table checked against all supported squareclasses.',flush=True)

# Exact quadratic Gauss sums in Q[Z]/Phi_N, including every 2-adic boundary.
Z=S.symbols('Z')
for N in range(1,81):
    cycl=S.Poly(S.cyclotomic_poly(N,Z),Z,domain=S.QQ)
    for h in range(2,41):
        if any(e>1 for e in S.factorint(h).values()):continue
        disc=fundamental(h)
        if N%disc:continue
        tau=sum(int(S.kronecker_symbol(disc,a))*Z**(a*N//disc)
                for a in range(disc))
        tr=S.rem(S.Poly(tau,Z),cycl)
        assert S.rem(tr*tr-disc,cycl).is_zero,(N,h)
        for u in range(1,N+1):
            if gcd(u,N)!=1:continue
            acted=S.Poly(tr.as_expr().subs(Z,Z**u),Z)
            expected=int(S.kronecker_symbol(disc,u))*tr
            assert S.rem(acted-expected,cycl).is_zero,(N,h,u)
            result['gauss_sum_checks']+=1
print('Quadratic Gauss sums and cyclotomic character actions verified exactly.',flush=True)

# Full predicted constant actions, followed by independent exact factorization.
for j in range(1,7):
    for B in range(j+1):
        M=max(B,j-B)
        ps=primes(M)
        for d in (1,2,3,4,6,8,12):
            N=d if B==0 else 2*d
            actions=list(allowed_tuples(M,d,N))
            order=int(S.totient(N))*d**len(ps)//2**rank_closed(M,d,N)
            assert len(actions)==order,(j,B,d,len(actions),order)
            for a in range(-B,j-B+1):
                if a==0:continue
                val=S.factorint(abs(a))
                exponents=[val.get(q,0) for q in ps]
                orbits=Disjoint(d)
                for u,v in actions:
                    shift=sum(e*w for e,w in zip(exponents,v))
                    if a<0:shift+=(u-1)//2
                    for k in range(d):orbits.union(k,(u*k+shift)%d)
                actual=sorted(S.Poly(f,X).degree() for f,mult in S.factor_list(X**d-a)[1]
                              for unused in range(mult))
                predicted=orbits.sizes()
                assert actual==predicted,(j,B,d,a,actual,predicted)
                result['fixed_orbits'].append({'j':j,'B':B,'d':d,'a':a,'degrees':actual})
print('Every tested fixed-factor orbit matches exact Q-factorization.',flush=True)

for j,s,d,B in [(0,1,4,0),(2,0,4,0),(2,1,8,0),(3,2,6,0),
                (3,2,6,1),(4,2,8,0),(5,2,12,0)]:
    M=max(B,j-B);N=d if B==0 else 2*d
    r=rank_closed(M,d,N)
    K=int(S.totient(N))*d**len(primes(M))//2**r
    result['examples'].append({'j':j,'s':s,'d':d,'B':B,'M':M,'N':N,'r':r,
                               'constant_degree':K,'full_order':d**s*factorial(s)*K})

result['passed']=True
result['counts']={'factor_identity':len(result['factor_identity']),
                  'rank_checks':result['rank_checks'],
                  'gauss_sum_checks':result['gauss_sum_checks'],
                  'fixed_orbits':len(result['fixed_orbits'])}
(HERE/'meixner_singular_joint_certificates.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result['counts'],sort_keys=True),flush=True)
