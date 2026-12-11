#!/usr/bin/env python3
"""Exact finite certificates for all-degree integral Laguerre irreducibility.

Uses Python's standard library only. The infinite reductions, proved in the
accompanying note, depend on Laishram--Shorey (2005, 2011) and Lehmer (1964).
No symbolic factorization is used. A may be any integer between 51 and 2160;
all parameters 0 through A are covered.

Run: python3 laguerre_certificate_2160.py --bound 2160 --output certificate2160_full
"""
from argparse import ArgumentParser
from functools import lru_cache
from pathlib import Path
import json
import math
import time

P43 = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
LEHMER_BOUND = 421138799640


def valuation(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def primes_to(limit):
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p:limit+1:p] = b'\x00' * ((limit-p*p)//p+1)
    return [p for p in range(2, limit+1) if sieve[p]]


def polygon(n, a, p):
    """Vertices of lower NP of X^n f(1/X); all arithmetic is integral."""
    hull = []
    v = 0
    for r in range(n + 1):
        if r:
            v += (valuation(n-r+1, p) - valuation(r, p)
                  + valuation(n+a-r+1, p))
        while len(hull) >= 2:
            x0, y0 = hull[-2]
            x1, y1 = hull[-1]
            if (y1-y0)*(r-x1) >= (v-y1)*(x1-x0):
                hull.pop()
            else:
                break
        hull.append((r, v))
    return hull


def np_allows(hull, k):
    degrees = {0}
    for (x, y), (u, v) in zip(hull, hull[1:]):
        width, height = u-x, v-y
        denominator = width // math.gcd(width, height)
        degrees = {b+t for b in degrees
                   for t in range(0, min(width, k)+1, denominator)
                   if b+t <= k}
    return k in degrees


def value_mod(n, a, x, modulus):
    """Monic Laguerre recurrence, no division and no huge coefficients."""
    if n == 0:
        return 1
    prev, curr = 1, (x-a-1) % modulus
    for j in range(1, n):
        prev, curr = curr, ((x-(2*j+a+1))*curr-j*(j+a)*prev) % modulus
    return curr


def main():
    parser = ArgumentParser()
    parser.add_argument('--bound', type=int, default=2160)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    A = args.bound
    assert 51 <= A <= 2160
    start = time.monotonic()
    output = args.output
    if output:
        output.mkdir(parents=True, exist_ok=True)

    def save(name, data):
        if output:
            (output / (name+'.json')).write_text(json.dumps(data))

    @lru_cache(None)
    def steep_limit(p, k):
        assert p >= 2*k+1
        v = 0
        while p**(v+1) <= A + 2*k*(v+1):
            v += 1
        return 2*k*v-1

    def short_excludes(n, a, k, p):
        if p < 2*k+1:
            return False
        va = vb = 0
        for j in range(1, min(n, steep_limit(p,k))+1):
            va += valuation(a+j,p)
            vb += valuation(n-j+1,p)-valuation(j,p)
            if k*(va-vb) >= j:
                return False
        return True

    # The Pell list is exhaustive without any numerical size cutoff.
    pairs = json.loads((Path(__file__).resolve().parent / 'pell43_certificate'
                        / 'pell_pairs.json').read_text())
    assert len(pairs) == 1153 and max(pairs) == LEHMER_BOUND
    pair_set = set(pairs)
    runs = {k: [n for n in pairs if n >= 2*k and
                 all(n-j in pair_set for j in range(1,k-1))]
            for k in range(2,24)}
    save('smooth_runs', runs)

    # All possible factors of degrees 2..23 after the two-block lemma.
    nonlinear = []
    for k, ns in runs.items():
        for n in ns:
            large = [p for p in P43 if p >= max(13,2*k+1)
                     and any((n-i) % p == 0 for i in range(k))]
            if any(valuation(n-n%p,p) != 1 for p in large):
                continue
            for a in range(0,A+1):
                ok = True
                for p in large:
                    l = n % p
                    j0 = (-a-1) % p + 1
                    if not (l < j0 <= k <= j0+l
                            and valuation(a+j0,p) == 2):
                        ok = False
                        break
                if ok:
                    nonlinear.append((n,a,k))
    save('nonlinear_candidates', nonlinear)

    # Necessary conditions for an integer root, using only the digit lemma
    # and the optimistic lower bound v_p binom(n,j)>=max(0,u-v_p(j)).
    def allowed_exponents(a,p):
        m=0
        while p**(m+1) <= a:
            m += 1
        result=[]
        for u in range(1,m+1):
            val=0
            for j in range(1,steep_limit(p,1)+1):
                val += valuation(a+j,p)
                if val-max(0,u-valuation(j,p)) >= j:
                    result.append(u)
                    break
        return result

    linear=[]
    for a in range(1,A+1):
        powers={2:list(range(1,a.bit_length())),
                3:allowed_exponents(a,3),
                5:allowed_exponents(a,5),
                7:allowed_exponents(a,7), 11:allowed_exponents(a,11)}
        for p in P43[5:]:
            powers[p]=[1] if (a+1) % (p*p) == 0 else []
        ns=[1]
        for p, exponents in powers.items():
            ns=[n*p**u for n in ns for u in [0]+exponents]
        linear.extend((n,a) for n in ns if n>=2)
    save('linear_candidates',linear)

    factor_limit=math.isqrt(max(max(n+a for n,a in linear),
                               max(n+a for n,a,k in nonlinear)))+1
    trial_primes=primes_to(factor_limit)

    @lru_cache(None)
    def prime_divisors(n):
        factors=[]
        for p in trial_primes:
            if p*p > n:
                break
            if n%p==0:
                factors.append(p)
                while n%p==0:
                    n//=p
        if n>1:
            factors.append(n)
        return tuple(factors)

    nonlinear_short=[]
    nonlinear_full=[]
    unresolved=[]
    test_primes=primes_to(100)
    for n,a,k in nonlinear:
        candidates=set()
        for i in range(k):
            candidates.update(prime_divisors(n-i))
            candidates.update(prime_divisors(n+a-i))
        for p in sorted(candidates,reverse=True):
            if short_excludes(n,a,k,p):
                nonlinear_short.append((n,a,k,p))
                break
        else:
            for p in test_primes:
                assert n <= 100000, ('large full NP', n,a,k)
                hull=polygon(n,a,p)
                if not np_allows(hull,k):
                    nonlinear_full.append((n,a,k,p,hull))
                    break
            else:
                unresolved.append((n,a,k))
    assert not unresolved, unresolved
    save('nonlinear_short',nonlinear_short)
    save('nonlinear_full',nonlinear_full)

    linear_short=[]
    linear_full=[]
    root_pairs=[]
    for n,a in linear:
        candidates=set(prime_divisors(n)+prime_divisors(n+a))
        for p in sorted(candidates,reverse=True):
            if short_excludes(n,a,1,p):
                linear_short.append((n,a,p))
                break
        else:
            for p in P43:
                hull=polygon(n,a,p)
                if not np_allows(hull,1):
                    linear_full.append((n,a,p,hull))
                    break
            else:
                root_pairs.append((n,a))
    save('linear_short',linear_short)
    save('linear_full',linear_full)

    true_roots=[]
    root_certificates=[]
    count_radical=count_congruence=0
    moduli=primes_to(1000)
    for n,a in root_pairs:
        radical=math.prod(set(prime_divisors(n)+prime_divisors(n+a)))
        bound=4*(n+a+1)
        witnesses=[]
        candidates=[]
        for x in range(radical,bound,radical):
            count_radical+=1
            if any((pow(x,n-1,m)*(x-n*(n+a))) % m
                   for m in [n-1,n+a-1] if m>1):
                continue
            count_congruence+=1
            candidates.append(x)
            expected=((n==2 and (m:=math.isqrt(a+2))**2==a+2
                      and x in [m*(m-1),m*(m+1)])
                      or (n,a,x) in [(4,5,6),(4,23,30)])
            if expected:
                # Direct exact check of the quadratic identity.
                if n==2:
                    assert x*x-2*(a+2)*x+(a+1)*(a+2)==0
                else:
                    assert sum((-1)**r*math.comb(n,r)*
                               math.prod(range(n+a-r+1,n+a+1))*x**(n-r)
                               for r in range(n+1))==0
                true_roots.append((n,a,x))
                continue
            for p in moduli:
                val=value_mod(n,a,x,p)
                if val:
                    witnesses.append((x,p,val))
                    break
            else:
                raise AssertionError(('unexcluded root',n,a,x))
        root_certificates.append((n,a,radical,bound,candidates,witnesses))
    expected_roots={(2,m*m-2,m*(m+s))
                    for m in range(2,math.isqrt(A+2)+1)
                    for s in [-1,1]} | {(4,5,6),(4,23,30)}
    assert set(true_roots)==expected_roots
    save('root_certificates',root_certificates)
    save('true_roots',true_roots)

    # Finite prime bounds closing every k>=24, after published infinite cuts.
    kmax=(A-1)//5
    max_t=max(max(2*k+13,541*k//262) for k in range(24,kmax+1))
    bound=A+max_t
    largest_prime=[1]*(bound+1)
    for p in range(2,bound+1):
        if largest_prime[p]==1:
            for j in range(p,bound+1,p):
                largest_prime[j]=p
    interval_count=0
    for k in range(24,kmax+1):
        threshold=max(2*k+13,541*k//262)
        for s in range(6*k+2,A+threshold-k+1):
            assert max(largest_prime[s:s+k])>threshold-2,(s,k)
            interval_count+=1

    summary={
        'parameter_maximum':A,
        'smooth_pair_count':len(pairs),
        'smooth_run_counts':{k:len(v) for k,v in runs.items()},
        'nonlinear_candidates':len(nonlinear),
        'nonlinear_short_certificates':len(nonlinear_short),
        'nonlinear_full_certificates':len(nonlinear_full),
        'linear_candidates':len(linear),
        'linear_short_certificates':len(linear_short),
        'linear_full_certificates':len(linear_full),
        'remaining_root_pairs':len(root_pairs),
        'radical_root_candidates':count_radical,
        'congruence_root_candidates':count_congruence,
        'true_roots':len(true_roots),
        'large_degree_interval_checks':interval_count,
        'runtime_seconds':round(time.monotonic()-start,3)
    }
    save('summary',summary)
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
