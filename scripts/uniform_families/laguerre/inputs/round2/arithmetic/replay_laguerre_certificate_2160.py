#!/usr/bin/env python3
"""Independent replay of certificate2160_full (standard library only).

Unlike the generator, this checker uses Legendre factorial valuations, verifies
supporting lines directly instead of constructing convex hulls, and evaluates
Laguerre polynomials by a closed Lucas/binomial formula instead of recurrence.
It independently regenerates all finite candidate sets and all interval cuts.
"""
from pathlib import Path
from itertools import product
from functools import lru_cache
import json
import math
import subprocess
import sys
import time

HERE=Path(__file__).resolve().parent
DATA=HERE/'certificate2160_full'
A=2160
PRIMES=(2,3,5,7,11,13,17,19,23,29,31,37,41,43)
SMOOTH_BOUND=421138799640


def read(name):
    return json.loads((DATA/(name+'.json')).read_text())


@lru_cache(None)
def is_prime(n):
    return n>=2 and all(n%d for d in range(2,math.isqrt(n)+1))


def vf(n,p):
    """Legendre valuation of n!, not a coefficient recurrence."""
    total=0
    while n:
        n//=p
        total+=n
    return total


def v(n,p):
    assert n>0
    answer=0
    while n%p==0:
        answer+=1
        n//=p
    return answer


def coefficient_value(n,a,r,p):
    return vf(n,p)-vf(r,p)-vf(n-r,p)+vf(n+a,p)-vf(n+a-r,p)


def excess(n,a,j,p):
    return vf(a+j,p)-vf(a,p)-vf(n,p)+vf(j,p)+vf(n-j,p)


@lru_cache(None)
def window(p,k):
    assert p>=2*k+1
    # Verify both the final allowed value and the first impossible value.
    candidates=[t for t in range(0,32) if p**t<=A+2*k*t]
    assert candidates and candidates==list(range(max(candidates)+1))
    V=max(candidates)
    assert p**(V+1)>A+2*k*(V+1)
    assert p**32>A+64*k
    return 2*k*V-1


def check_short(n,a,k,p):
    assert is_prime(p) and p>=2*k+1
    assert any((n-i)%p==0 or (n+a-i)%p==0 for i in range(k))
    assert all(k*excess(n,a,j,p)<j
               for j in range(1,min(n,window(p,k))+1)),(n,a,k,p)


def check_polygon(n,a,k,p,points):
    assert is_prime(p)
    assert points[0]==[0,0] and points[-1][0]==n
    possible=1  # bit i is set if degree i can be obtained
    last=None
    for (x,y),(u,w) in zip(points,points[1:]):
        width,height=u-x,w-y
        assert width>0 and height>=0
        if last:
            old_width,old_height=last
            assert old_height*width<height*old_width
        last=(width,height)
        assert y==coefficient_value(n,a,x,p)
        assert w==coefficient_value(n,a,u,p)
        for r in range(x,u+1):
            actual=coefficient_value(n,a,r,p)
            assert (actual-y)*width>=height*(r-x)
        step=width//math.gcd(width,height)
        new=0
        for shift in range(0,min(width,k)+1,step):
            new |= possible<<shift
        possible=new & ((1<<(k+1))-1)
    assert not (possible>>k)&1,(n,a,k,p,points)


def norm_radical(n):
    answer=1
    d=2
    while d*d<=n:
        if n%d==0:
            answer*=d
            while n%d==0:
                n//=d
        d+=1
    return answer*n


def closed_value_mod(n,a,x,p):
    """Closed coefficient formula, reduced using Lucas's theorem.

    The coefficient indexed by r is (-1)^r binom(n,r)(n+a)_r.
    The falling product vanishes mod p for r>(n+a) mod p.  For the
    remaining r<p, Lucas reduces binom(n,r) to binom(n mod p,r).
    """
    b,c=n%p,(n+a)%p
    falling=1
    value=0
    for r in range(min(b,c)+1):
        if r:
            falling=falling*(c-r+1)%p
        value += (-1)**r*math.comb(b,r)*falling*pow(x,n-r,p)
    return value%p


def exact_value_small(n,a,x):
    return sum((-1)**r*math.comb(n,r)*
               math.prod(range(n+a-r+1,n+a+1))*x**(n-r)
               for r in range(n+1))


