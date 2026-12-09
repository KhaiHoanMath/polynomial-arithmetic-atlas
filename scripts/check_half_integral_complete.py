#!/usr/bin/env python3
"""Exact finite certificates for three all-degree half-integral Taylor theorems.

The families are B_{a/2,n}(x) = sum_{j=0}^n (a/2)_j x^j/j! over Q,
for a=-1,3,5. The square-root checks below are supplemented by two
positive-exponent bridges, all small groups and their irreducibility inputs.
This standard-library-only program independently reconstructs its coefficients.
It checks the finite part of the proof in half-integral-complete.html:

* 48 three-prime interval rows and 16 square-root prime-degree endpoints;
* all 170 ordinary local-cycle witnesses for 5 <= n <= 64;
* 16 positive-parameter small irreducibility cases;
* 18 modular factorizations, by Rabin's criterion and exact multiplication;
* the affine and differential identities through degree 40 for a=-1 and
  through degree 30 for a=3,5;
* 37 independent discriminants, by integer Sylvester determinants;
* 6,374 exact coefficient valuations for the small local witnesses.

The interval endpoints need special attention. Each square-root row has v = p_min.
The first prime is a valid Newton witness only for n < v. At n = v,
the degree is prime and the second prime supplies coprime local cycle
lengths, with a supported short cycle. This is checked separately.

The script does not replace the written all-degree proof. The infinite
range uses Nguyen-Dang, Taylor polynomials, hexagon:2610.00527v3,
Appendix A.2, Lemma A.3 (a=-1,3,5), and the group criterion in Lemma 3.3.
Primitivity and alternating containment are proved in the exposition;
the script verifies their finite arithmetic inputs only.

Run: python scripts/check_half_integral_complete.py
No external data, third-party modules or network access are needed.
"""

from fractions import Fraction
from math import comb, gcd, isqrt, lcm
import json


# Closed degree intervals [u,v]. At n=v=p_min, use the separate
# prime-degree endpoint argument rather than the three-prime argument.
INTERVALS = (
    (65, 97, (97, 107, 109)),
    (98, 157, (157, 163, 173)),
    (158, 277, (277, 281, 283)),
    (278, 457, (457, 499, 521)),
    (458, 829, (829, 853, 863)),
    (830, 1579, (1579, 1597, 1601)),
    (1580, 3041, (3041, 3061, 3079)),
    (3042, 5881, (5881, 5939, 5953)),
    (5882, 11587, (11587, 11593, 11597)),
    (11588, 22861, (22861, 22921, 22943)),
    (22862, 45361, (45361, 45403, 45413)),
    (45362, 90271, (90271, 90281, 90289)),
    (90272, 179833, (179833, 179917, 179939)),
    (179834, 358681, (358681, 358753, 358811)),
    (358682, 716137, (716137, 716143, 716161)),
    (716138, 1430461, (1430461, 1430521, 1430543)),
)

# n -> p, j=(p+1)/2. The seven missing degrees are covered below.
SMALL_LOCAL = {
    9: 13, 10: 13, 11: 13, 12: 13,
    13: 17, 14: 17, 16: 17, 17: 19, 19: 23,
    21: 31, 22: 29, 23: 29, 24: 37, 25: 31, 26: 29,
    27: 31, 28: 29, 29: 31, 30: 37, 31: 37, 32: 37,
    33: 37, 34: 37, 35: 37, 36: 37, 37: 41, 38: 41,
    39: 43, 40: 41, 41: 43, 42: 61, 43: 47, 44: 53,
    45: 61, 46: 53, 47: 53, 48: 61, 49: 53, 50: 53,
    51: 61, 52: 53, 53: 59, 54: 61, 55: 61, 56: 61,
    57: 61, 58: 61, 59: 61, 60: 61, 61: 67, 62: 73,
    63: 67, 64: 73,
}
EXCEPTIONAL = {5, 6, 7, 8, 15, 18, 20}

