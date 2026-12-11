#!/usr/bin/env python3
"""Exact diagnostic checks; no finite search is an input to the proofs.

Requires python-flint.  This reconstructs every polynomial, uses exact
integer factorization, and checks the power-transform congruences via
Newton identities rather than via the sparse coefficient derivation.
"""
from flint import fmpz_poly
from math import gcd
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O: assertions are verification gates")


def poly(n, d, c):
    a = [0] * (n*d+1)
    a[0], a[d], a[-1] = c, -1, 1
    return fmpz_poly(a)


def irr(f):
    unit, factors = f.factor()
    prod = fmpz_poly([int(unit)])
    for g, multiplicity in factors:
        prod *= g**multiplicity
    assert prod == f
    return len(factors) == 1 and factors[0][1] == 1


def power_transform(coeffs, ell):
    """Root-power transform from integer Newton sums, low-degree first."""
    n = len(coeffs)-1
    assert coeffs[-1] == 1
    s = [n]
    for k in range(1, ell*n+1):
        if k <= n:
            value = -sum(coeffs[n-j]*s[k-j] for j in range(1, k))
            value -= k*coeffs[n-k]
        else:
            value = -sum(coeffs[n-j]*s[k-j] for j in range(1, n+1))
        s.append(value)
    out = [1]
    for k in range(1, n+1):
        numerator = -sum(out[j]*s[ell*(k-j)] for j in range(k))
        assert numerator % k == 0
        out.append(numerator//k)
    return out[::-1]


def prime_divisors(k):
    out = []
    p = 2
    while p*p <= k:
        if k % p == 0:
            out.append(p)
            while k % p == 0:
                k //= p
        p += 1
    if k > 1:
        out.append(k)
    return out


def main():
    counts = dict(prime_seed_classification=0, exception_factors=0,
                  all_degree_negative=0, smooth_exponent_extensions=0,
                  power_transform_lifting=0, sparse_coefficient_identity=0)
    for n in [2, 3, 5, 7, 11, 13]:
        for q in [2, 3, 5, 7]:
            for e in range(5):
                c = q**(2**e)
                for d in range(1, 9):
                    for sign in [-1, 1]:
                        f = poly(n, d, sign*c)
                        exception = n == 2 and q == 2 and (
                            (e == 0 and sign == -1) or
                            (e == 2 and sign == 1 and d % 2 == 0))
                        assert irr(f) != exception, (n, q, e, d, sign)
                        counts['prime_seed_classification'] += 1
                        if n == 2 and q == 2 and e == 2 and sign == 1 and d % 2 == 0:
                            v = d//2
                            a = [0]*(2*v+1); a[0]=4; a[v]=-3; a[-1]=1
                            factors = [fmpz_poly(a)]
                            if v % 2:
                                a = [0]*(2*v+1); a[0]=4; a[v]=3; a[-1]=1
                                factors.append(fmpz_poly(a))
                            else:
                                h = v//2
                                for middle in [-1, 1]:
                                    a = [0]*(2*h+1); a[0]=2; a[h]=middle; a[-1]=1
                                    factors.append(fmpz_poly(a))
                            prod=fmpz_poly([1])
                            for g in factors:
                                assert irr(g)
                                prod *= g
                                counts['exception_factors'] += 1
                            assert prod == f

    for n in range(2, 19):
        for q in [2, 3, 5]:
            for e in range(4):
                for d in [1, 2, 3, 5]:
                    f = poly(n, d, -q**(2**e))
                    exception = n % 2 == 0 and q == 2 and e == 0
                    assert irr(f) != exception, (n,q,e,d)
                    if exception:
                        a=[0]*(d+1);a[0]=1;a[-1]=1
                        quotient, rem = divmod(f, fmpz_poly(a))
                        assert not rem and irr(quotient)
                    counts['all_degree_negative'] += 1

    for n in range(3, 16, 2):
        for q in [2, 3, 5, 7]:
            for k in [3,6,9,10,12,15,18,20,21,25,27,30]:
                if not all(ell == 2 or (ell <= n and (ell != q or n % ell == 1))
                           for ell in prime_divisors(k)):
                    continue
                for d in [1,2,3,5]:
                    for sign in [-1,1]:
                        assert irr(poly(n,d,sign*q**k)), (n,q,k,d,sign)
                        counts['smooth_exponent_extensions'] += 1

    for n in range(1,9):
        for ell in [2,3,5,7]:
            for seed in range(7):
                f=[((seed+1)*(j+2)**2 % 11)-5 for j in range(n)]+[1]
                g=[f[j]+ell*((j+seed)%5-2) for j in range(n)]+[1]
                a,b=power_transform(f,ell),power_transform(g,ell)
                assert all((x-y)%(ell*ell)==0 for x,y in zip(a,b))
                assert all((x-y)%ell==0 for x,y in zip(a,f))
                counts['power_transform_lifting'] += 1

    for n in range(3,25):
        for ell in [3,5,7,11,13,17,19,23]:
            if ell > n:
                continue
            b=(-n)%ell
            index=(n+b)//ell
            for c in [-7,-3,-1,0,1,2,3,5,7]:
                f=[-c,-1]+[0]*(n-2)+[1]
                transform=power_transform(f,ell)
                expected=ell*((-1)**b)*c**(ell-1-b)
                assert transform[index]-f[index] == expected, (n,ell,c,index)
                counts['sparse_coefficient_identity'] += 1

    report = {"status":"all exact checks passed", "counts":counts,
              "total":sum(counts.values()),
              "role":"diagnostics only; the theorem is proved uniformly"}
    Path(__file__).with_name('necklace_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
