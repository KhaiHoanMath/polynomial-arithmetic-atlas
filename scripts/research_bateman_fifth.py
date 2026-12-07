#!/usr/bin/env python3
"""Exact checks for the Bateman small-offset and two-power theorems.

The universal proof is in bateman-small-offsets.html. These independent
computations check its finite numerator identity, Newton polygons, Wronskian
valuation bounds, seed irreducibility, and rational discriminant squareclasses.
No numerical root approximation is used.
"""

from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, prod

import sympy as sp


@lru_cache(None)
def coefficients(n):
    result = [Fraction(1)]
    for j in range(1, n + 1):
        result.append(result[-1] * Fraction(-(n - j + 1) * (n + j), j**3))
    return tuple(result)


def valuation(value, p):
    value = Fraction(value)
    if value == 0:
        return float("inf")
    numerator, denominator = abs(value.numerator), value.denominator
    answer = 0
    while numerator % p == 0:
        numerator //= p
        answer += 1
    while denominator % p == 0:
        denominator //= p
        answer -= 1
    return answer


def factorial_valuation(n, p):
    answer = 0
    while n:
        n //= p
        answer += n
    return answer


def coefficient_valuation(n, j, p):
    return (factorial_valuation(n + j, p)
            - factorial_valuation(n - j, p)
            - 3 * factorial_valuation(j, p))


def lower_hull(points):
    hull = []
    for point in points:
        while len(hull) >= 2:
            a, b = hull[-2:]
            if (b[0] - a[0]) * (point[1] - b[1]) > (
                    b[1] - a[1]) * (point[0] - b[0]):
                break
            hull.pop()
        hull.append(point)
    return hull


def numerator(a, j, n):
    """The finite numerator T_a(j,n) from (BS6)."""
    ca = coefficients(a)
    return sum(
        (j - 2 * k) * ca[k] * prod(range(j - k + 1, j + 1))**3
        * prod((j - 1 - r - n) * (j - r + n) for r in range(k, a))
        for k in range(a + 1)
    )


def wronskian_coefficient(n, a, j):
    cn, ca = coefficients(n), coefficients(a)
    return sum((j - 2 * k) * cn[j - k] * ca[k]
               for k in range(a + 1) if 0 <= j - k <= n)


def finite_field_polynomial(n, p):
    x = sp.Symbol("x")
    return sp.Poly(
        sum((c.numerator * pow(c.denominator, -1, p) % p) * x**j
            for j, c in enumerate(coefficients(n))), x, modulus=p)


@lru_cache(None)
def polynomial(n):
    x = sp.Symbol("x")
    return sp.Poly(
        sum(sp.Rational(c.numerator, c.denominator) * x**j
            for j, c in enumerate(coefficients(n))), x)


@lru_cache(None)
def exact_discriminant(n):
    if n < 2:
        return Fraction(1)
    scale, integral = polynomial(n).clear_denoms(convert=True)
    # Integer subresultants avoid unnecessary large rational reductions.
    return Fraction(int(integral.discriminant()), int(scale)**(2 * n - 2))


def check_numerator():
    zeros = identities = 0
    for a in range(13):
        for j in range(2 * a + 1):
            assert numerator(a, j, a) == 0, (a, j)
            zeros += 1
        for j in range(2 * a + 1, 2 * a + 18):
            for n in (j + a + 1, j + 2 * a + 7):
                denominator = prod(
                    (j - 1 - r - n) * (j - r + n) for r in range(a))
                expected = coefficients(n)[j] * numerator(a, j, n) / denominator
                assert expected == wronskian_coefficient(n, a, j), (a, j, n)
                identities += 1
    print(f"PASS: {zeros} exact numerator zeros and {identities} coefficient identities")
    return zeros, identities