# Coefficients are in increasing order. Every displayed factor is monic.
# The product is the monic reduction of the primitive integer S_n.
MODULAR = (
    (3, 7, ((3, 1), (-3, -1, 1))),
    (4, 11, ((2, 1), (-4, 4, 4, 1))),
    (5, 13, ((8, 9, 12, 6, 7, 1),)),
    (5, 19, ((9, 0, 1), (8, -4, -4, 1))),
    (6, 5, ((2, 1), (-2, 2, -2, -2, 1, 1))),
    (6, 17, ((7, 1), (-3, 5, 1), (-4, 4, -5, 1))),
    (7, 5, ((1, 1, 1), (-1, -1, -1, -2, -2, 1))),
    (8, 23, ((-7, -7, 10, 1), (3, 7, 8, -7, -7, 1))),
    (15, 13, ((2, -3, -2, -3, 1),
              (5, 5, -6, 4, -2, -5, 2, 1, -3, 2, -6, 1))),
    (18, 83, ((37, 1), (-19, -38, 8, -25, 39, 38, 1),
              (-17, -12, -35, 13, -7, 7, 35, 23, -32, -9, -6, 1))),
    (20, 53, ((-18, 1), (-24, -6, 1),
              (19, 3, -10, 21, 8, 23, 14, 7, 9, 15, -1, -11,
               -12, -10, -12, -25, -5, 1))),
)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def is_prime(p):
    if p < 2:
        return False
    if p % 2 == 0:
        return p == 2
    return all(p % d for d in range(3, isqrt(p) + 1, 2))


def prime_divisors(n):
    divisors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            divisors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        divisors.append(n)
    return divisors


def coefficients(n, a=-1):
    result = [Fraction(1)]
    for j in range(1, n + 1):
        result.append(result[-1] * Fraction(a + 2 * j - 2, 2 * j))
    return result


def primitive_polynomial(n, a=-1):
    rational = coefficients(n, a)
    denominator = lcm(*(c.denominator for c in rational))
    sign = -1 if a < 0 else 1
    integral = [int(sign * denominator * c) for c in rational]
    content = 0
    for c in integral:
        content = gcd(content, abs(c))
    require(content == 1 and integral[-1] > 0, (n, content))
    return integral, denominator


def trim(f):
    f = list(f)
    while f and f[-1] == 0:
        f.pop()
    return f


def normalize(f, p):
    return trim([a % p for a in f])


def subtract(f, g, p):
    result = [0] * max(len(f), len(g))
    for i, a in enumerate(f):
        result[i] += a
    for i, a in enumerate(g):
        result[i] -= a
    return normalize(result, p)


def multiply(f, g, p):
    if not f or not g:
        return []
    result = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            result[i + j] += a * b
    return normalize(result, p)


def remainder(f, g, p):
    f, g = normalize(f, p), normalize(g, p)
    require(bool(g), "Polynomial division by zero")
    inverse = pow(g[-1], -1, p)
    while len(f) >= len(g):
        shift = len(f) - len(g)
        coefficient = f[-1] * inverse % p
        for i, a in enumerate(g):
            f[i + shift] = (f[i + shift] - coefficient * a) % p
        f = trim(f)
    return f


def monic(f, p):
    f = normalize(f, p)
    require(bool(f), "Cannot normalize zero")
    inverse = pow(f[-1], -1, p)
    return [(a * inverse) % p for a in f]


def polynomial_gcd(f, g, p):
    while g:
        f, g = g, remainder(f, g, p)
    return monic(f, p)


def power_mod(f, e, modulus, p):
    result = [1]
    f = remainder(f, modulus, p)
    while e:
        if e & 1:
            result = remainder(multiply(result, f, p), modulus, p)
        f = remainder(multiply(f, f, p), modulus, p)
        e //= 2
    return result


