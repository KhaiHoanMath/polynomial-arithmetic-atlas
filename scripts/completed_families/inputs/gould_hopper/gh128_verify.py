#!/usr/bin/env python3
"""Exact proof certificates for Gould--Hopper folded degrees65 through128.

Checks the complete finite parameter range and every recorded factorization.
No polynomial factorization or Galois-group routine is called. python-flint
is used only for exact arithmetic, modular powering and polynomial gcds.
"""
from pathlib import Path
from bisect import bisect_right
from math import gcd,isqrt
from collections import Counter
from hashlib import sha256
import json
from flint import nmod_poly

if not __debug__:
    raise RuntimeError('Run without Python optimization (-O).')

ROOT=Path(__file__).parent
RAW=(ROOT/'gh128_certificates.json').read_bytes()
DATA=json.loads(RAW)


def sieve(n):
    a=bytearray(b'\1')*(n+1);a[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p::p]=b'\0'*((n-p*p)//p+1)
    return [p for p,b in enumerate(a) if b]


PRIMES=sieve(90000)
PSET=set(PRIMES)
FACTORIALS=[1]
for j in range(1,3326):FACTORIALS.append(FACTORIALS[-1]*j)


def next_prime(n):return PRIMES[bisect_right(PRIMES,n)]


def core(m,d,r):
    n=m*d+r
    assert n<=3325
    return [FACTORIALS[n]//(FACTORIALS[m-i]*FACTORIALS[d*i+r])
            for i in range(m+1)]


def factorial_valuation(n,p):
    v=0
    while n:
        n//=p;v+=n
    return v


def valuations(m,d,r,p):
    v=factorial_valuation(m*d+r,p)
    return [v-factorial_valuation(m-i,p)-factorial_valuation(d*i+r,p)
            for i in range(m+1)]


def prime_bridge():
    assert 3299 in PSET and 128*3299<=129*3274
    count=0
    for p,q in zip(PRIMES,PRIMES[1:]):
        if 3299<=p<=89693:
            assert 128*q<=129*p
            count+=1
    assert next_prime(89693)<90000
    # e<3 implies log(89693)>6, whose cube exceeds128.
    assert 3**6<89693 and 6**3>128
    print(f'PASS: {count:,} prime-gap inequalities; a prime in (x,129x/128] for x>=3274.',flush=True)


JORDAN={m:[h for h in PRIMES if m<2*h and h<=m-3]
        for m in range(65,129)}
assert all(JORDAN.values())


def three_prime_witness(m,d,r):
    n=m*d+r
    q,t=next_prime(n-2*d),next_prime(n-d)
    if q>n-d or t>n:return False
    return any(next_prime(max(n//2,(h-1)*d+r))<=h*d+r
               for h in JORDAN[m])


def finite_complement():
    seen=set();pairs=0
    for m in range(65,129):
        for d in range(2,101):
            for r in range(d):
                if not three_prime_witness(m,d,r):seen.add((m,d,r))
                pairs+=1
    expected={(row['m'],row['d'],row['r']) for row in DATA}
    assert pairs==323136
    assert len(DATA)==len(expected)==len(seen)==2526 and seen==expected
    assert max(m*d+r for m,d,r in seen)==3325
    print('PASS: all 323,136 bounded parameter pairs and exactly 2,526 exceptions.',flush=True)


def rabin(f,p):
    a=f.degree()
    assert a>=1 and int(f[a])==1
    if a==1:return
    checks={a//ell for ell in PRIMES if ell<=a and a%ell==0}
    x=nmod_poly([0,1],p);z=x
    for j in range(1,a+1):
        z=pow(z,p,f)
        if j in checks:assert (z-x).gcd(f).degree()==0
    assert z==x


def factor_certificate(a,cert):
    p=cert['p'];assert p in PSET
    f=nmod_poly([v%p for v in a],p)
    product=nmod_poly([1],p);degrees=[]
    for coefficients in cert['factors']:
        assert len(coefficients)>=2 and coefficients[-1]==1
        assert all(isinstance(v,int) and 0<=v<p for v in coefficients)
        h=nmod_poly(coefficients,p);rabin(h,p)
        product*=h;degrees.append(h.degree())
    assert product==f and f.gcd(f.derivative()).degree()==0
    return degrees


def check_ledger():
    stats=Counter();largest=0
    for index,row in enumerate(DATA,1):
        m,d,r=(row[k] for k in ('m','d','r'));n=m*d+r
        assert 65<=m<=128 and 2<=d<=100 and 0<=r<d
        a=core(m,d,r);cache={}
        def cluster(pair,require_separable=False):
            p,k=pair
            assert p in PSET and p>max(m,d) and 2*p>n and p<=n
            assert 1<=k<m
            if (p,k) not in cache:
                assert valuations(m,d,r,p)==[1]*k+[0]*(m+1-k)
                h=nmod_poly([v%p for v in a[k:]],p)
                assert int(h[0])!=0 and int(h[m-k])==1
                cache[p,k]=h.gcd(h.derivative()).degree()==0
            if require_separable:assert cache[p,k]
            return k
        t=row['terminal'];irred=False
        if t is not None:
            assert t in PSET and n-d<t<=n and t>max(m,d)
            assert valuations(m,d,r,t)==[1]*m+[0]
            assert row['irreducibility_cluster'] is None
            irred=True;L=None
        else:
            stats['terminal_gaps']+=1
            k=cluster(row['irreducibility_cluster'])
            assert 2*k>m
            L=m-k;stats['L'+str(L)]+=1
        jor=False
        if row['jordan_cluster'] is not None:
            h=cluster(row['jordan_cluster'])
            assert h in PSET and m<2*h and h<=m-3
            jor=True
        else:stats['modular_jordan']+=1
        for cert in row['modular']:
            assert cert['p']>n
            degrees=factor_certificate(a,cert)
            assert sum(degrees)==m
            if t is None and min(degrees)>L:irred=True
            if any(h in PSET and m<2*h and h<=m-3 for h in degrees):jor=True
            stats['factorizations']+=1;stats['factors']+=len(degrees)
            largest=max(largest,cert['p'])
        assert irred and jor
        k=cluster(row['odd_cluster'],True)
        assert k%2==0
        widths=[cluster(pair,True) for pair in row['kummer_clusters']]
        assert len(widths)==1
        common=gcd(d,m) if t is not None else d
        for k in widths:common=gcd(common,k)
        assert common==1
        if index%500==0:print(f'Verified {index:,}/{len(DATA):,} exceptional pairs.',flush=True)
    assert stats['terminal_gaps']==1360 and stats['modular_jordan']==73
    assert stats['factorizations']==1426 and largest==3323
    assert [stats['L'+str(j)] for j in range(1,6)]==[1160,149,33,14,4]
    print(f"PASS: {stats['factorizations']:,} complete factorizations; {stats['factors']:,} irreducible factors certified by Rabin.",flush=True)
    print('PASS: all core irreducibility, Jordan cycles, odd inertia and specialized Kummer conditions.',flush=True)
    print('Largest modular prime: 3323. Certificate SHA-256:',sha256(RAW).hexdigest(),flush=True)


if __name__=='__main__':
    prime_bridge();finite_complement();check_ledger()
    print('All folded-degree-65-through-128 certificates passed exactly.',flush=True)
