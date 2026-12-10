#!/usr/bin/env python3
"""Finite parts of the Boros--Moll proof. Python 3.8+, standard library, no -O."""
from math import comb, gcd, isqrt
from bisect import bisect_right

if not __debug__:
    raise RuntimeError("Run without -O so all checks are executed.")


def sieve(limit):
    good = bytearray(b'\x01')*(limit+1)
    good[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit)+1):
        if good[p]:
            good[p*p::p] = bytes(1+(limit-p*p)//p)
    return [p for p in range(limit+1) if good[p]]


# Polynomials over F_p, constant term first, zero represented by [].
def strip(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def rem(f, g, p):
    f = f.copy()
    inv = pow(g[-1], -1, p)
    while len(f) >= len(g):
        i = len(f)-len(g)
        b = inv*f[-1] % p
        for j, c in enumerate(g):
            f[i+j] = (f[i+j]-b*c) % p
        strip(f)
    return f


def gcddeg(f, g, p):
    while g:
        f, g = g, rem(f, g, p)
    return len(f)-1


def mulmod(f, g, h, p):
    w = [0]*(len(f)+len(g))
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            w[i+j] += a*b
    return rem(strip([c % p for c in w]), h, p)


def frobenius(f, h, p):
    # Return f^p mod h.
    e, m = p, [1]
    while e:
        if e & 1:
            m = mulmod(m, f, h, p)
        e //= 2
        if e:
            f = mulmod(f, f, h, p)
    return m


def degrees(h, p, bound):
    # List degrees of irreducible factors of degree <= bound, with repeats.
    h = strip([v % p for v in h])
    assert h and gcddeg(h, strip([i*h[i] % p for i in range(1, len(h))]), p) == 0
    ds, y = [], [0, 1]
    for j in range(1, min(len(h)-1, bound)+1):
        y = frobenius(y, h, p)
        z = y.copy()+[0, 0]
        z[1] = (z[1]-1) % p
        e = gcddeg(h, strip(z), p)-sum(t for t in ds if j % t == 0)
        assert e >= 0 and e % j == 0
        ds.extend([j]*(e//j))
        if sum(ds) == len(h)-1:
            break
    return ds


def possible(ds):
    # Bit j equals 1 exactly for subset sums j.
    mask = 1
    for d in ds:
        mask |= mask << d
    return mask


def original(n):
    return [comb(2*n-2*j, n-j)*comb(n+j, j) for j in range(n+1)]


extra = {2: 11, 5: 29, 14: 79, 19: 83, 36: 151, 52: 227}


def small(n, primes):
    x = 4*n+1
    i = bisect_right(primes, x)-1
    K = (x-primes[i])//2
    assert K*2 <= n
    mask = (1 << (K+1))-2
    while mask:
        q = primes[i]
        k = (x-q)//2
        r = n-k
        if r <= K:
            break
        # H(4+Y) / Y^r mod q, ignoring a nonzero scalar.
        h = [4**(n-j)*comb(n+j, j)*comb(k, n-j) % q for j in range(r, n+1)]
        assert h[0] and h[-1]
        mask &= possible(degrees(h, q, K))
        i -= 1
    if mask:
        p = extra[n]
        assert p in primes and p > x
        mask &= possible(degrees(original(n), p, K))
        assert not mask
        return 1
    return 0


def check():
    limit = 2**20
    ps = sieve(limit)
    assert sum(small(n, ps) for n in range(2, 400)) == len(extra)
    print("Irreducibility by local degrees for 2 <= n < 400 passed.")
    for n, p, ds in [(4, 19, [1, 3]), (5, 31, [2, 3]), (10, 89, [1, 9])]:
        assert p in ps and degrees(original(n), p, n) == ds
    print("Three auxiliary Frobenius patterns passed.")

    # Integer lower bounds for 32 log_2(p).
    sums = [0]
    for p in ps:
        sums.append(sums[-1]+(p**32).bit_length()-1)
    assert 20**40 < 8*19**40
    minimum = (10**20, 0)
    for n in range(2, limit//4):
        x = 4*n+1
        i = bisect_right(ps, x)
        if n >= 400:
            K = (x-ps[i-1])//2
            assert 2*K < n
            delta = (5*(sums[i]-sums[bisect_right(ps, n)]) -
                     652*n - 480*K - 160*(12*(n+1)).bit_length())
            assert delta > 0
            minimum = min(minimum, (delta, n))
        if n in (2, 3, 4, 5, 6, 10):
            continue

        # Galois group criterion.
        g, odd, three_fixed = n, False, False
        for j in range(i-1, -1, -1):
            r = (ps[j]-2*n-1)//2
            if r < 2:
                break
            if 2*r > n:
                g = gcd(g, r)
            odd |= r % 2 == 0
            three_fixed |= r <= n-3
            if g == 1 and odd and three_fixed:
                break
        assert g == 1 and odd and three_fixed
    print("Minimum (delta,n) for 400 <= n < 2^18:", minimum)
    print("Galois group cycle criteria through n = 2^18-1 passed.")


if __name__ == "__main__":
    check()