def check_polygons_and_bounds():
    polygons = coefficient_bounds = residual_checks = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for e in range(1, 4):
            q, h = p**e, (p**e - 1) // (p - 1)
            if q > 1400:
                continue
            for a in range((p + 1) // 2):
                n = q + a
                actual = lower_hull(
                    [(j, coefficient_valuation(n, j, p)) for j in range(n + 1)])
                expected = [(0, 0), (q, -h)]
                if a:
                    expected.append((n, -h))
                assert actual == expected, (p, e, a, actual)
                polygons += 1
                if n > 400:
                    continue
                cn, ca = coefficients(n), coefficients(a)
                for k in range(a + 1):
                    assert valuation(cn[q + k] / cn[q] - ca[k], p) >= e
                    residual_checks += 1
                for j in range(1, q):
                    actual_v = valuation(wronskian_coefficient(n, a, j), p)
                    assert actual_v >= e - factorial_valuation(j, p), (
                        p, e, a, j, actual_v)
                    coefficient_bounds += 1
                wq = wronskian_coefficient(n, a, q)
                assert valuation(wq, p) == e - h
                assert valuation(wq - q * cn[q], p) >= 3 * e - h
                coefficient_bounds += 2
                for j in range(q + 1, q + 2 * a + 1):
                    assert valuation(wronskian_coefficient(n, a, j), p) >= e - h
                    coefficient_bounds += 1
    print(f"PASS: {polygons} Newton polygons, {coefficient_bounds} Wronskian bounds, "
          f"and {residual_checks} residual congruences")
    return polygons, coefficient_bounds, residual_checks


def check_discriminants():
    checks = 0
    for p in (3, 5, 7, 11, 13):
        for e in (1, 2):
            q, h = p**e, (p**e - 1) // (p - 1)
            for a in range((p + 1) // 2):
                n = q + a
                if n > 65:
                    continue
                da = exact_discriminant(a)
                if valuation(da, p):
                    continue
                dn = exact_discriminant(n)
                expected = q * e - (q + 2 * a - 1) * h
                assert valuation(dn, p) == expected, (p, e, a)
                representative = Fraction((-1)**((q - 1) // 2) * p**e) * da
                ratio = dn / representative
                ratio_v = valuation(ratio, p)
                assert ratio_v % 2 == 0
                unit = ratio / Fraction(p)**ratio_v
                residue = unit.numerator * pow(unit.denominator, -1, p) % p
                assert pow(residue, (p - 1) // 2, p) == 1, (p, e, a)
                checks += 1
    print(f"PASS: {checks} exact rational discriminants and complete local squareclasses")
    return checks


def check_irreducibility_seeds():
    x = sp.Symbol("x")
    seeds = ((3, 7), (3, 13), (3, 17), (3, 23), (3, 29), (5, 11), (5, 41))
    for a, p in seeds:
        f = finite_field_polynomial(a, p).monic()
        # Rabin's criterion, independently of SymPy's irreducibility predicate.
        residue = sp.Poly(x, x, modulus=p)
        frobenius = {}
        for k in range(1, a + 1):
            residue = (residue**p).rem(f)
            frobenius[k] = residue
        assert (frobenius[a] - sp.Poly(x, x, modulus=p)).is_zero
        for ell in sp.factorint(a):
            difference = frobenius[a // ell] - sp.Poly(x, x, modulus=p)
            assert sp.gcd(f, difference).degree() == 0
    binary_cases = 0
    for p in sp.primerange(3, 350):
        if p % 24 != 7:
            continue
        assert not any(finite_field_polynomial(2, p).eval(k) % p == 0
                       for k in range(p))
        for e in (1, 3, 5):
            n = p**e + 2
            assert n % 8 == 1
            widths = [2**k for k in range(n.bit_length()) if n >> k & 1]
            assert widths[0] == 1
            assert all(w // 2 >= 4 for w in widths[1:])
            binary_cases += 1
    print(f"PASS: {len(seeds)} Rabin irreducibility certificates and "
          f"{binary_cases} quadratic-offset binary exclusions")
    return len(seeds), binary_cases


def check_two_power_discriminants():
    bounds = polygons = shifts = quotient_values = discriminants = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        for j in range(2 * p + 1, 4 * p + 11):
            falling = prod(range(j - 2 * p, j + 1))
            assert valuation(numerator(p, j, p) / falling, p) >= 0
            quotient_values += 1
        for u in range(2, 6):
            q, h = p**u, (p**u - 1) // (p - 1)
            n = q + p
            if n > 800:
                continue
            actual = lower_hull(
                [(j, coefficient_valuation(n, j, p)) for j in range(n + 1)])
            assert actual == [(0, 0), (q, -h), (n, -h - 1)]
            polygons += 1
            cn = coefficients(n)
            for j in range(1, q + 2 * p + 1):
                w = wronskian_coefficient(n, p, j)
                assert valuation(w, p) >= u - factorial_valuation(j, p), (
                    p, u, j, "Wronskian")
                bounds += 1
                if 2 * p < j <= 2 * p + 8 or q - 2 <= j <= q + 2 * p:
                    falling = prod(range(j - 2 * p, j + 1))
                    assert valuation(numerator(p, j, n) - numerator(p, j, p), p) >= (
                        valuation(falling, p))
                    shifts += 1
            wq = wronskian_coefficient(n, p, q)
            assert valuation(wq, p) == u - h
            assert valuation(wq - q * cn[q], p) >= 3 * u - h - 2
            for k in range(n // p):
                for t in range(1, p):
                    j = k * p + t
                    if j > n:
                        continue
                    assert coefficient_valuation(n, j, p) == (
                        coefficient_valuation(n, k * p, p)
                        + 1 + valuation(n // p - k, p))
            if n <= 84:
                delta = exact_discriminant(n)
                assert valuation(delta, p) == q * u + 1 - (q + 2 * p - 1) * h
                target = Fraction((-1)**((q + p - 2) // 2) * p**(u + 1))
                ratio = delta / target
                ratio_v = valuation(ratio, p)
                assert ratio_v % 2 == 0
                unit = ratio / Fraction(p)**ratio_v
                residue = unit.numerator * pow(unit.denominator, -1, p) % p
                assert pow(residue, (p - 1) // 2, p) == 1
                discriminants += 1
    print(f"PASS: two-power cases: {polygons} polygons, {bounds} Wronskian bounds, "
          f"{shifts} shifted numerators, {quotient_values} integral quotient values, "
          f"and {discriminants} exact discriminant squareclasses")
    return polygons, bounds, shifts, quotient_values, discriminants


def check_general_two_powers():
    identities = bounds = digit_counts = shift_bounds = discriminants = cases = 0
    for a in tuple(range(13)) + (25, 27, 49, 81, 125):
        for j in (2 * a + 1, 2 * a + 3, 3 * a + 5):
            actual = numerator(a, j, a) / prod(range(j - 2 * a, j + 1))
            expected = sum((-1)**k * comb(a, k) * comb(a + k, k)
                           * comb(j + k, k) for k in range(a + 1))
            assert actual == expected, (a, j, "Whipple")
            identities += 1
    for p in (3, 5, 7):
        for v in range(2, 5):
            lower = p**v
            lower_h = (lower - 1) // (p - 1)
            for u in range(v + 1, 6):
                upper = p**u
                upper_h = (upper - 1) // (p - 1)
                n = upper + lower
                if n > 800:
                    continue
                cases += 1
                cn = coefficients(n)
                for j in range(1, upper + 2 * lower + 1):
                    w = wronskian_coefficient(n, lower, j)
                    assert valuation(w, p) >= u - factorial_valuation(j, p), (
                        p, u, v, j, "general Wronskian")
                    bounds += 1
                wq = wronskian_coefficient(n, lower, upper)
                assert valuation(wq, p) == u - upper_h
                assert valuation(wq - upper * cn[upper], p) >= (
                    3 * u - upper_h - 2 * v)
                for j in sorted(set((2 * lower + 1, 2 * lower + 2,
                                     upper - 1, upper, upper + 1,
                                     upper + lower, upper + 2 * lower))):
                    if j <= 2 * lower:
                        continue
                    s = factorial_valuation(j, p) - factorial_valuation(j - 2 * lower - 1, p)
                    for k in range(lower):
                        factors = (tuple(range(j - 2 * lower, j - lower - k))
                                   + tuple(range(j + 1, j + lower - k + 1)))
                        max_v = max(valuation(t, p) for t in factors)
                        d_v = sum(valuation(t, p) for t in factors)
                        c_v = (valuation(j - 2 * k, p)
                               + factorial_valuation(lower + k, p)
                               - factorial_valuation(lower - k, p)
                               + 3 * (factorial_valuation(j, p)
                                      - factorial_valuation(k, p)
                                      - factorial_valuation(j - k, p)))
                        assert c_v + d_v + u - max_v >= s
                        shift_bounds += 1
                        for exponent in range(1, v + 1):
                            modulus = p**exponent
                            t, b = j % modulus, k % modulus
                            actual_level = (
                                int((j - 2 * k) % modulus == 0)
                                + (lower + k) // modulus - (lower - k) // modulus
                                + 3 * (j // modulus - k // modulus
                                       - (j - k) // modulus)
                                + sum(int(f % modulus == 0) for f in factors)
                                - (j // modulus - (j - 2 * lower - 1) // modulus))
                            expected_level = (int(b > 0) + 2 * int(t < b)
                                              - int(t <= b)
                                              + int((t - 2 * b) % modulus == 0))
                            assert actual_level == expected_level >= 0
                            digit_counts += 1
                if n <= 150:
                    delta = exact_discriminant(n)
                    expected_v = (upper * u + lower * v
                                  - (upper + 2 * lower - 1) * upper_h
                                  - (lower - 1) * lower_h)
                    assert valuation(delta, p) == expected_v
                    target = Fraction((-1)**((upper + lower - 2) // 2)
                                      * p**(u + v))
                    ratio = delta / target
                    ratio_v = valuation(ratio, p)
                    assert ratio_v % 2 == 0
                    unit = ratio / Fraction(p)**ratio_v
                    residue = unit.numerator * pow(unit.denominator, -1, p) % p
                    assert pow(residue, (p - 1) // 2, p) == 1
                    discriminants += 1
    print(f"PASS: general two-power cases: {identities} terminating identities, "
          f"{cases} parameter triples, {bounds} Wronskian bounds, "
          f"{digit_counts} exact digit counts, {shift_bounds} shift bounds, "
          f"and {discriminants} discriminant squareclasses")
    return identities, cases, bounds, digit_counts, shift_bounds, discriminants


if __name__ == "__main__":
    check_numerator()
    check_polygons_and_bounds()
    check_discriminants()
    check_irreducibility_seeds()
    check_two_power_discriminants()
    check_general_two_powers()
    print("PASS: all Bateman small-offset and two-power checks")