def main():
    started=time.monotonic()
    # Independently rederive the smooth bound by solving every Pell equation.
    # No historical exhaustive-table value is assumed by this subprocess.
    pell=json.loads(subprocess.check_output(
        [sys.executable,str(HERE/'lehmer_pell_replay_43.py'),'--method','residual',
         '--verify',str(HERE/'pell43_certificate')],text=True))
    assert pell['pell_equations']==16383
    assert pell['consecutive_pair_count']==1153
    assert pell['largest_endpoint']==SMOOTH_BOUND
    assert pell['every_stored_pair_and_witness_verified']
    # Independently test smoothness of every member of each proposed block,
    # rather than using consecutive membership in the endpoint set.
    ends=json.loads((HERE/'pell43_certificate'/'pell_pairs.json').read_text())
    def is_smooth(n):
        for p in PRIMES:
            while n%p==0:
                n//=p
        return n==1
    runs={k:[n for n in ends if n>=2*k
             and all(is_smooth(n-j) for j in range(k))]
          for k in range(2,24)}
    assert {str(k):r for k,r in runs.items()}==read('smooth_runs')

    nonlinear=set()
    for k,ns in runs.items():
        for n in ns:
            for a in range(A+1):
                valid=True
                for p in PRIMES:
                    if p<max(13,2*k+1) or all((n-i)%p for i in range(k)):
                        continue
                    l=n%p
                    j0=next(j for j in range(1,p+1) if (a+j)%p==0)
                    if (v(n-l,p)!=1 or v(a+j0,p)!=2
                        or not (l<j0<=k<=j0+l)):
                        valid=False
                        break
                if valid:
                    nonlinear.add((n,a,k))
    assert nonlinear==set(map(tuple,read('nonlinear_candidates')))
    nonlinear_seen=set()
    for n,a,k,p in read('nonlinear_short'):
        assert (n,a,k) not in nonlinear_seen
        nonlinear_seen.add((n,a,k))
        check_short(n,a,k,p)
    for n,a,k,p,points in read('nonlinear_full'):
        assert (n,a,k) not in nonlinear_seen
        nonlinear_seen.add((n,a,k))
        check_polygon(n,a,k,p,points)
    assert nonlinear_seen==nonlinear

    linear=set()
    for a in range(1,A+1):
        choices=[]
        for p in PRIMES:
            exponents=[0]
            if p>=13:
                if (a+1)%(p*p)==0:
                    exponents.append(1)
            else:
                u=1
                while p**u<=a:
                    if p==2 or any(vf(a+j,p)-vf(a,p)-max(0,u-v(j,p))>=j
                                   for j in range(1,window(p,1)+1)):
                        exponents.append(u)
                    u+=1
            choices.append([p**u for u in exponents])
        for factors in product(*choices):
            n=math.prod(factors)
            if n>=2:
                linear.add((n,a))
    assert linear==set(map(tuple,read('linear_candidates')))
    linear_seen=set()
    for n,a,p in read('linear_short'):
        assert (n,a) not in linear_seen
        linear_seen.add((n,a))
        check_short(n,a,1,p)
    for n,a,p,points in read('linear_full'):
        assert (n,a) not in linear_seen
        linear_seen.add((n,a))
        check_polygon(n,a,1,p,points)

    true_roots=set(map(tuple,read('true_roots')))
    expected={(2,m*m-2,m*(m+s)) for m in range(2,47) for s in [-1,1]}
    expected|={(4,5,6),(4,23,30)}
    assert true_roots==expected
    for n,a,x in true_roots:
        assert exact_value_small(n,a,x)==0
    for n,a,radical,bound,candidates,witnesses in read('root_certificates'):
        assert (n,a) not in linear_seen
        linear_seen.add((n,a))
        assert radical==norm_radical(n*(n+a))
        assert bound==4*(n+a+1)
        computed=[x for x in range(radical,bound,radical)
                  if all(pow(x,n-1,m)*(x-n*(n+a))%m==0
                         for m in [n-1,n+a-1] if m>1)]
        assert candidates==computed
        checked=set()
        for x,p,value in witnesses:
            assert x not in checked and x in candidates
            checked.add(x)
            assert is_prime(p)
            assert 0<value<p and closed_value_mod(n,a,x,p)==value
        checked.update(x for nn,aa,x in true_roots if (nn,aa)==(n,a))
        assert checked==set(candidates)
    assert linear_seen==linear

    # Different proof of the finite prime inequalities: find a prime whose
    # multiple belongs to the interval, instead of factoring interval entries.
    kmax=(A-1)//5
    maxT=max(max(2*k+13,541*k//262) for k in range(24,kmax+1))
    primes=[p for p in range(2,A+maxT+1) if is_prime(p)]
    interval_count=0
    for k in range(24,kmax+1):
        T=max(2*k+13,541*k//262)
        qs=[q for q in reversed(primes) if q>T-2]
        for s in range(6*k+2,A+T-k+1):
            assert any((s+q-1)//q*q<=s+k-1 for q in qs),(k,s)
            interval_count+=1
    assert interval_count==423694
    print(json.dumps({'all_certificates_verified':True,
                      'pell_equations_verified':pell['pell_equations'],
                      'nonlinear_triples':len(nonlinear),
                      'linear_pairs':len(linear),
                      'true_roots':len(true_roots),
                      'large_degree_intervals':interval_count,
                      'seconds':round(time.monotonic()-started,3)},indent=2))


if __name__=='__main__':
    main()
