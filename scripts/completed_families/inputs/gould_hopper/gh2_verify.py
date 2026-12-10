#!/usr/bin/env python3
"""Exact finite checks for the complete quadratic Gould--Hopper theorem.

Uses only the Python standard library. Analytic tails are proved in the
accompanying chapter from Nagura and Rosser--Schoenfeld.
"""
from math import comb, factorial, gcd, isqrt, prod
from fractions import Fraction
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError('Run without Python optimization.')

def prime(q):
    return q >= 2 and all(q % j for j in range(2, isqrt(q)+1))

PRIMES = [q for q in range(2, 523) if prime(q)]

def val(a, q):
    assert a
    v = 0
    while a % q == 0:
        v += 1
        a //= q
    return v

def ceil_root(a, k):
    assert a >= 1 and k >= 1
    low, high = 0, 1 << ((a.bit_length()+k-1)//k)
    while high-low > 1:
        mid = (low+high)//2
        if mid**k >= a:
            high = mid
        else:
            low = mid
    assert (high-1)**k < a <= high**k
    return high

def dickson(k, t):
    a, b = 2, t
    if k == 0:
        return a
    for _ in range(1, k):
        a, b = b, t*b-a
    return b

def main():
    terminal = []
    for d in range(2, 26):
        for r in range(d):
            n = 2*d+r
            q = next(q for q in PRIMES if n-d < q <= n)
            A, B = factorial(n)//factorial(n-d), factorial(n)//(2*factorial(r))
            assert q > d and q > 2 and 2*q > n
            assert val(A,q) == val(B,q) == 1
            terminal.append({'d':d,'r':r,'q':q})
    assert len(terminal) == 324
    print('PASS: every one of324 small quadratic pairs has a terminal Eisenstein prime.')

    failures = []
    count = 0
    for d in range(2, 175):
        for r in range(d):
            n = 2*d+r
            S = Fraction(comb(n,d), comb(n-d,d))
            U, V = (2*S).as_integer_ratio()
            P = prod(q for q in PRIMES if n-d < q <= n)
            assert P > 1
            for q in PRIMES:
                if n-d < q <= n:
                    assert val(U,q) == 1 and V % q
            if P <= ceil_root(U,3)+3*ceil_root(V,3):
                failures.append((n,d,U,V))
            count += 1
    assert count == 15224
    expected = {(4,2),(5,2),(6,3),(8,3),(9,4),(10,4),(11,4),(10,5),(12,5)}
    assert {(n,d) for n,d,_,_ in failures} == expected
    for n,d,U,V in failures:
        odd_primes = [q for q in PRIMES if q > 2 and d % q == 0]
        for ell in odd_primes:
            if ceil_root(V,ell)**ell != V:
                continue
            assert V == 1 and (n,d) in {(6,3),(10,5)}
            target = U-2
            assert dickson(ell,3) < target < dickson(ell,4)
    assert 32**30 > 125*27**30
    print('PASS: all15224 finite prime-product bounds and all nine exceptional pairs.')
    print('PASS: all odd radical obstructions in the finite complement are excluded.')
    out = {'terminal_small_pairs':terminal,
           'prime_product_exceptional_pairs':[{'n':n,'d':d,'U':U,'V':V} for n,d,U,V in failures],
           'counts':{'terminal_pairs':324,'prime_product_pairs':15224}}
    Path(__file__).with_name('gh2_verification_results.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__ == '__main__':
    main()
