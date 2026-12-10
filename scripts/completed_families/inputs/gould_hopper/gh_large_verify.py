#!/usr/bin/env python3
"""Exact endpoints for the large uniform Gould--Hopper theorem.

The global prime-gap computation and analytic interval theorem remain
explicit published inputs. This verifies the terminal prime and every
small Jordan-prime choice; it does not purport to recompute primes to4e18.
"""
from functools import lru_cache
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError('Run without Python optimization.')

CERT = {
    3:(2,[(2,1)]), 5:(2,[(2,2)]), 7:(3,[(2,1),(3,1)]),
    11:(2,[(2,1),(5,1)]), 13:(2,[(2,2),(3,1)]),
    19:(2,[(2,1),(3,2)]), 29:(2,[(2,2),(7,1)]),
    43:(3,[(2,1),(3,1),(7,1)]), 53:(2,[(2,2),(13,1)]),
    107:(2,[(2,1),(53,1)]),
    157:(5,[(2,2),(3,1),(13,1)]),
    947:(2,[(2,1),(11,1),(43,1)]),
    6421:(6,[(2,2),(3,1),(5,1),(107,1)]),
    7577:(3,[(2,3),(947,1)]),
    192631:(3,[(2,1),(3,1),(5,1),(6421,1)]),
    4318891:(2,[(2,1),(3,1),(5,1),(19,1),(7577,1)]),
    2712263549:(2,[(2,2),(157,1),(4318891,1)]),
    181818181818181813:(5,[(2,2),(3,1),(29,1),(192631,1),(2712263549,1)]),
    3999999999999999887:(5,[(2,1),(11,1),(181818181818181813,1)]),
}

@lru_cache(None)
def certify_prime(n):
    if n == 2:
        return True
    a, factors = CERT[n]
    assert prod(p**e for p,e in factors) == n-1
    assert all(e > 0 and certify_prime(p) for p,e in factors)
    assert pow(a,n-1,n) == 1
    assert all(gcd(pow(a,(n-1)//p,n)-1,n) == 1 for p,e in factors)
    return True

def main():
    T = 4*10**18
    assert certify_prime(T-113)
    print('PASS: complete recursive Lucas certificate for3999999999999999887.')
    hs = [11]*7+[13]*4+[17]*8+[19]*4+[23]*8+[29]*5
    assert len(hs) == 36
    for m,h in zip(range(14,50),hs):
        assert all(h%j for j in range(2,isqrt(h)+1))
        assert 2*h > m+1 and h <= m-3
    assert 3*(50+1) <= 5*(50-3)
    assert 1476 > 113
    print('PASS: all36 small Jordan-prime choices and the Nagura junction.')

if __name__ == '__main__':
    main()
