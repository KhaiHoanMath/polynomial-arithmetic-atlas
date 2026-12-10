#!/usr/bin/env python3
"""Exact specialization certificates for Gould--Hopper folded degrees9..64.

Only the Python standard library is used. The uniform tail is proved by
Dusart's theorem in the accompanying text; this checks its finite complement.
"""
from pathlib import Path
from math import factorial, isqrt
import json

if not __debug__:
    raise RuntimeError('Run without Python optimization (-O).')

DATA = json.loads(Path(__file__).with_name('gh64_specialization_certificates.json').read_text())


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))


def valuation(a, p):
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def core(m, d, r):
    n = m*d+r
    return [factorial(n)//(factorial(m-i)*factorial(d*i+r)) for i in range(m+1)]


def trim(a):
    a = list(a)
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a


def mul(a,b,p):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]=(z[i+j]+x*y)%p
    return trim(z)


def sub(a,b,p):
    z=[0]*max(len(a),len(b))
    for i,x in enumerate(a):z[i]+=x
    for i,x in enumerate(b):z[i]-=x
    return trim([x%p for x in z])


def remainder(a,b,p):
    a=trim([x%p for x in a]);b=trim([x%p for x in b])
    assert b!=[0]
    inv=pow(b[-1],-1,p)
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b);c=a[-1]*inv%p
        for i,x in enumerate(b):a[k+i]=(a[k+i]-c*x)%p
        a=trim(a)
    return a


def gcd_poly(a,b,p):
    while b!=[0]:a,b=b,remainder(a,b,p)
    inv=pow(a[-1],-1,p)
    return [(x*inv)%p for x in a]


def sieve(n):
    flags=bytearray(b'\1')*(n+1);flags[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if flags[p]:flags[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    return [p for p,b in enumerate(flags) if b]


PRIMES=sieve(90000)
PRIME_SET=set(PRIMES)


def factorial_valuation(n,p):
    v=0
    while n:
        n//=p;v+=n
    return v


def coefficient_valuations(m,d,r,p):
    v=factorial_valuation(m*d+r,p)
    return [v-factorial_valuation(m-i,p)-factorial_valuation(d*i+r,p)
            for i in range(m+1)]


def prime_interval_bridge():
    count=0
    for p,q in zip(PRIMES,PRIMES[1:]):
        if 1361<=p<=89693:
            assert 64*q<=65*p
            count+=1
    assert count==8471 and PRIMES[-1]>89693
    # Dusart supplies (x,x*(1+1/log(x)^3)] for x>=89693.
    # Since e<3 and 3^4<89693, log(89693)^3>64.
    assert 3**4<89693
    print('PASS: all 8,471 prime-gap inequalities for x>=1361.')


def complete_gap_set():
    from bisect import bisect_right
    gaps=set();pairs=0
    # When (m-1)d>=1361, the analytic/sieved prime lemma already
    # gives a terminal prime for every residue r. Enumerate the rest.
    for m in range(9,65):
        for d in range(2,1360//(m-1)+1):
            for r in range(d):
                n=m*d+r
                q=PRIMES[bisect_right(PRIMES,n-d)]
                if q>n:gaps.add((m,d,r))
                pairs+=1
    assert pairs==108786 and len(gaps)==696
    assert max(d for m,d,r in gaps)==33
    assert max(m*d+r for m,d,r in gaps)==1360
    print('PASS: all 108,786 bounded pairs; exactly 696 terminal-prime gaps.')
    return gaps


def verify_cluster_ledger(expected):
    from math import gcd
    seen=set();largest_prime=largest_complement=0
    for row in DATA['cluster_certificates']:
        m,d,r=row['m'],row['d'],row['r'];key=m,d,r
        assert key in expected and key not in seen
        assert len(row['vectors'])==1
        p,k,b=row['vectors'][0]
        n=m*d+r
        assert p in PRIME_SET and p>max(m,d) and 2*p>n and p<=n
        assert 1<=k<m and gcd(k,d)==1
        assert coefficient_valuations(m,d,r,p)==[1]*k+[0]*(m+1-k)
        aa=core(m,d,r)
        assert len(b)==m+1-k and b[0] and b[-1]==1
        assert all(0<=x<p for x in b)
        assert [x%p for x in aa]==[0]*k+b
        derivative=[i*b[i]%p for i in range(1,len(b))]
        assert gcd_poly(b,derivative,p)==[1]
        largest_prime=max(largest_prime,p)
        largest_complement=max(largest_complement,len(b)-1)
        seen.add(key)
    assert seen==expected
    assert largest_prime==1319 and largest_complement==9
    print('PASS: all 696 coprime-width clusters, exact coefficients and separability.')
    print('Largest certificate prime: 1319; largest complementary degree: 9.')


if __name__=='__main__':
    prime_interval_bridge()
    gaps=complete_gap_set()
    verify_cluster_ledger(gaps)
    print('All folded-degree-9-through-64 specialization certificates passed exactly.')


