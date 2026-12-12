"""Generate exact finite group witnesses for nine endpoint Hahn shapes.

The infinite proof is in arithmetic_hahn_full_groups.md. This generator
uses python-flint only to discover finite-field factorizations; the replay
program independently checks products, irreducibility and cycle types.
"""
from __future__ import annotations
from math import comb, prod
from pathlib import Path
import json
from flint import nmod_poly

ROOT=Path(__file__).resolve().parents[1]

def primes_upto(n):
    sieve=bytearray(b'\x01')*(n+1)
    sieve[:2]=b'\x00\x00'
    for p in range(2,int(n**0.5)+1):
        if sieve[p]:
            sieve[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if sieve[p]]

PRIMES=primes_upto(20000)

def central_numerator(a,delta,n):
    s=(a-delta)//2
    return sum((-1)**i*comb(a,delta+2*i)
        *prod(n-delta-2*v for v in range(i))
        *prod(n+delta+2*i+2+2*v for v in range(s-i))
        for i in range(s+1))

def good_prime(a,n):
    u=central_numerator(a,0,n)*central_numerator(a,1,n)
    for p in PRIMES:
        if p>n-3: break
        if p>=5 and p>a and 3*p>2*n+a and p*p>2*n+a and u%p:
            return p
    return None

def hahn_mod(n,a,N,p):
    """Monic Q_n(X;a,0,N) modulo p, with n<=N<p and p>2n+a."""
    assert n<=N<p and p>2*n+a
    c=prod((a+h)*(-N+h-1) for h in range(1,n+1))%p
    out=[0]*(n+1)
    fall=[1]
    for j in range(n+1):
        for i,v in enumerate(fall): out[i]=(out[i]+c*v)%p
        if j<n:
            c=c*(n-j)*(n+a+1+j)*pow((j+1)*(a+j+1)*(-N+j),-1,p)%p
            new=[0]*(len(fall)+1)
            for i,v in enumerate(fall):
                new[i]=(new[i]-j*v)%p
                new[i+1]=(new[i+1]+v)%p
            fall=new
    inv=pow(out[-1],-1,p)
    return [v*inv%p for v in out]

def has_transposition(degrees):
    return degrees.count(2)==1 and all(d==2 or d%2 for d in degrees)

def main():
    wild=[]; small=[]
    for a in range(1,10):
        for n in range(2,1024):
            p=good_prime(a,n)
            if p is not None: wild.append(dict(a=a,n=n,p=p))
            else: small.append((a,n))
    records=[]
    for a,n in small:
        if n==2:
            records.append(dict(a=a,n=n,reason='transitive degree two',witnesses=[]))
            continue
        need={'transposition'}
        if n>=4: need.add('n_minus_one_cycle')
        witnesses=[]
        for p in PRIMES:
            if p<=2*n+a: continue
            for N in range(n,min(p,n+80)):
                f=hahn_mod(n,a,N,p)
                lc,factors=nmod_poly(f,p).factor()
                if any(e!=1 for fac,e in factors): continue
                degrees=sorted(fac.degree() for fac,e in factors)
                supplied=set()
                if has_transposition(degrees): supplied.add('transposition')
                if degrees==[1,n-1]: supplied.add('n_minus_one_cycle')
                if not (supplied&need): continue
                witnesses.append(dict(p=p,N=N,monic=f,
                    factors=[list(map(int,fac.coeffs())) for fac,e in factors],
                    degrees=degrees,supplies=sorted(supplied&need)))
                need-=supplied
                if not need: break
            if not need: break
        if need: raise RuntimeError((a,n,need))
        records.append(dict(a=a,n=n,reason='modular cycles',witnesses=witnesses))
        print('certified',a,n,[w['degrees'] for w in witnesses],flush=True)
    result=dict(cutoff=1024,shapes=list(range(1,10)),
        wild_prime_witnesses=wild,small_cases=records,
        summary=dict(wild_pairs=len(wild),small_pairs=len(small),
            max_small_degree=max(n for a,n in small),
            modular_factorizations=sum(len(r['witnesses']) for r in records)))
    path=ROOT/'computations/arithmetic_hahn_certificates.json'
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['summary']))

if __name__=='__main__': main()
