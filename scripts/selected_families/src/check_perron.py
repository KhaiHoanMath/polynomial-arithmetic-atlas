#!/usr/bin/env python3
"""Prime-degree Perron trinomials. Python 3.8+, standard library."""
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
    """Return the set of p-th powers mod q=kp+1 prime, including 0."""
    q = k*p + 1
    for j in range(2, q):
        u = pow(j, p, q)
        vals = {pow(u, h, q) for h in range(k)}
        if len(vals) == k:
            return vals | {0}
    raise AssertionError("No generator")


def thue():
    limit = 30000
    max_k = 78
    prime = sieve(limit * max_k + 1)
    p_count = trivial = pairs = 0
    largest1 = largest2 = 0
    special = []
    for p in range(5, limit):
        if not prime[p]:
            continue
        p_count += 1
        if p >= 11:
            assert (1+p)*pow(8, p-1, p*p) % (p*p) != 1
        m = p - 1
        ks = [k for k in range(2, max_k+1, 2) if prime[k*p+1]]
        for sign in (-1, 1):
            for k in ks:
                q = k*p + 1
                val = (pow(m, m, q) * pow(4, -1, q) + sign) % q
                if val and pow(val, k, q) != 1:
                    largest1 = max(largest1, k)
                    trivial += 1
                    break
            else:
                raise AssertionError((p, sign))
        cache = {}
        for s in range(2, isqrt(4*m) + 1):
            t, r = divmod(4*m, s)
            if r or gcd(s, t) != 1:
                continue
            pairs += 1
            for k in ks:
                q = k*p + 1
                if k not in cache:
                    cache[k] = powers(p, k)
                H = cache[k]
                if {s*x % q for x in H}.isdisjoint(
                        {(4*m + t*y) % q for y in H}):
                    largest2 = max(largest2, k)
                    break
            else:
                special.append((p, s, t))
                q = p*p
                H = {pow(i, p, q) for i in range(p)}
                assert {s*x % q for x in H}.isdisjoint(
                    {(4*m + t*y) % q for y in H})
    print("Primes, single-power tests, coprime pairs:", p_count, trivial, pairs)
    print("Largest k, respectively:", largest1, largest2)
    print("Requiring p squared:", special)
    assert (p_count, trivial, pairs) == (3243, 6486, 13448)
    assert special == [(19, 8, 9)]


# Binary polynomials: bit i is the coefficient of X^i.
def prod(x, y):
    return 0 if not y else (x if y & 1 else 0) ^ prod(x << 1, y >> 1)


def rem(x, y):
    while x.bit_length() >= y.bit_length():
        x ^= y << (x.bit_length() - y.bit_length())
    return x


def gcd2(x, y):
    while y:
        x, y = y, rem(x, y)
    return x


def frobenius():
    h = sum(1 << i for i in [12, 11, 10, 9, 8, 6, 4, 1, 0])
    assert prod(prod(0b111, 0b1011), h) == (1 << 17) + 3
    y = 2
    for j in range(1, 13):
        y = rem(prod(y, y), h)
        if j in (4, 6):
            assert gcd2(y ^ 2, h) == 1
    assert y == 2
    print("The degree-17 factorization over F_2 passed.")


if __name__ == "__main__":
    thue()
    frobenius()
