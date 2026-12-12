#!/usr/bin/env python3
"""Finite norm certificates for period-three discriminants.

Python 3.9 or later, standard library only. Run without -O.
Every test is an exact computation in a prime field or over F_2.
"""

from functools import lru_cache
from math import isqrt


SUPPORT = (2, 3, 5, 7, 11, 13, 17, 19, 23)
L = 360360
AUX = 29
BOUND = 10**6


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def divisors(n):
    ds = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return sorted(set(ds + [n // d for d in ds]))


def split_primes(period):
    """Test primes and the two roots of D, with multiplicity."""
    result = []
    for d in divisors(period):
        p = d + 1
        if not (3 < p <= BOUND and prime(p)):
            continue
        if pow(-5, d // 2, p) == p - 1:
            continue
        r = next(t for t in range(p) if (t*t + 5) % p == 0)
        roots = tuple((88 + i * 80*r) * pow(27, -1, p) % p for i in (1, -1))
        a, b = roots
        assert (27*(a+b) - 176) % p == (27*a*b - 1472) % p == 0
        result.append((p, roots))
    return result


def norm_test(z, p, ds):
    """Return Phi_m(z) up to a nonzero square, where ds lists d | m.

    The identity Phi_m(Z) = product (Z^d-1)^mu(m/d) has only
    exponents +1 and -1 because m is squarefree. They coincide on
    square classes. A single vanishing factor means ord(z) = m.
    Otherwise vanishing factors cancel in numerator and denominator.
    Each such factor contributes its derivative d/z, and the powers
    of z cancel. This also works at z = 0, where no factor vanishes.
    """
    ans, count = 1, 0
    for d in ds:
        x = pow(z, d, p) - 1
        if not x:
            count += 1
            x = d
        ans = (ans*x) % p
    return 0 if count == 1 else ans


def screen(factors, tests, residues=None):
    """Keep only the residues where the quadratic system is consistent."""
    ds = [1]
    for q in factors:
        ds += [q*d for d in ds]
    tests = [(p, pair) for p, pair in tests if p not in factors]
    # Column zero carries the right hand side of the F_2 system.
    left = [sum(2 << i for i, q in enumerate(factors)
                if pow(q, (p - 1)//2, p) != 1)
            for p, _ in tests]

    @lru_cache(maxsize=None)
    def character(index, exponent):
        p, pair = tests[index]
        a = 1
        for r in pair:
            # An exponent t congruent to 0 mod p-1 is still positive.
            z = pow(r, exponent or p-1, p)
            a *= norm_test(z, p, ds)
        return pow(a, (p-1)//2, p)

    def inconsistent(t):
        pivots = [0] * (len(factors) + 1)
        for i, (p, _) in enumerate(tests):
            c = character(i, t % (p-1))
            if not c:
                continue
            row = left[i] + (c != 1)
            while row > 1:
                j = row.bit_length() - 1
                if not pivots[j]:
                    pivots[j] = row
                    break
                row ^= pivots[j]
            if row == 1:
                return True
        return False

    if residues is None:
        # Reach the multiplicative monoid generated modulo L.
        residues, seen = [1], {1}
        for t in residues:
            for q in factors:
                v = t*q % L
                if v not in seen:
                    seen.add(v)
                    residues.append(v)
    return len(residues), [t for t in residues if not inconsistent(t)]


def main():
    assert __debug__ and all(prime(q) for q in SUPPORT)
    assert prime(AUX) and AUX not in SUPPORT and L % AUX
    first = split_primes(L)
    second = split_primes(L * AUX)
    print("Test prime counts", len(first), len(second))
    initial = surviving = lifted = failures = 0
    for mask in range(1, 1 << len(SUPPORT)):
        factors = tuple(q for i, q in enumerate(SUPPORT) if mask & (1 << i))
        n, rem = screen(factors, first)
        initial += n
        surviving += len(rem)
        if rem:
            candidates = [t + i*L for t in rem for i in range(AUX)
                          if (t + i*L) % AUX]
            n2, bad = screen(factors, second, candidates)
            lifted += n2
            failures += len(bad)
            if bad:
                print("Inconclusive", factors, len(bad), bad[:2])
    print("Initial, surviving, lifted, final", initial, surviving, lifted, failures)
    assert lifted == surviving * (AUX - 1) and failures == 0


if __name__ == "__main__":
    main()