def irreducible(f, p):
    f = monic(f, p)
    degree = len(f) - 1
    if degree < 1:
        return False
    x = remainder([0, 1], f, p)
    current = x
    checkpoints = {degree // q for q in prime_divisors(degree)}
    for i in range(1, degree + 1):
        current = power_mod(current, p, f, p)
        if i in checkpoints and polynomial_gcd(
                f, subtract(current, x, p), p) != [1]:
            return False
    return current == x


def valuation(value, p):
    value = Fraction(value)
    require(value != 0, "Zero valuation was requested")
    numerator, denominator = abs(value.numerator), value.denominator
    answer = 0
    while numerator % p == 0:
        numerator //= p
        answer += 1
    while denominator % p == 0:
        denominator //= p
        answer -= 1
    return answer


def bareiss_determinant(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    if not n:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            row = next((i for i in range(k + 1, n) if a[i][k]), None)
            if row is None:
                return 0
            a[k], a[row] = a[row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                require(numerator % previous == 0, "Nonexact Bareiss division")
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def discriminant_by_sylvester(f):
    n = len(f) - 1
    derivative = [i * f[i] for i in range(1, n + 1)]
    size = 2 * n - 1
    rows = []
    for i in range(n - 1):
        rows.append([0] * i + list(reversed(f)) + [0] * (n - 2 - i))
    for i in range(n):
        rows.append([0] * i + list(reversed(derivative)) + [0] * (n - 1 - i))
    require(all(len(row) == size for row in rows), "Bad Sylvester dimensions")
    resultant = bareiss_determinant(rows)
    require(resultant % f[-1] == 0, "Nonintegral discriminant")
    return (-1) ** (n * (n - 1) // 2) * resultant // f[-1]


def check_intervals():
    previous = 64
    for u, v, primes in INTERVALS:
        require(u == previous + 1 and u <= v, (u, v, "coverage"))
        require(all(is_prime(p) for p in primes), (u, v, "composite"))
        require(primes == tuple(sorted(set(primes))), (u, v, "prime order"))
        require(v == primes[0], (u, v, "endpoint must be prime"))
        indices = tuple((p + 1) // 2 for p in primes)
        require(all(gcd(indices[i], indices[j]) == 1
                    for i in range(3) for j in range(i)), (u, v, "gcd"))
        lo, hi = min(indices), max(indices)
        require(u > 64 and u > hi and (u - hi) ** 2 > u,
                (u, v, "upper index bound"))
        require(v < 2 * lo, (u, v, "lower index bound"))
        require(v - 1 < min(primes), (u, v, "interior Newton witnesses"))
        # At the omitted endpoint n=v, the degree is prime. Use p_2>n.
        n, p, j = v, primes[1], indices[1]
        require(p > n and 2 * j > n and j < n and n - j >= 2,
                (n, p, "endpoint cycle"))
        require(gcd(n, j) == 1, (n, p, "endpoint coprimality"))
        previous = v
    require(previous >= 1_000_000, "Gap before the analytic range")
    return len(INTERVALS)


def check_small_local():
    require(set(SMALL_LOCAL) | EXCEPTIONAL == set(range(5, 65)),
            "Small degree coverage")
    require(not (set(SMALL_LOCAL) & EXCEPTIONAL), "Duplicate small degree")
    valuation_checks = 0
    for n, p in SMALL_LOCAL.items():
        j = (p + 1) // 2
        require(is_prime(p) and p > n, (n, p, "Newton prime"))
        require(2 * j > n and 2 <= n - j < j and gcd(n, j) == 1,
                (n, p, "coprime cycle condition"))
        for k in range(n + 1):
            coefficient = Fraction((-1) ** (k + 1) * comb(n, k), 2 * k - 1)
            require(valuation(coefficient, p) == (-1 if k == j else 0),
                    (n, p, k, "coefficient valuation"))
            valuation_checks += 1
    for n, p in ((2, 3), (3, 5), (4, 7)):
        require(is_prime(p) and p > n and (p + 1) // 2 == n, (n, p))
        for k in range(n + 1):
            coefficient = Fraction((-1) ** (k + 1) * comb(n, k), 2 * k - 1)
            require(valuation(coefficient, p) == (-1 if k == n else 0),
                    (n, p, k, "single Newton edge"))
            valuation_checks += 1
    return len(SMALL_LOCAL), valuation_checks


def check_modular():
    degrees = {}
    for n, p, factors in MODULAR:
        require(is_prime(p), (n, p, "composite modular prime"))
        integral, _ = primitive_polynomial(n)
        require(integral[-1] % p != 0, (n, p, "degree drop"))
        target = monic(integral, p)
        product = [1]
        normalized = [monic(f, p) for f in factors]
        for i, factor in enumerate(normalized):
            require(irreducible(factor, p), (n, p, factor, "Rabin"))
            for earlier in normalized[:i]:
                require(polynomial_gcd(factor, earlier, p) == [1],
                        (n, p, "repeated factor"))
            product = multiply(product, factor, p)
        require(product == target, (n, p, "factor product"))
        degrees[n, p] = sorted(len(f) - 1 for f in normalized)
    expected = {
        (3, 7): [1, 2], (4, 11): [1, 3], (5, 13): [5],
        (5, 19): [2, 3], (6, 5): [1, 5], (6, 17): [1, 2, 3],
        (7, 5): [2, 5], (8, 23): [3, 5], (15, 13): [4, 11],
        (18, 83): [1, 6, 11], (20, 53): [1, 2, 17],
    }
    require(degrees == expected, "Unexpected modular cycle data")
    for n, p, cycle in ((8, 23, 5), (15, 13, 11), (18, 83, 11), (20, 53, 17)):
        require(is_prime(cycle) and n < 2 * cycle and cycle <= n - 3, (n, p, cycle))
        require(all(d == cycle or gcd(d, cycle) == 1 for d in degrees[n, p]),
                (n, p, "cannot isolate Jordan cycle"))
    return len(MODULAR)


def check_identities():
    transformation_checks = 0
    for n in range(1, 41):
        a = coefficients(n)
        scale = Fraction(comb(2 * n, n), 4 ** n)
        for j in range(n + 1):
            lhs = (-1) ** j * sum(a[k] * comb(k, j) for k in range(j, n + 1))
            rhs = scale * Fraction((-1) ** (j + 1) * comb(n, j), 2 * j - 1)
            require(lhs == rhs, (n, j, "affine identity"))
            transformation_checks += 1
        s = Fraction(-1, 2)
        # (1-x)S'_n-s S_n = -(n+s)a_n x^n.
        for j in range(n + 1):
            lhs = ((j + 1) * a[j + 1] if j < n else 0) - (j + s) * a[j]
            rhs = -(n + s) * a[n] if j == n else 0
            require(lhs == rhs, (n, j, "differential identity"))
    for n in range(1, 13):
        integral, denominator = primitive_polynomial(n)
        s, an = Fraction(-1, 2), coefficients(n)[-1]
        expected = ((-1) ** (n * (n - 1) // 2) * s * (n + s) ** (n - 1)
                    * an ** (n - 2) * denominator ** (2 * n - 2))
        actual = discriminant_by_sylvester(integral)
        require(expected.denominator == 1 and actual == expected,
                (n, "discriminant identity"))
        if n % 2 == 0:
            representative = (-1) ** (n // 2 + 1) * (2 * n - 1)
            quotient = Fraction(actual, representative)
            require(quotient > 0 and isqrt(quotient.numerator) ** 2 == quotient.numerator
                    and isqrt(quotient.denominator) ** 2 == quotient.denominator,
                    (n, "discriminant square class"))
    return transformation_checks, 12


def check_square_root():
    interval_count = check_intervals()
    small_count, valuation_count = check_small_local()
    modular_count = check_modular()
    identity_count, discriminant_count = check_identities()
    return {
        "status": "all exact finite checks passed",
        "three_prime_rows": interval_count,
        "separately_checked_prime_degree_endpoints": interval_count,
        "ordinary_small_local_witnesses": small_count,
        "coefficient_valuation_checks": valuation_count,
        "modular_factorizations": modular_count,
        "affine_identity_coefficient_checks": identity_count,
        "independent_discriminant_checks": discriminant_count,
        "analytic_range_begins": 1_000_000,
        "finite_interval_coverage_ends": INTERVALS[-1][1],
    }


POSITIVE_INTERVALS = {
    3: (
        (65, 103, (107, 109, 113)),
        (104, 169, (173, 179, 181)),
        (170, 277, (281, 293, 307)),
        (278, 505, (509, 521, 523)),
        (506, 937, (941, 947, 953)),
        (938, 1785, (1789, 1801, 1811)),
        (1786, 3457, (3461, 3463, 3469)),
        (3458, 6777, (6781, 6791, 6793)),
        (6778, 13333, (13337, 13339, 13381)),
        (13334, 26413, (26417, 26423, 26437)),
        (26414, 52453, (52457, 52489, 52501)),
        (52454, 104389, (104393, 104399, 104417)),
        (104390, 208107, (208111, 208121, 208129)),
        (208108, 415197, (415201, 415213, 415231)),
        (415198, 829053, (829057, 829063, 829069)),
        (829054, 1656225, (1656229, 1656247, 1656257)),
    ),
    5: (
        (65, 97, (103, 107, 109)),
        (98, 157, (163, 167, 181)),
        (158, 265, (271, 277, 283)),
        (266, 481, (487, 491, 499)),
        (482, 901, (907, 911, 919)),
        (902, 1717, (1723, 1733, 1747)),
        (1718, 3325, (3331, 3343, 3347)),
        (3326, 6445, (6451, 6469, 6491)),
        (6446, 12665, (12671, 12697, 12703)),
        (12666, 25081, (25087, 25097, 25111)),
        (25082, 49817, (49823, 49831, 49843)),
        (49818, 99127, (99133, 99139, 99191)),
        (99128, 197561, (197567, 197569, 197599)),
        (197562, 394117, (394123, 394129, 394187)),
        (394118, 786943, (786949, 786959, 786979)),
        (786944, 1572077, (1572083, 1572091, 1572097)),
    ),
}

POSITIVE_LOCAL = {
    3: {
        5: 7, 7: 11, 8: 13, 9: 11, 10: 17, 11: 13, 12: 13,
        13: 17, 15: 17, 16: 17, 17: 19, 18: 29, 19: 23, 20: 29,
        21: 23, 22: 29, 23: 29, 24: 29, 25: 29, 26: 37, 27: 29,
        28: 29, 29: 31, 30: 37, 31: 37, 32: 37, 33: 37, 34: 41,
        35: 37, 36: 37, 37: 41, 38: 53, 39: 41, 40: 41, 41: 43,
        42: 53, 43: 47, 44: 53, 45: 47, 46: 53, 47: 53, 48: 53,
        49: 53, 50: 61, 51: 53, 52: 53, 53: 59, 54: 61, 55: 59,
        56: 61, 57: 59, 58: 73, 59: 61, 60: 61, 61: 67, 62: 73,
        63: 67, 64: 73,
    },
    5: {
        5: 11, 7: 11, 8: 11, 9: 13, 10: 11, 11: 13, 12: 19,
        13: 17, 14: 23, 15: 19, 16: 19, 17: 19, 18: 19, 19: 23,
        20: 23, 21: 31, 22: 23, 23: 29, 24: 31, 25: 29, 26: 43,
        27: 31, 28: 31, 29: 31, 30: 31, 31: 37, 32: 43, 33: 37,
        34: 43, 35: 37, 36: 43, 37: 41, 38: 47, 39: 43, 40: 43,
        41: 43, 42: 43, 43: 47, 44: 47, 45: 61, 46: 47, 47: 53,
        48: 67, 49: 53, 50: 59, 51: 61, 52: 59, 53: 59, 54: 67,
        55: 59, 56: 59, 57: 61, 58: 59, 59: 61, 60: 67, 61: 67,
        62: 71, 63: 67, 64: 67,
    },
}

POSITIVE_MODULAR = (
    (3, 4, 29, ((20, 1), (10, 0, 26, 1))),
    (5, 4, 37, ((11, 1), (25, 35, 20, 1))),
    (3, 6, 23, ((5, 1), (20, 3, 7, 9, 3, 1))),
    (3, 6, 37, ((16, 1), (20, 2, 1), (3, 35, 0, 1))),
    (5, 6, 31, ((2, 1), (24, 17, 19, 24, 5, 1))),
    (5, 6, 23, ((2, 1), (11, 7, 1), (3, 2, 1, 1))),
    (3, 14, 83, ((35, 1), (44, 53, 1),
                 (56, 24, 50, 70, 44, 38, 50, 57, 61, 24, 16, 1))),
)


def positive_newton_valuations(a, n, p):
    require(is_prime(p) and p > n and p != a, (a, n, p, "prime witness"))
    j = (p - a) // 2
    require(a + 2 * j == p and 1 <= j <= n, (a, n, p, "index"))
    for k in range(n + 1):
        coefficient = Fraction((-1) ** k * a * comb(n, k), a + 2 * k)
        require(valuation(coefficient, p) == (-1 if k == j else 0),
                (a, n, p, k, "positive exponent valuation"))
    return n + 1


def check_positive_intervals(a):
    previous = 64
    for u, v, primes in POSITIVE_INTERVALS[a]:
        require(u == previous + 1 and u <= v, (a, u, v, "coverage"))
        require(all(is_prime(p) for p in primes), (a, u, v, "primality"))
        require(primes == tuple(sorted(set(primes))), (a, u, v, "order"))
        indices = tuple((p - a) // 2 for p in primes)
        require(all(gcd(indices[i], indices[j]) == 1
                    for i in range(3) for j in range(i)), (a, u, v, "gcd"))
        low, high = min(indices), max(indices)
        require(u > 64 and u > high and (u - high) ** 2 > u,
                (a, u, v, "upper index bound"))
        require(v < 2 * low and min(primes) > v,
                (a, u, v, "strict prime and lower index bounds"))
        # For n>=65>a, all odd denominators a+2k<3p, so only p
        # can be divisible by p; and all binomial multipliers are units.
        require(a < u and 2 * v + a < 3 * min(primes),
                (a, u, v, "unique denominator multiple"))
        previous = v
    require(previous >= 1_000_000, (a, "analytic bridge gap"))
    return len(POSITIVE_INTERVALS[a]), previous


def check_positive_irreducibility():
    handled = {3: set(), 5: set()}
    valuation_checks = 0
    # If n<a, reversal is Eisenstein at the prime a.
    for a in (3, 5):
        for n in range(1, a):
            values = [valuation(c, a) for c in coefficients(n, a)]
            require(values[0] == 0 and min(values[1:]) >= 1 and values[-1] == 1,
                    (a, n, "reciprocal Eisenstein"))
            handled[a].add(n)
    # The one exceptional small case in Wei's all-degree proof.
    f, _ = primitive_polynomial(3, 3)
    shifted = [sum(f[k] * comb(k, j) for k in range(j, 4)) for j in range(4)]
    require(shifted == [105, 189, 135, 35], "Cubic translation")
    require(valuation(shifted[0], 3) == 1 and shifted[-1] % 3 != 0
            and all(c % 3 == 0 for c in shifted[:-1]), "Cubic Eisenstein")
    handled[3].add(3)
    for a, n, primes in (
        (3, 4, (11,)), (3, 5, (13,)), (3, 6, (7, 13)),
        (3, 7, (17,)), (3, 8, (19,)),
        (5, 5, (7, 11)), (5, 6, (17,)), (5, 7, (19,)),
        (5, 8, (11, 13)),
    ):
        possible = None
        for p in primes:
            valuation_checks += positive_newton_valuations(a, n, p)
            j = (p - a) // 2
            permitted = set() if j == n else {j, n - j}
            possible = permitted if possible is None else possible & permitted
        require(not possible, (a, n, "compatible factor degrees remain"))
        handled[a].add(n)
    require(all(handled[a] == set(range(1, 9)) for a in (3, 5)),
            "Small irreducibility coverage")
    return 16, valuation_checks


def check_positive_small():
    exceptions = {3: {6, 14}, 5: {6}}
    count = valuation_checks = 0
    for a in (3, 5):
        require(set(POSITIVE_LOCAL[a]) | exceptions[a] == set(range(5, 65)),
                (a, "small group coverage"))
        require(not (set(POSITIVE_LOCAL[a]) & exceptions[a]),
                (a, "duplicated small group"))
        for n, p in POSITIVE_LOCAL[a].items():
            j = (p - a) // 2
            require(2 <= min(j, n - j) and 2 * min(j, n - j) < n
                    and gcd(n, j) == 1, (a, n, p, "coprime cycles"))
            valuation_checks += positive_newton_valuations(a, n, p)
            count += 1
    expected = {
        (3, 4, 29): [1, 3], (5, 4, 37): [1, 3],
        (3, 6, 23): [1, 5], (3, 6, 37): [1, 2, 3],
        (5, 6, 31): [1, 5], (5, 6, 23): [1, 2, 3],
        (3, 14, 83): [1, 2, 11],
    }
    observed = {}
    for a, n, p, factors in POSITIVE_MODULAR:
        require(is_prime(p), (a, n, p, "modular prime"))
        f, _ = primitive_polynomial(n, a)
        require(f[-1] % p != 0, (a, n, p, "degree drop"))
        normalized = [monic(g, p) for g in factors]
        product = [1]
        for i, g in enumerate(normalized):
            require(irreducible(g, p), (a, n, p, "Rabin"))
            require(all(polynomial_gcd(g, h, p) == [1] for h in normalized[:i]),
                    (a, n, p, "squarefree"))
            product = multiply(product, g, p)
        require(product == monic(f, p), (a, n, p, "factor product"))
        observed[a, n, p] = sorted(len(g) - 1 for g in normalized)
    require(observed == expected, "Positive exponent modular cycle data")
    return count, valuation_checks, len(POSITIVE_MODULAR)


def check_positive_identities():
    identity_count = discriminant_count = 0
    for a in (3, 5):
        s = Fraction(a, 2)
        for n in range(1, 31):
            c = coefficients(n, a)
            gamma = sum(c)
            for j in range(n + 1):
                lhs = (-1) ** j * sum(c[k] * comb(k, j) for k in range(j, n + 1))
                rhs = gamma * Fraction((-1) ** j * a * comb(n, j), a + 2 * j)
                require(lhs == rhs, (a, n, j, "affine identity"))
                identity_count += 1
                derivative = ((j + 1) * c[j + 1] if j < n else 0) - (s + j) * c[j]
                target = -(n + s) * c[-1] if j == n else 0
                require(derivative == target, (a, n, j, "differential identity"))
        degrees = list(range(1, 13)) + ([20] if a == 5 else [])
        for n in degrees:
            f, denominator = primitive_polynomial(n, a)
            c = coefficients(n, a)
            expected = ((-1) ** (n * (n - 1) // 2) * s * (n + s) ** (n - 1)
                        * c[-1] ** (n - 2) * denominator ** (2 * n - 2))
            actual = discriminant_by_sylvester(f)
            require(expected.denominator == 1 and actual == expected,
                    (a, n, "independent discriminant"))
            if n % 2 == 0:
                representative = (-1) ** (n // 2) * a * (a + 2 * n)
                quotient = Fraction(actual, representative)
                require(quotient > 0
                        and isqrt(quotient.numerator) ** 2 == quotient.numerator
                        and isqrt(quotient.denominator) ** 2 == quotient.denominator,
                        (a, n, "discriminant square class"))
            discriminant_count += 1
    return identity_count, discriminant_count


def main():
    root = check_square_root()
    positive_rows = {a: check_positive_intervals(a) for a in (3, 5)}
    small_irreducibility, irreducibility_valuations = check_positive_irreducibility()
    small_groups, group_valuations, modular = check_positive_small()
    identities, discriminants = check_positive_identities()
    print(json.dumps({
        "status": "all exact finite checks passed",
        "parameters_a": [-1, 3, 5],
        "three_prime_rows": root["three_prime_rows"] + sum(x[0] for x in positive_rows.values()),
        "separate_square_root_prime_degree_endpoints": 16,
        "ordinary_small_local_witnesses": root["ordinary_small_local_witnesses"] + small_groups,
        "positive_exponent_small_irreducibility_cases": small_irreducibility,
        "coefficient_valuation_checks": root["coefficient_valuation_checks"] + irreducibility_valuations + group_valuations,
        "modular_factorizations": root["modular_factorizations"] + modular,
        "affine_identity_coefficient_checks": root["affine_identity_coefficient_checks"] + identities,
        "independent_discriminant_checks": root["independent_discriminant_checks"] + discriminants,
        "analytic_range_begins": 1_000_000,
        "finite_interval_coverage_ends": {
            "-1": INTERVALS[-1][1], "3": positive_rows[3][1], "5": positive_rows[5][1]
        },
    }, indent=2))


if __name__ == "__main__":
    main()
