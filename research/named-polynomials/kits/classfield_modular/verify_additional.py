"""Exact checks for finite parts of the arithmetic geometry and ramification proofs."""
from math import comb, gcd, isqrt

import sympy as sp


X = sp.Symbol("X")


def is_square(integer):
    return integer >= 0 and isqrt(integer) ** 2 == integer


def v2(integer):
    absolute = abs(int(integer))
    assert absolute > 0
    return (absolute & -absolute).bit_length() - 1


def verify_deuring():
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 47, 59, 71]
    root_counts = []
    for prime in primes:
        degree = (prime - 1) // 2
        coeffs = [comb(degree, k) ** 2 % prime for k in range(degree + 1)]
        count = 0
        for argument in range(prime):
            result = 0
            for coefficient in reversed(coeffs):
                result = (argument * result + coefficient) % prime
            count += result == 0
        root_counts.append(count)
    assert root_counts == [1, 0, 3, 3, 0, 0, 3, 9, 0, 9, 0, 15, 9, 21]
    print("Supersingular Legendre root counts on Ogg's odd primes", root_counts)


def verify_two_blocks():
    tested = 0
    for n in range(3, 33):
        for k in range(1, n):
            if gcd(n, k) != 1:
                continue
            trinomial = sp.Poly(X**n - 2 * X**k + 1, X)
            polynomial = trinomial.exquo(sp.Poly(X - 1, X))
            disc = int(polynomial.discriminant())
            numerator = n**n - 2**n * k**k * (n - k) ** (n - k)
            assert abs(disc) * (n - 2 * k) ** 2 == abs(numerator)
            assert v2(disc) == (0 if n % 2 else n - 2)
            exceptional = n == 7 and k in {2, 5}
            assert polynomial.is_irreducible == (not exceptional)
            tested += 1
    first = sp.Poly(X**3 + X + 1, X)
    second = sp.Poly(X**3 + X**2 - 1, X)
    assert first.is_irreducible and second.is_irreducible
    assert (first.discriminant(), second.discriminant()) == (-31, -23)
    print("Two-block discriminants, 2-valuations and irreducibility", tested)


def verify_mignotte():
    tested = 0
    for n in range(3, 25):
        admissible_divisor = n if n % 2 else n // 2
        for a in range(-7, 8):
            if gcd(admissible_divisor, a) != 1:
                continue
            f = sp.Poly(X**n - 2 * (a * X - 1) ** 2, X)
            disc = int(f.discriminant())
            formula = 2 ** (n - 1) * (n**n - 8 * a**n * (n - 2) ** (n - 2))
            assert abs(disc) == abs(formula)
            for prime in (3, 5, 7, 11, 13, 17, 19):
                reduction = sp.Poly(f, X, modulus=prime)
                assert reduction.gcd(reduction.diff()).degree() <= 1
            tested += 1
    assert 729 * 3**8 - 32768 == 137 * 34673
    assert 32768 - 729 == 7 * 23 * 199
    assert sp.factorint(729 * 3**8 - 32768) == {137: 1, 34673: 1}
    print("Mignotte discriminants and odd-prime multiplicities", tested)


def verify_weil_quartics():
    counts = {"C4": 0, "V4": 0, "D8": 0, "reducible": 0}
    for q in (2, 3, 5):
        for a in range(-4 * isqrt(q) - 4, 4 * isqrt(q) + 5):
            for b in range(-2 * q, 6 * q + 1):
                trace_disc = a**2 - 4 * (b - 2 * q)
                product = (b + 2 * q) ** 2 - 4 * q * a**2
                if trace_disc < 0 or a**2 > 16 * q or product < 0:
                    continue
                f = sp.Poly(X**4 + a * X**3 + b * X**2 + a * q * X + q**2, X)
                irreducible = not is_square(trace_disc) and product != 0
                assert f.is_irreducible == irreducible
                if not irreducible:
                    counts["reducible"] += 1
                    continue
                actual, _ = sp.polys.numberfields.galois_group(f)
                if is_square(product):
                    assert actual.order() == 4 and not actual.is_cyclic
                    counts["V4"] += 1
                elif is_square(product * trace_disc):
                    assert actual.order() == 4 and actual.is_cyclic
                    counts["C4"] += 1
                else:
                    assert actual.order() == 8
                    counts["D8"] += 1
    print("Quartic Weil splitting groups over Q", counts)


if __name__ == "__main__":
    verify_deuring()
    verify_two_blocks()
    verify_mignotte()
    verify_weil_quartics()
