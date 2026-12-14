#!/usr/bin/env python3
"""Determine every cyclotomic factor by an explicit integer formula.

Mann's theorem bounds a candidate conductor m by m | 210*(e_i-e_j)
for some pair of the eight exponents. The Ramanujan trace of |P(zeta_m)|^2
then decides exactly whether Phi_m divides P. No polynomial factorization
or numerical root approximation enters this computation.
"""
from __future__ import annotations
import argparse
from functools import lru_cache
import json
from math import gcd
from common import terms


@lru_cache(maxsize=None)
def factor_integer(n: int) -> tuple[tuple[int,int],...]:
    assert n >= 1
    factors = []
    d = 2
    while d*d <= n:
        exponent = 0
        while n % d == 0:
            n //= d
            exponent += 1
        if exponent:
            factors.append((d,exponent))
        d = 3 if d == 2 else d+2
    if n > 1:
        factors.append((n,1))
    return tuple(factors)


@lru_cache(maxsize=None)
def divisors(n: int) -> tuple[int,...]:
    result = [1]
    for p,e in factor_integer(n):
        result = [d*p**j for d in result for j in range(e+1)]
    return tuple(sorted(result))


@lru_cache(maxsize=None)
def mobius(n: int) -> int:
    f = factor_integer(n)
    return 0 if any(e > 1 for _,e in f) else (-1)**len(f)


@lru_cache(maxsize=None)
def phi(n: int) -> int:
    result = n
    for p,_ in factor_integer(n):
        result = result//p*(p-1)
    return result


def ramanujan(m: int, t: int) -> int:
    return sum(d*mobius(m//d) for d in divisors(gcd(m,t)))


def conductor_candidates(p: int, q: int) -> list[int]:
    exponents = sorted(e for e,_ in terms(p,q))
    return sorted({m for j,b in enumerate(exponents) for a in exponents[:j]
                   for m in divisors(210*(b-a))})


def trace_value(p: int, q: int, m: int) -> int:
    data = terms(p,q)
    result = 8*phi(m)+2*sum(ca*cb*ramanujan(m,eb-ea)
              for j,(eb,cb) in enumerate(data) for ea,ca in data[:j])
    assert result >= 0, ('squared-modulus trace is negative', p,q,m,result)
    return result


def cyclotomic_orders(p: int, q: int) -> list[int]:
    return [m for m in conductor_candidates(p,q) if trace_value(p,q,m) == 0]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('p',type=int)
    parser.add_argument('q',type=int)
    args = parser.parse_args()
    orders = cyclotomic_orders(args.p,args.q)
    print(json.dumps({'p':args.p,'q':args.q,'cyclotomic_orders':orders,
                      'residual_degree':2*args.p*args.q-1-sum(phi(m) for m in orders)},indent=2))
