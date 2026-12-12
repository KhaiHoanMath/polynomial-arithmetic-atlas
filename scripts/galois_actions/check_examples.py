"""Cross-check the Wronskian exceptions and the trinomial character formula.

This supplement uses exact arithmetic and no external packages. All coefficient
vectors run from the constant term to the leading term.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, gcd, isqrt, lcm

from certificates.verify_wronskian import folded
from examples.trinomial import group

if not __debug__:
    raise SystemExit("Run with assertions enabled")


@lru_cache(None)
def hermite_terms(m):
    """Use the exponential generating function, independent of the recurrence."""
    return tuple((m-2*j, (-1)**j * factorial(m) //
                  (2**j * factorial(j) * factorial(m-2*j))) for j in range(m//2+1))


def fold_by_linearization(n, k):
    w = [0] * (n+k+1)
    for h in range(k+1):
        coeff = factorial(h) * comb(n+1, h) * comb(k, h)
        for j, c in hermite_terms(n+k-2*h):
            w[j] += coeff*c
    exponent = next(j for j, c in enumerate(w) if c)
    assert exponent == (0 if (n+k) % 2 == 0 else (3 if k % 2 else 1))
    assert not any(w[exponent+1::2])
    return w[exponent::2]


def resultant(f, g):
    """Euclidean resultant over Q in place of a Sylvester determinant."""
    n, m = len(f)-1, len(g)-1
    if m == 0:
        return g[0]**n
    r = f.copy()
    while len(r) >= len(g):
        a = Fraction(r[-1], g[-1])
        for j, c in enumerate(g):
            r[j+len(r)-len(g)] -= a*c
        while r and not r[-1]:
            r.pop()
    if not r:
        return 0
    return (-1)**(n*m) * g[-1]**(n+1-len(r)) * resultant(g, r)


def verify_factorization(f, factors, p):
    # Trial all possible monic divisors of degree at most half the degree.
    rebuilt = [1]
    for g in factors:
        assert g[-1] == 1
        for d in range(1, (len(g)-1)//2+1):
            for divisor in product(range(p), repeat=d):
                r = list(g)
                while len(r) > d:
                    a = r.pop()
                    for j, c in enumerate(divisor):
                        r[j-d] = (r[j-d] - a*c) % p
                assert any(a % p for a in r)
        next_product = [0]*(len(rebuilt)+len(g)-1)
        for j, a in enumerate(rebuilt):
            for k, b in enumerate(g):
                next_product[j+k] += a*b
        rebuilt = next_product
    assert [a % p for a in f] == [a % p for a in rebuilt]


def wronskians():
    rows = [(n, k) for k in (5, 6) for n in range(k, 203)]
    assert len(rows) == 395
    for n, k in rows:
        assert fold_by_linearization(n, k) == folded(n, k)
    f = fold_by_linearization(11, 5)
    assert len(f) == 9 and f[-1] == 1
    derivative = [k*f[k] for k in range(1, len(f))]
    # In degree eight the sign factor for the discriminant is positive.
    assert resultant(f, derivative) == (2**28 * 3**14 * 5**7 * 11**3)**2
    factors7 = [[-3, 1, 2, 1], [-2, 3, 0, 1, 1, 1]]
    verify_factorization(f, factors7, 7)
    verify_factorization(f, [[-4, 1], [-5, -5, -1, -2, 1, 4, -4, 1]], 13)
    # The norm of a root of a degree-r factor g is (-1)^r g(0).
    # Both cycles are raised to odd powers when computing Frobenius^15.
    signs = [pow((-1)**(len(g)-1) * g[0], 3, 7) for g in factors7]
    assert signs == [6, 1]
    print("Verified 395 Wronskian coefficient lists and the (11,5) discriminant, "
          "factorizations and three sign changes.")


def trinomials():
    # The minus sign uses prime-power levels in odd prime degree. In the
    # plus-sign cubic cases the rational root test gives irreducibility.
    seeds = [(n, -1, c) for n in (3, 5, 7)
             for t in (2, 3, 4, 8, 9, 16, 27, 64) for c in (t, -t)]
    seeds += [(3, 1, c) for t in (3, 4, 5, 6, 7) for c in (t, -t)]
    primes = [p for p in range(3, 100) if all(p % i for i in range(2, isqrt(p)+1))]
    total = 0
    for n, epsilon, c in seeds:
        if epsilon == 1:
            assert all(i**3+i != c for i in range(-abs(c), abs(c)+1))
        f = [-c, epsilon] + [0]*(n-2) + [1]
        delta = (-1)**(n//2) * resultant(f, [epsilon]+[0]*(n-2)+[n])
        assert delta and delta.denominator == 1
        delta = int(delta)
        for d in range(1, 33):
            action = group(n, epsilon, c, d)
            assert action.delta == delta and d % action.J == 0
            for p in primes:
                if c * d * delta % p == 0:
                    continue
                # At unramified p, the block sign is the quadratic character
                # of the discriminant and the cyclotomic multiplier equals p.
                sign = 1 if pow(delta, (p-1)//2, p) == 1 else -1
                s = action.sum_class(sign, p)
                assert s is not None
                # If lambda^J = c, then lambda^(p-1) = zeta_J^s modulo p.
                # For e = gcd(J,p-1) the e-th residue symbol is zeta_e^s.
                # Its value here is a sign, independent of the primitive root.
                e = gcd(action.J, p-1)
                assert 2*s % e == 0
                assert pow(c, (p-1)//e, p) == (1 if s % e == 0 else p-1)
                total += 1
    assert total == 41156
    print(f"Verified {total} good-prime trinomial character comparisons "
          f"for {len(seeds)} seeds and 32 powers each.")


def cubic_actions():
    """Recover J and every rotation class by enumerating cyclotomic lifts.

    For these cubics the discriminant characters have small conductors.
    The tuples below specify the factors of the characters directly. A positive
    odd prime p denotes the Legendre symbol modulo p. The entries -1 and 2
    denote the characters of conductors four and eight, respectively.
    """
    def character(factors, u):
        result = 1
        for p in factors:
            if p == -1:
                result *= 1 if u % 4 == 1 else -1
            elif p == 2:
                result *= 1 if u % 8 in (1, 7) else -1
            else:
                result *= 1 if pow(u, (p-1)//2, p) == 1 else -1
        return result

    def conductor(factors):
        return lcm(*(4 if p == -1 else 8 if p == 2 else p for p in factors))

    # c_abs = A^b, with b=0 when c_abs=1. Encode sqrt(A) separately.
    by_level = {1: (0, ()), 2: (1, (2,)), 3: (1, (-1, 3)), 4: (2, (2,))}
    delta_chars = {(-1, 1): (23,), (1, 1): (31,), (-1, 2): (-1, 2, 13),
                   (-1, 3): (239,), (1, 3): (13, 19),
                   (-1, 4): (107,), (1, 4): (-1, 109)}
    tests = 0
    for (epsilon, level), discr in delta_chars.items():
        b, root = by_level[level]
        for d in (1, 2, 3, 4, 6, 8, 9, 12, 16, 23, 24, 26, 31, 32):
            # M is a multiple of 2d and both conductors.
            M = lcm(2*d, conductor(discr), conductor(root))
            lifts = {(character(discr, u), u % (2*d), character(root, u))
                     for u in range(1, M) if gcd(u, M) == 1}
            pairs = {(s, u % d) for s, u, _ in lifts}
            units = [u for u in range(1, d+1) if gcd(u, d) == 1]
            for c in (-level, level):
                # The candidate root is rational up to a possible sqrt(A)
                # and, for c<0, a primitive 2j-th root of unity. It belongs
                # to the target field iff its rotation depends only on the pair.
                for j in range(d, 0, -1):
                    if d % j or (2*b) % j:
                        continue
                    rotations = set()
                    for s, u, chi in lifts:
                        v = (u-1)//2 if c < 0 else 0
                        if b % j and chi == -1:
                            v += j//2
                        rotations.add(((s, u % d), v % j))
                    if len(rotations) == len(pairs):
                        break
                else:
                    raise AssertionError("The first power must always be available")
                expected = dict(rotations)
                action = group(3, epsilon, c, d)
                assert action.J == j
                assert action.kappa * len(pairs) == 2*len(units)
                assert action.order * j == 3*len(pairs)*d**3
                for s, u in product((-1, 1), units):
                    assert action.sum_class(s, u) == expected.get((s, u % d))
                tests += 1
    assert tests == 196
    print(f"Verified {tests} complete cubic action tables by enumerating lifts.")


if __name__ == "__main__":
    wronskians()
    trinomials()
    cubic_actions()
