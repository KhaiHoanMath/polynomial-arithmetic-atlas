#!/usr/bin/env python3
"""Mignotte square test. Python 3.8+, standard library."""
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run without -O to retain the assertions.")


def sieve(bound):
    prime = bytearray(b'\x01') * (bound + 1)
    prime[:2] = bytes(2)
    for i in range(2, isqrt(bound)+1):
        if prime[i]:
            prime[i*i::i] = bytes(1 + (bound - i*i)//i)
    return prime


def powers(p, k):
    q = k*p + 1
    for j in range(2, q):
        u = pow(j, p, q)
        vals = {pow(u, h, q) for h in range(k)}
        if len(vals) == k:
            return vals | {0}
    raise AssertionError("No generator")


def decompositions(m):
    # Ordered coprime s,t, with s*t=m*m and s>1. Then s,t are squares.
    for a in range(1, isqrt(m)+1):
        if m % a == 0 and gcd(a, m//a) == 1:
            b = m//a
            if a > 1:
                yield a*a, b*b
            yield b*b, a*a


def no_solution(s, t, H, q):
    return {t*x % q for x in H}.isdisjoint({(s*t + 2*s*y) % q for y in H})


def check():
    limit, max_k = 65000, 94
    prime = sieve(limit * max_k + 1)
    p_count = pairs = largest = 0
    special = []
    for p in range(5, limit):
        if not prime[p]:
            continue
        p_count += 1
        if p >= 13:
            assert (1+p)*pow(4, p-1, p*p) % (p*p) != 1
        ks = [k for k in range(2, max_k+1, 2) if prime[k*p+1]]
        cache = {}
        for s, t in decompositions(p-2):
            pairs += 1
            for k in ks:
                if k not in cache:
                    cache[k] = powers(p, k)
                if no_solution(s, t, cache[k], k*p + 1):
                    largest = max(largest, k)
                    break
            else:
                special.append((p, s, t))
                H = {pow(i, p, p*p) for i in range(p)}
                assert no_solution(s, t, H, p*p)
    print("Primes, coprime pairs, largest k:", p_count, pairs, largest)
    print("Requiring p squared:", special)
    assert (p_count, pairs, largest) == (6491, 34035, 94)
    assert special == [(19, 289, 1)]


if __name__ == "__main__":
    check()
