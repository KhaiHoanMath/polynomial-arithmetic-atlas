#!/usr/bin/env python3
"""Independent finite recheck of the integral Laguerre irreducibility input.

Run with Python 3.9+ without -O in the directory of laguerre_verify.py.
The only companion dependency is that file, using the standard library.
The large negative-parameter scan uses laguerre_triangle.cpp separately.
"""

from bisect import bisect_right
from collections import deque
from functools import lru_cache
from math import gcd, isqrt, prod
from laguerre_verify import poly, primes, newton, degrees, vp

if not __debug__:
    raise SystemExit("Leave assertions enabled.")

MAX_A = 2160
SMALL = tuple(p for p in primes if p <= 43)


def smooth(v):
    """43-smoothness."""
    assert v > 0
    for p in SMALL:
        while v % p == 0:
            v //= p
    return v == 1


def fundamental(D):
    """First norm-one convergent by continued fractions of sqrt(D)."""
    a = isqrt(D)
    assert a*a < D
    c, e, u, v, step = 0, 1, 1, 0, 0
    while True:
        q = (a+c)//e
        u, v = v, u+q*v
        c = q*e-c
        assert (D-c*c) % e == 0
        e = (D-c*c)//e
        step += 1
        if e == 1 and step % 2 == 0:
            r = 1+D*v*v
            x = isqrt(r)
            assert r == x*x
            return x, v


def pell():
    assert len(SMALL) == 14 and sum(p+1 for p in SMALL) == 295
    endpoints = set()
    count = 0
    for i in range(1 << 14):
        D = 2*prod(p for k, p in enumerate(SMALL) if i >> k & 1)
        if D == 4:
            continue
        x, y = fundamental(D)
        if not smooth(y):
            continue
        count += 1
        u, v = 0, y
        for k in range(1, 310):
            if smooth(v):
                n = (isqrt(1+D*v*v)+1)//2
                assert (2*n-1)**2 == 1+D*v*v
                assert smooth(n) and smooth(n-1)
                endpoints.add(n)
            u, v = v, 2*x*v-u
    print("Pell cases with smooth initial y, pairs, largest endpoint",
          count, len(endpoints), max(endpoints))
    assert (count, len(endpoints), max(endpoints)) == (1021, 1153, 421138799640)
    return endpoints


def window_maxima(v, k, upper):
    """Maximum of v[i] in the last k places for each right endpoint."""
    d = deque()
    yield 0
    for i in range(1, upper+1):
        if d and d[0] <= i-k:
            d.popleft()
        while d and v[i] >= v[d[-1]]:
            d.pop()
        d.append(i)
        yield v[d[0]]


def large_k():
    limit = 6*MAX_A+400+MAX_A
    largest = [0]*(limit+1)
    for p in range(2, limit+1):
        if not largest[p]:
            for i in range(p, limit+1, p):
                largest[i] = p
    pairs, triples, factorial = 0, 0, prod(range(1, 24))
    for k in range(24, MAX_A+1):
        upper = 6*k+400
        count = bisect_right(primes, 2*k)
        assert k > count and (upper-k)**(k-count) > factorial
        factorial *= k
        W = list(window_maxima(largest, k, upper+MAX_A))
        for n in range(2*k, upper+1):
            p = W[n]
            assert p > k+1
            if p > 2*k:
                continue
            pairs += 1
            for a in range(p, MAX_A+1):
                assert W[n+a] > n
                triples += 1
    print("Large k, pairs and triples needing the next test", pairs, triples)
    assert (pairs, triples) == (11857, 5065464)


def factors(m):
    """Distinct prime factors by trial division."""
    S = []
    for p in [2]+list(range(3, isqrt(m)+1, 2)):
        if p*p > m:
            break
        if m % p == 0:
            while m % p == 0:
                m //= p
            S.append(p)
    if m > 1:
        S.append(m)
    return S


@lru_cache(None)
def bound(p, k):
    """Last j possibly attaining a nonnegative kE(j)-j."""
    assert p > 2*k
    j = 1
    while p**j <= MAX_A+2*k*j:
        j += 1
    return 2*k*(j-1)-1


