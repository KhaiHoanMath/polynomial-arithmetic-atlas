#!/usr/bin/env python3
"""Exact standard-library replay for the positive integer Laguerre band 0..1806.

The unbounded reductions are proved in laguerre_repaired_proof.md, using precisely
LS2011 Theorems 1,2; LS2005 Theorem1(a); Lehmer1964 TableA (41-smooth pairs).
This verifier regenerates every finite candidate list. It does not call FLINT,
Sage, SymPy, a polynomial factorization oracle, or a probabilistic primality test.

Run: python verify_laguerre_classification.py
Required data: higher_prime_witnesses.json, higher_local_certificates.json.
A prime witness is checked by exhaustive trial division by sieved primes.
"""
from pathlib import Path
from math import gcd,isqrt
from functools import lru_cache
import json,time

ROOT=Path(__file__).resolve().parent
SMALL=(2,3,5,7,11,13,17,19,23,29,31,37,41)
BOUND=63927525376


def require(condition,message):
    if not condition:
        raise ValueError(message)


def sieve(limit):
    marks=bytearray(b'\x01')*(limit+1)
    marks[:2]=b'\x00\x00'
    for p in range(2,isqrt(limit)+1):
        if marks[p]:
            start=p*p
            marks[start:limit+1:p]=b'\x00'*(((limit-start)//p)+1)
    return [p for p in range(2,limit+1) if marks[p]]

TRIAL_PRIMES=sieve(isqrt(BOUND+1806)+1)


@lru_cache(maxsize=None)
def is_prime(p):
    if not isinstance(p,int) or p<2 or p>BOUND+1806:
        return False
    for q in TRIAL_PRIMES:
        if q*q>p:
            return True
        if p%q==0:
            return False
    return True


@lru_cache(maxsize=200000)
def prime_divisors(n):
    require(1<=n<=BOUND+1806,('trial-division range',n))
    result=[]
    for p in TRIAL_PRIMES:
        if p*p>n:
            break
        if n%p==0:
            result.append(p)
            while n%p==0:
                n//=p
    if n>1:
        result.append(n)
    return tuple(result)


def vp(n,p):
    require(n>0,('positive valuation argument',n,p))
    out=0
    while n%p==0:
        n//=p
        out+=1
    return out


def floorlog(n,p):
    out=0
    while p**(out+1)<=n:
        out+=1
    return out


def generate_smooth():
    result=set()
    def descend(i,n):
        if i==len(SMALL):
            result.add(n)
            return
        p=SMALL[i]
        while n<=BOUND:
            descend(i+1,n)
            n*=p
    descend(0,1)
    require(len(result)==2026471,'smooth-number count')
    twins=sorted(n for n in result if n>=2 and n-1 in result)
    require(len(twins)==869 and twins[-1]==BOUND,'Lehmer-pair regeneration')
    six=sorted(n for n in twins if n>=6 and all(n-i in result for i in range(6)))
    require(six==list(range(6,43))+[290],('six-block list',six))
    seven=sorted(n for n in twins if n>=7 and all(n-i in result for i in range(7)))
    require(seven==list(range(7,43)),('seven-block list',seven))
    byk={k:[n for n in twins if n>=2*k and all(n-i in result for i in range(k))]
         for k in range(2,7)}
    require({k:len(v) for k,v in byk.items()}=={2:867,3:138,4:64,5:42,6:32},'degree candidate counts')
    return byk


def residues_allow(n,a,k,p):
    require(2*k<p and a<=p*p-p,('residue lemma hypotheses',n,a,k,p))
    l=n%p
    j0=(-a)%p or p
    if j0>l:
        return k<=l
    return k<=l-j0 or j0<=k<=l


def local_possible_degrees(n,a,k,p):
    require(p in SMALL,'local prime')
    truncated=p>=k+2
    if truncated:
        J=min(n,149)
    else:
        require(n<=1000,'full Newton polygon range')
        J=n
    hull=[(0,0)]
    binv=prodv=0
    for j in range(1,J+1):
        binv+=vp(n-j+1,p)-vp(j,p)
        prodv+=vp(a+j,p)
        point=(j,binv-prodv)
        while len(hull)>=2:
            A,B=hull[-2:]
            if (B[0]-A[0])*(point[1]-B[1]) <= (B[1]-A[1])*(point[0]-B[0]):
                hull.pop()
            else:
                break
        hull.append(point)
    l=n%p
    j0=(-a)%p or p
    units=l-j0 if j0<=l else l
    possible=set(range(min(units,k)+1))
    for A,B in zip(hull,hull[1:]):
        width=B[0]-A[0]
        height=A[1]-B[1]
        if height>0 and height*k>=width:
            denominator=width//gcd(width,height)
            possible={x+y for x in possible
                      for y in range(0,min(width,k)+1,denominator) if x+y<=k}
    return possible


def verify_small_factor_degrees(byk):
    witnesses=json.loads(ROOT.joinpath('higher_prime_witnesses.json').read_text())['prime_witnesses']
    raw_local=json.loads(ROOT.joinpath('higher_local_certificates.json').read_text())['certificates']
    local={(c['n'],c['a'],c['k']):c['p'] for c in raw_local}
    require(len(local)==len(raw_local)==21103,'unique local certificates')
    require(len(witnesses)==2007108,'prime witness coverage length')
    visited=set()
    i=0
    zero_counts={k:0 for k in range(2,7)}
    for k,ns in byk.items():
        for n in ns:
            for a in range(51,1807):
                p=witnesses[i]
                i+=1
                if p:
                    require(is_prime(p),('prime witness is composite',n,a,k,p))
                    require(any((n+a-j)%p==0 for j in range(k)),('prime divisibility',n,a,k,p))
                    require(not residues_allow(n,a,k,p),('prime residue exclusion',n,a,k,p))
                else:
                    key=(n,a,k)
                    require(key in local,('missing local certificate',key))
                    p=local[key]
                    require(k not in local_possible_degrees(n,a,k,p),('Newton polygon exclusion',key,p))
                    visited.add(key)
                    zero_counts[k]+=1
    require(i==len(witnesses),'exact prime-witness coverage')
    require(visited==set(local),'exact local-certificate coverage')
    require(zero_counts=={2:19860,3:1137,4:106,5:0,6:0},('local counts',zero_counts))
    return {'triples':i,'prime_exclusions':i-len(visited),'local_exclusions':len(visited),'local_by_degree':zero_counts,'distinct_prime_witnesses':is_prime.cache_info().currsize}


def verify_large_degree_bridge():
    # Largest prime divisor of every integer at most2550, by exact sieve.
    gpf=[1]*2551
    for p in sieve(2550):
        for n in range(p,2551,p):
            gpf[n]=p
    count=0
    margin=None
    for k in range(22,362):
        # Also check the exact strict inequality needed to invoke LS2005.
        require(262*(k+24)>279*k,('LS2005 threshold',k))
        for M in range(7*k+1,2*k+1829):
            P=max(gpf[M-k+1:M+1])
            require(P>2*k+21,('shifted bridge',k,M,P))
            margin=P-(2*k+21) if margin is None else min(margin,P-(2*k+21))
            count+=1
    require(count==295970 and margin==86,('bridge counts',count,margin))
    return {'blocks':count,'minimum_margin':margin}


def necessary_integer_root_condition(n,a,p):
    # All possible odd-prime witnesses occur by coefficient index12.
    binv=prodv=0
    for j in range(1,min(n,12)+1):
        binv+=vp(n-j+1,p)-vp(j,p)
        prodv+=vp(a+j,p)
        if prodv-binv>=j:
            return True
    return False


def evaluate_monic_laguerre(n,a,x,modulus):
    previous=1
    current=(x-a-1)%modulus
    for r in range(1,n):
        previous,current=current,((x-2*r-a-1)*current-r*(r+a)*previous)%modulus
    return current


def verify_linear_factors():
    pairs=[]
    tested=0
    max_initial_n=0
    for a in range(51,1807):
        allowed=[]
        for p in SMALL[2:]:
            last=3 if p==5 else 2 if p in (7,11) else 1
            exponent=max(vp(a+j,p)-j for j in range(1,last+1))
            if exponent>0:
                allowed.append((p,exponent))
        odd_parts=[1]
        for p,e in allowed:
            odd_parts=[x*p**u for x in odd_parts for u in range(e+1)]
        for i in range(floorlog(a,2)+1):
            for j in range(floorlog(a,3)+1):
                for odd in odd_parts:
                    n=2**i*3**j*odd
                    if n<4:
                        continue
                    tested+=1
                    max_initial_n=max(max_initial_n,n)
                    primes=set(prime_divisors(n))|set(prime_divisors(n+a))
                    if all(necessary_integer_root_condition(n,a,p) for p in primes if p>=3):
                        pairs.append((n,a))
    pairs.sort()
    require(tested==123203 and len(pairs)==475,('linear pair counts',tested,len(pairs)))
    require(max(n for n,a in pairs)==15360,'linear first-stage maximum n')
    root_tests=nonzero=0
    final_pairs=0
    max_final_n=0
    modulus=1000000007
    for n,a in pairs:
        radical=1
        for p in set(prime_divisors(n))|set(prime_divisors(n+a)):
            radical*=p
        kept=False
        for x in range(radical,4*n+2*a,radical):
            root_tests+=1
            d1=gcd(pow(x,n-1,n-1),n-1)
            d2=gcd(pow(x,n-1,n+a-1),n+a-1)
            if (x-a-1)%((n-1)//d1) or (x+a-1)%((n+a-1)//d2):
                continue
            value=evaluate_monic_laguerre(n,a,x,modulus)
            require(value!=0,('nonzero exact modular evaluation',n,a,x))
            nonzero+=1
            kept=True
            max_final_n=max(max_final_n,n)
        final_pairs+=int(kept)
    require((root_tests,nonzero,final_pairs,max_final_n)==(102792,311,115,1024),
            ('integer root final counts',root_tests,nonzero,final_pairs,max_final_n))
    # Direct irreducibility certificates for the exceptional cubic factors.
    require(all((x**3-30*x*x+252*x-504)%5 for x in range(5)),'first exceptional cubic mod5')
    require(all((x**3-78*x*x+1872*x-14040)%7 for x in range(7)),'second exceptional cubic mod7')
    return {'initial_pairs':tested,'max_initial_n':max_initial_n,'retained_pairs':len(pairs),'integer_candidates':root_tests,'nonzero_evaluations':nonzero,'modulus':modulus}


def main():
    start=time.monotonic()
    report={'status':'PASS','external_inputs':['LS2011 Theorem1 (a<=50)','LS2011 Theorem2 (a<=5k, k>=2)','LS2005 Theorem1(a)','Lehmer1964 TableA (41-smooth pair bound)']}
    byk=generate_smooth()
    report['smooth_numbers']={'count':2026471,'consecutive_pairs':869,'max_endpoint':BOUND,'six_block_endpoints':list(range(6,43))+[290],'degree_counts':{k:len(v) for k,v in byk.items()}}
    print('Smooth-number candidate lists regenerated.',flush=True)
    report['linear']=verify_linear_factors()
    print('Linear factors excluded for the complete finite candidate set.',flush=True)
    report['small_degrees']=verify_small_factor_degrees(byk)
    print('All2,007,108 degree2..6 triples excluded.',flush=True)
    report['large_degree_bridge']=verify_large_degree_bridge()
    report['elapsed_seconds']=round(time.monotonic()-start,3)
    ROOT.joinpath('verification_report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':
    main()
