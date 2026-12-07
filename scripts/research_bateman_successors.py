#!/usr/bin/env python3
"""Independent exact checks for Bateman degrees above odd prime powers.

Finite checks support the universal proof in bateman-successors.html; they are
not used to extrapolate its assertions. All arithmetic here is exact.
"""

from fractions import Fraction
from math import factorial

import sympy as sp


def valuation(n, p):
    if n == 0:
        raise ValueError("valuation of zero")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def factorial_valuation(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def coefficient_valuations(n, p):
    return [factorial_valuation(n + j, p)
            - factorial_valuation(n - j, p)
            - 3 * factorial_valuation(j, p)
            for j in range(n + 1)]


def lower_hull(values):
    hull = []
    for point in enumerate(values):
        while len(hull) >= 2:
            a, b = hull[-2:]
            if ((b[1] - a[1]) * (point[0] - b[0])
                    < (point[1] - b[1]) * (b[0] - a[0])):
                break
            hull.pop()
        hull.append(point)
    return hull


def coefficients(n):
    # Direct factorial formula, independent of coefficient-ratio arguments.
    return [Fraction((-1) ** j * factorial(n + j),
                     factorial(n - j) * factorial(j) ** 3)
            for j in range(n + 1)]


def residue(r, modulus):
    return r.numerator * pow(r.denominator, -1, modulus) % modulus


def evaluate(coeffs, x, modulus):
    value = 0
    for a in reversed(coeffs):
        value = (value * x + a) % modulus
    return value


def check_binary_polygons():
    degrees = list(range(1, 1025)) + [2047, 2048, 2049, 4095, 4096, 4097]
    for n in degrees:
        actual = lower_hull(coefficient_valuations(n, 2))
        expected = [(0, 0)]
        prefix = 0
        for k in range(n.bit_length() - 1, -1, -1):
            if n & (1 << k):
                prefix += 1 << k
                expected.append((prefix, -prefix + 2 * prefix.bit_count()))
        assert actual == expected, (n, actual, expected)
    print(f"PASS: exact binary Newton polygons in {len(degrees)} degrees")


def check_unit_obstruction():
    count = 0
    for n in range(2, 515, 4):
        cs = coefficients(n)
        actual = [residue(c / cs[-1], 4) for c in cs]
        expected = [0] * (n + 1)
        expected[-3:] = [3, 2, 1]
        assert actual == expected, (n, actual)
        for unit in (1, 3):
            assert evaluate(actual, unit, 4) == 2
        count += 1
    print(f"PASS: mod4 obstruction for all {count} degrees2mod4 through514")


def check_successor_hensel():
    primes = list(sp.primerange(3, 252))
    for p in primes:
        n, modulus = p + 1, p * p
        vals = coefficient_valuations(n, p)
        expected = [0, 0] + [1] * (p - 3) + [2, -1, -1]
        assert vals == expected, (p, vals)
        assert lower_hull(vals) == [(0, 0), (p, -1), (p + 1, -1)]
        F = [residue(p * c, modulus) for c in coefficients(n)]
        beta = pow(2, -1, p)
        derivative = [j * F[j] % modulus for j in range(1, n + 1)]
        beta = (beta - evaluate(F, beta, modulus)
                * pow(evaluate(derivative, beta, modulus), -1, modulus)) % modulus
        assert evaluate(F, beta, modulus) == 0
        leading_inverse = pow(F[-1], -1, modulus)
        monic_F = [a * leading_inverse % modulus for a in F]
        G = [0] * n
        G[-1] = monic_F[-1]
        for j in range(n - 1, 0, -1):
            G[j - 1] = (monic_F[j] + beta * G[j]) % modulus
        assert (monic_F[0] + beta * G[0]) % modulus == 0
        assert G[-1] == 1
        assert G[0] % p == 0 and G[0] % modulus != 0
        assert all(a == 0 for a in G[1:-1]), (p, G)
    print(f"PASS: p-Newton edges and Hensel coefficient divisibility for {len(primes)} odd primes")


def check_discriminants():
    x = sp.Symbol("x")
    primes = [3, 5, 7, 11, 13, 17, 19]
    for p in primes:
        cs = coefficients(p + 1)
        f = sp.Poly.from_list([sp.Rational(c.numerator, c.denominator)
                              for c in reversed(cs)], x)
        numerator, denominator = sp.discriminant(f).as_numer_denom()
        actual = valuation(int(numerator), p) - valuation(int(denominator), p)
        assert actual == -1, (p, actual)
    print(f"PASS: exact rational discriminant valuations in {len(primes)} degrees")


def check_power_two_degree_obstruction():
    for k in range(3, 13):
        n = 1 << k
        assert lower_hull(coefficient_valuations(n, 2)) == [(0, 0), (n, 2 - n)]
        slope = Fraction(2 - n, n)
        assert slope.denominator == n // 2
        q = int(sp.nextprime(n // 2))
        assert n // 2 < q <= n - 3
        q_hull = lower_hull(coefficient_valuations(n, q))
        assert q_hull[:2] == [(0, 0), (q, -1)]
        assert q > n // 2
    print("PASS: incompatible local factor degrees for powers of two through 4096")


def check_prime_power_successors():
    pairs = [(3, 1), (3, 2), (3, 3), (3, 4), (5, 1),
             (5, 2), (5, 3), (7, 2), (11, 2)]
    for p, e in pairs:
        P = p ** e
        n, h = P + 1, (P - 1) // (p - 1)
        cs = coefficients(n)
        vals = [valuation(c.numerator, p) - valuation(c.denominator, p)
                for c in cs]
        assert lower_hull(vals) == [(0, 0), (P, -h), (P + 1, -h)]
        for j in range(2, P):
            assert vals[j] == (e - valuation(j, p) - factorial_valuation(j, p)
                               + valuation(j + 1, p) - valuation(j - 1, p))
        precision = h + e + 6
        modulus = p ** precision
        F = [residue(c * p ** h, modulus) for c in cs]
        derivative = [j * F[j] % modulus for j in range(1, n + 1)]
        beta = pow(2, -1, p)
        for _ in range(precision.bit_length() + 1):
            beta = (beta - evaluate(F, beta, modulus)
                    * pow(evaluate(derivative, beta, modulus), -1, modulus)) % modulus
        assert evaluate(F, beta, modulus) == 0
        assert (2 * beta - 1) % (p ** e) == 0
        quotient = [0] * n
        quotient[-1] = F[-1]
        for j in range(n - 1, 0, -1):
            quotient[j - 1] = (F[j] + beta * quotient[j]) % modulus
        assert (F[0] + beta * quotient[0]) % modulus == 0
        scaled_H = [-beta * a % modulus for a in quotient]
        assert scaled_H[0] == p ** h
        assert scaled_H[-1] % p != 0
        for j in range(1, P):
            bound = h + e - valuation(j, p) - factorial_valuation(j, p)
            assert 0 < bound < precision
            assert scaled_H[j] % (p ** bound) == 0, (p, e, j, bound)
    print(f"PASS: actual unit-root quotients and coefficient bounds in {len(pairs)} prime-power successors")

    x = sp.Symbol("x")
    disc_pairs = [(3, 1), (3, 2), (3, 3), (5, 1), (5, 2)]
    for p, e in disc_pairs:
        P = p ** e
        n, h = P + 1, (P - 1) // (p - 1)
        f = sp.Poly.from_list([sp.Rational(c.numerator, c.denominator)
                              for c in reversed(coefficients(n))], x)
        numerator, denominator = sp.discriminant(f).as_numer_denom()
        actual = valuation(int(numerator), p) - valuation(int(denominator), p)
        assert actual == P * e - (P + 1) * h, (p, e, actual)
    print(f"PASS: exact discriminant valuations in {len(disc_pairs)} prime-power successors")


if __name__ == "__main__":
    check_binary_polygons()
    check_unit_obstruction()
    check_successor_hensel()
    check_discriminants()
    check_power_two_degree_obstruction()
    check_prime_power_successors()
    print("PASS: all Bateman successor checks")