def short(n, a, k, p):
    """True if the prime excludes degree k by the endpoint test."""
    r = min(n % p, (n+a) % p)
    assert r < k and p > 2*k
    g = s = E = 0
    for j in range(1, min(n, bound(p, k))+1):
        E += vp(a+j, p)+vp(j, p)-vp(n-j+1, p)
        if k*E-j >= g:
            g, s = k*E-j, j
    return s+r < k


def second(n, a, k):
    """Try the last k integers ending at n+a."""
    for j in range(k):
        for p in factors(n+a-j):
            if p > 2*k and short(n, a, k, p):
                return True
    return False


def nonlinear(endpoints):
    count, survivors = 0, []
    for k in range(2, 24):
        for n in sorted(endpoints):
            if n < 2*k or not all(n-r in endpoints for r in range(1, k-1)):
                continue
            count += MAX_A+1
            pp = [p for p in SMALL[::-1] if p > 2*k and n % p < k]
            for a in range(MAX_A+1):
                if not any(a < p*p-p or short(n, a, k, p) for p in pp):
                    survivors.append((n, a, k))
    assert max(survivors)[0] == 513
    rest = [u for u in survivors if not second(*u)]
    print("Small nonlinear degrees, initial, first pass, second pass",
          count, len(survivors), len(rest))
    assert (count, len(survivors), len(rest)) == (3844419, 101979, 105)
    assert max(rest)[0] == 46
    for n, a, k in rest:
        f = poly(n, a)
        for p in primes:
            if p > n+a:
                raise AssertionError((n, a, k))
            S = {0}
            for h, w in newton(f, p):
                S = {u+v for u in S for v in range(0, w+1, w//gcd(h, w))
                     if u+v <= k}
            if k not in S:
                break
        else:
            raise AssertionError((n, a, k))


def linear_cases():
    out = []
    for a in range(1, MAX_A+1):
        candidates = [1]
        for p in SMALL:
            u, allowed = 1, []
            while p**u <= a:
                if p == 2:
                    allowed.append(p**u)
                else:
                    s = 0
                    for j in range(1, bound(p, 1)+1):
                        s += vp(a+j, p)
                        if s-max(0, u-vp(j, p)) >= j:
                            allowed.append(p**u)
                            break
                u += 1
            if allowed:
                candidates += [n*b for n in candidates for b in allowed]
        out.extend((n, a, 1) for n in candidates if n > 1)
    return out


def evalmod(n, a, x, p):
    """Laguerre recurrence on degrees up to n mod p."""
    r = n % p
    low, high = 0, 1
    for j in range(r):
        low, high = high, ((x-(2*j+a+1))*high-j*(a+j)*low) % p
    return pow(x, n-r, p)*high % p


def linear():
    candidates = linear_cases()
    assert max(candidates)[0] == 248832
    first = [(n, a, k) for n, a, k in candidates
             if not any(short(n, a, 1, p) for p in SMALL if p > 2 and n % p == 0)]
    last = [u for u in first if not second(*u)]
    print("Linear degrees, initial, first pass, second pass",
          len(candidates), len(first), len(last))
    assert (len(candidates), len(first), len(last)) == (29332, 29087, 696)
    possible = set()
    for n, a, _ in last:
        rad = prod(factors(n*(n+a)))
        for x in range(rad, 4*(n+a+1), rad):
            if all(evalmod(n, a, x, p) == 0 for p in primes if p <= 101):
                possible.add((n, a, x))
    true = {(2, s*s-2, s*(s+i)) for s in range(2, 47) for i in [-1, 1]}
    true |= {(4, 5, 6), (4, 23, 30)}
    print("Surviving integer roots", len(possible))
    assert possible == true


def negative_final():
    for n, r, u in [(5, 95, -98), (5, 1295, -1298), (7, 1023, -1026),
                    (15, 111, -117)]:
        P = poly(n, -n-1-r)
        assert sum(c*u**i for i, c in enumerate(P)) < 0
        assert sum(c*(u+1)**i for i, c in enumerate(P)) > 0
    assert degrees(poly(9, -9-1-47), 23) == [9]
    print("Five residual negative cases passed")


if __name__ == "__main__":
    linear()
    negative_final()
    nonlinear(pell())
    large_k()
    print("All Python irreducibility checks passed.")
