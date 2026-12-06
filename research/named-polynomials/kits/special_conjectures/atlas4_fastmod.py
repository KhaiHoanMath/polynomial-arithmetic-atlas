"""Check modular factor degrees by Rabin irreducibility tests on each returned factor."""

from math import isqrt
from flint import nmod_poly, fmpz_mod_poly_ctx


def prime_divisors(n):
    divisors = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            divisors.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        divisors.append(n)
    return divisors


def irreduc(h, p):
    n = h.degree()
    if n == 1:
        return True
    x = nmod_poly([0, 1], p)
    H = [x.pow_mod(p, h)]
    for _ in range(n.bit_length() - 1):
        H.append(H[-1].compose_mod(H[-1], h))

    def frob(k):
        ans = x
        for j, g in enumerate(H):
            if k & (1 << j):
                ans = ans.compose_mod(g, h)
        return ans

    if frob(n) != x:
        return False
    return all((frob(n // q) - x).gcd(h).degree() == 0 for q in prime_divisors(n))


def exact_degrees(f, p):
    F = nmod_poly([int(v) % p for v in f], p)
    assert F.degree() == f.degree() and not F.gcd(F.derivative()).degree()
    coeff, factors = F.factor()
    prod = nmod_poly([int(coeff)], p)
    degrees = []
    for h, e in factors:
        assert e == 1 and int(h[h.degree()]) == 1
        assert irreduc(h, p)
        prod *= h
        degrees.append(h.degree())
    assert prod == F
    return sorted(degrees)
