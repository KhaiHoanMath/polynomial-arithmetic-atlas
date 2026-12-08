#!/usr/bin/env python3
"""Exact certificates for every Wronskian Hermite (n,2) group.

The infinite statements follow from the accompanying proof and its cited
irreducibility, oscillation and explicit-prime theorems. These checks validate
the coefficient identities and the finite bridges, using integer arithmetic
and finite-field irreducibility tests. No network or website downloads.
"""

from fractions import Fraction
from math import comb, factorial, isqrt, lcm, prod


def prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


def valuation(a, p):
    if not a:
        return 10**9
    result = 0
    while a % p == 0:
        a //= p
        result += 1
    return result


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b, sign=1):
    c = [0] * max(len(a), len(b))
    for j, v in enumerate(a):
        c[j] += v
    for j, v in enumerate(b):
        c[j] += sign * v
    return trim(c)


def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            c[i + j] += v * w
    return trim(c)


def derivative(a):
    return trim([j * a[j] for j in range(1, len(a))] or [0])


def remainder(a, b, p):
    a = trim([c % p for c in a])
    b = trim([c % p for c in b])
    inverse = pow(b[-1], -1, p)
    while a != [0] and len(a) >= len(b):
        shift = len(a) - len(b)
        scale = a[-1] * inverse % p
        for j, c in enumerate(b):
            a[shift + j] = (a[shift + j] - scale * c) % p
        trim(a)
    return a


def gcd_poly(a, b, p):
    a, b = trim([c % p for c in a]), trim([c % p for c in b])
    while b != [0]:
        a, b = b, remainder(a, b, p)
    inverse = pow(a[-1], -1, p)
    return [(c * inverse) % p for c in a]


def powmod(a, exponent, modulus, p):
    result = [1]
    while exponent:
        if exponent & 1:
            result = remainder(multiply(result, a), modulus, p)
        a = remainder(multiply(a, a), modulus, p)
        exponent //= 2
    return result


def irreducible(a, p):
    a = trim([c % p for c in a])
    n = len(a) - 1
    if n == 1:
        return True
    divisors = [q for q in range(2, n + 1) if prime(q) and n % q == 0]
    checks = {n // q for q in divisors}
    power = [0, 1]
    for j in range(1, n + 1):
        power = powmod(power, p, a, p)
        difference = add(power, [0, 1], -1)
        if j in checks and gcd_poly(a, difference, p) != [1]:
            return False
    return remainder(add(power, [0, 1], -1), a, p) == [0]


def lower_hull(coefficients, p):
    points = [(j, valuation(c, p)) for j, c in enumerate(coefficients) if c]
    hull = []
    for point in points:
        while len(hull) >= 2:
            a, b = hull[-2:]
            cross = (b[0] - a[0]) * (point[1] - a[1]) - (
                b[1] - a[1]
            ) * (point[0] - a[0])
            if cross > 0:
                break
            hull.pop()
        hull.append(point)
    return hull


def expected_hull(points):
    # Feed a synthetic sparse polynomial with these valuations to the same
    # geometric routine only to omit repeated/collinear endpoints.
    coefficients = [0] * (max(j for j, v in points) + 1)
    for j, v in points:
        coefficients[j] = 2**v
    return lower_hull(coefficients, 2)


def hermite(n):
    a, b = [1], [0, 1]
    if n == 0:
        return a
    for j in range(1, n):
        a, b = b, add([0] + b, [j * c for c in a], -1)
    return b


def folded(d, epsilon):
    denominator = d * (2 * d - 3) if epsilon == 0 else (d - 1) * (2 * d + 1)
    result = []
    for j in range(d + 1):
        factor = 2 * j * j - 4 * j + d if epsilon == 0 else 2 * j * j - 2 * j + d - 1
        numerator = (-1) ** (d - j) * factorial(2 * d + epsilon) * factor
        divisor = 2 ** (d - j) * factorial(d - j) * factorial(2 * j + epsilon) * denominator
        assert numerator % divisor == 0
        result.append(numerator // divisor)
    return result


def wronskian(d, epsilon):
    n = 2 * d - 2 + epsilon
    b = hermite(n + 1)
    numerator = add(multiply([-1, 0, 1], derivative(b)), [0] + [2 * c for c in b], -1)
    assert all(c % (n - 1) == 0 for c in numerator)
    return [c // (n - 1) for c in numerator]


def rational_remainder(a, b):
    a = [Fraction(c) for c in a]
    while a != [0] and len(a) >= len(b):
        shift = len(a) - len(b)
        scale = a[-1] / b[-1]
        for j, c in enumerate(b):
            a[shift + j] -= scale * c
        trim(a)
    return a


def positive_real_roots(a):
    chain = [[Fraction(c) for c in a], [Fraction(c) for c in derivative(a)]]
    while chain[-1] != [0]:
        r = rational_remainder(chain[-2], chain[-1])
        if r == [0]:
            break
        chain.append([-c for c in r])
    assert len(chain[-1]) == 1

    def changes(values):
        signs = [1 if v > 0 else -1 for v in values if v]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    return changes([f[0] for f in chain]) - changes([f[-1] for f in chain])


def check_identities_and_polygons():
    primes = [p for p in range(3,150) if prime(p)]
    triple_examples = 0
    for d in range(2, 46):
        for epsilon in (0, 1):
            q = folded(d, epsilon)
            w = wronskian(d, epsilon)
            reconstructed = [0] * (2 * d + epsilon + 1)
            for j, c in enumerate(q):
                reconstructed[2 * j + epsilon] = c
            assert w == reconstructed
            b = hermite(2 * d - 1 + epsilon)
            assert derivative(w) == add([0] + w, multiply([-1, 0, 1], b), -1)
            assert all((-1) ** (d - j) * c >= 0 for j, c in enumerate(q))
            if d <= 12:
                assert positive_real_roots(q) == d - 2
            denominator = d * (2 * d - 3) if epsilon == 0 else (d - 1) * (2 * d + 1)
            for p in primes:
                if d < 2 * p and p < d and p * p > 2 * d + epsilon and denominator % p:
                    s = (2 * d + epsilon) // p
                    h = (p + 1 - 2 * epsilon) // 2
                    points = [(0, 1), (p, 0), (d, 0)] if s == 2 else [(0, 2), (h, 1), (h + p, 0), (d, 0)]
                    assert lower_hull(q, p) == expected_hull(points), (d, epsilon, p)
                upper = 2 * d - (5 if epsilon == 0 else 1)
                if d < p <= upper:
                    k = (p + 1 - 2 * epsilon) // 2
                    assert lower_hull(q, p) == [(0, 1), (k, 0), (d, 0)]
                    common = gcd_poly(q, derivative(q), p)
                    while len(common) > 1 and common[0] == 0:
                        common = common[1:]
                    assert common in ([1], [1, p - 2, 1]), (d, epsilon, p, common)
                    if common != [1]:
                        assert p > 3
                        a = valuation(sum(b), p)
                        shifted = [sum(c * comb(j, i) for j, c in enumerate(w) if j >= i) for i in range(4)]
                        assert valuation(shifted[0], p) == a > 0
                        assert all(valuation(c, p) >= a for c in shifted[:3])
                        assert valuation(shifted[3], p) == 0
                        triple_examples += 1
    assert triple_examples > 0


def check_coverings():
    folded_primes = [11, 13, 17, 23, 31, 43, 61, 89, 131, 193, 283, 419, 619, 919]
    kernel_primes = [11, 17, 29, 53, 101, 197, 389, 773, 1493]
    assert all(prime(p) for p in folded_primes + kernel_primes)
    for d in range(13, 1330):
        assert any(p + 2 <= d <= (3 * p - 3) // 2 for p in folded_primes)
    for d in range(8, 887):
        assert any(p + 5 <= 2 * d and d < p for p in kernel_primes)
    assert Fraction(2 * 1330 + 1, 3) == 887
    assert Fraction(131, 125) * Fraction(2 * 1330 + 1, 3) < 1329
    assert Fraction(131, 125) * 887 < 2 * 887 - 5
    local_small = {
        0: {4: 3, 6: 5, 8: 5, 9: 7, 10: 7, 12: 11},
        1: {8: 5, 9: 5, 12: 7},
    }
    for epsilon, entries in local_small.items():
        for d, p in entries.items():
            assert prime(p) and d < 2 * p and p < d and p * p > 2 * d + epsilon
            denominator = d * (2*d - 3) if epsilon == 0 else (d-1) * (2*d+1)
            assert denominator % p
    for d in range(2, 13):
        assert prime(d) or d in local_small[0]
        assert prime(d) or d in local_small[1] or d in (4, 6, 10)


def check_factorization(d, epsilon, p, descending_factors):
    factors = [[c % p for c in reversed(f)] for f in descending_factors]
    product_coefficients = [1]
    for f in factors:
        assert irreducible(f, p), (d, epsilon, p, f)
        product_coefficients = [c % p for c in multiply(product_coefficients, f)]
    assert product_coefficients == [c % p for c in folded(d, epsilon)]
    assert gcd_poly(product_coefficients, derivative(product_coefficients), p) == [1]
    return factors


def check_frobenius_certificates():
    primitive = [
        (4, 3, [[1, 0], [1, 1, -1, 1]]),
        (6, 17, [[1, -2], [1, -1, 3, 6, 6, -4]]),
        (10, 41, [[1, 14], [1, -20, 8, 20, 2, 6, 9, 2, 10, 20]]),
    ]
    for d, p, factors in primitive:
        check_factorization(d, 1, p, factors)
        assert sorted(len(f) - 1 for f in factors) == [1, d - 1]
    kernel = [
        (2, 7, 1, [[1, 2], [1, -2]]),
        (3, 7, 2, [[1, -2], [1, -3, -1]]),
        (4, 13, 2, [[1, 6, 2], [1, 6, 4]]),
        (5, 7, 2, [[1, 1, -1], [1, 0, 3, 2]]),
        (7, 11, 4, [[1, 0, 4, 1], [1, 1, -2, 4, 2]]),
    ]
    for d, p, expected_weight, displayed in kernel:
        factors = check_factorization(d, 0, p, displayed)
        exponent = lcm(*(len(f) - 1 for f in factors))
        for scale in (1, 2):
            weight = 0
            for f in factors:
                degree = len(f) - 1
                norm = (-1) ** degree * f[0] * pow(pow(scale, degree, p), -1, p) % p
                nonsquare = pow(norm, (p - 1) // 2, p) == p - 1
                if nonsquare and (exponent // degree) % 2:
                    weight += degree
            assert weight == expected_weight and 0 < weight < d


def rational_resultant(a, b):
    """Euclidean resultant, independent of the displayed discriminant formulas."""
    a, b = [Fraction(c) for c in a], [Fraction(c) for c in b]
    m, n = len(a) - 1, len(b) - 1
    if n == 0:
        return b[0] ** m
    r = rational_remainder(a, b)
    if r == [0]:
        return Fraction(0)
    return (-1) ** (m * n) * b[-1] ** (m - len(r) + 1) * rational_resultant(b, r)


def discriminant(a):
    n = len(a) - 1
    value = (-1) ** (n * (n - 1) // 2) * rational_resultant(a, derivative(a)) / a[-1]
    assert value.denominator == 1
    return value.numerator


def check_conjugate_discriminants():
    one_mod_four = [5, 13, 29, 61, 113, 229, 461, 881, 1753]
    three_mod_four = [7, 11, 19, 31, 59, 107, 211, 419, 827, 1627]
    assert all(prime(p) and p % 4 == 1 for p in one_mod_four)
    assert all(prime(p) and p % 4 == 3 for p in three_mod_four)
    for d in range(3, 887, 2):
        assert any(d - 1 < p <= 2 * d - 1 for p in one_mod_four)
        if d >= 5:
            assert any(d < p <= 2 * d - 3 for p in three_mod_four)
    assert Fraction(131, 125) * 887 < 2 * 887 - 3
    for d in range(2, 18):
        for epsilon in (0, 1):
            q = folded(d, epsilon)
            b = hermite(2 * d - 1 + epsilon)[1 - epsilon::2]
            a = (-1) ** d * q[0]
            delta = discriminant(b)
            if epsilon == 0:
                predicted = -Fraction(prod(range(1, 2 * d, 2)) * sum(b)**2 * delta, (2*d - 3)**d)
            else:
                predicted = -Fraction(sum(b)**2 * delta, 2**d * a * (d-1)**(d+1))
            assert discriminant(q) == predicted
            m = len(b) - 1
            schur = 2 ** (m * (m-1) // 2) * prod(
                j**j * (2*j + 1 - 2*epsilon)**(j-1)
                for j in range(1, m+1)
            )
            assert delta == schur
            if d % 2:
                r = (d-1) // 2
                square_class = 2**r * prod(range(1, 2*r + epsilon + 1, 2)) * prod(
                    4*j + 1 - 2*epsilon for j in range(1, r+1)
                )
                quotient = Fraction(delta, square_class)
                assert isqrt(quotient.numerator)**2 == quotient.numerator
                assert isqrt(quotient.denominator)**2 == quotient.denominator
                for scale in (1, 2):
                    obstruction = -Fraction(a * discriminant(q), scale**d)
                    square = isqrt(obstruction.numerator)**2 == obstruction.numerator and isqrt(obstruction.denominator)**2 == obstruction.denominator
                    assert square == (epsilon == 1 and d == 3 and scale == 1)
    assert folded(3, 1) == [-15, 15, -9, 1]
    assert discriminant(folded(3, 1)) == -8640
    assert prod(range(1, 6, 2)) * 8640 == 360**2


if __name__ == "__main__":
    check_identities_and_polygons()
    check_coverings()
    check_frobenius_certificates()
    check_conjugate_discriminants()
    print(
        "Wronskian (n,2) certificates passed: Hermite identities, exact real-root "
        "counts, folded and signed Newton polygons, cubic residual clusters, "
        "all prime bridges, both-normalization Frobenius witnesses, and "
        "conjugate-family discriminants and its unique sextic exception."
    )
