#!/usr/bin/env python3
"""Exact certificates for all five Padé lines v=n-1,...,n+3.

Run with Python 3; no third-party packages are required.

The infinite irreducibility input is Jindal--Laishram, JNT 241 (2022),
Theorem 1.1, plus the even-degree positive-integral argument in the note.
The infinite group argument is proved in the note. This script certifies
the finite modular witnesses and Newton cases, and independently checks
the discriminant algebra. The factor lists are explicit certificate data;
no factorization or Galois-group library is trusted by this verifier.
"""

from fractions import Fraction
from math import comb, factorial, gcd, isqrt, prod


CERTIFICATES = [
    {'n': 4, 'beta': 0, 'q': 3, 'p': 17, 'factors': [[1, 10], [1, 6, 9, 16]]},
    {'n': 4, 'beta': 1, 'q': 3, 'p': 13, 'factors': [[1, 1], [1, 6, 5, 3]]},
    {'n': 4, 'beta': 2, 'q': 3, 'p': 13, 'factors': [[1, 8], [1, 3, 7, 1]]},
    {'n': 4, 'beta': 3, 'q': 3, 'p': 17, 'factors': [[1, 4], [1, 7, 2, 2]]},
    {'n': 4, 'beta': 4, 'q': 3, 'p': 17, 'factors': [[1, 11], [1, 4, 14, 6]]},
    {'n': 5, 'beta': 0, 'q': 2, 'p': 17, 'factors': [[1, 5, 16], [1, 3, 14, 10]]},
    {'n': 5, 'beta': 1, 'q': 2, 'p': 17, 'factors': [[1, 3], [1, 13], [1, 15], [1, 16, 2]]},
    {'n': 5, 'beta': 2, 'q': 2, 'p': 29, 'factors': [[1, 7, 13], [1, 28, 3, 15]]},
    {'n': 5, 'beta': 3, 'q': 2, 'p': 61, 'factors': [[1, 20, 9], [1, 20, 6, 7]]},
    {'n': 5, 'beta': 4, 'q': 2, 'p': 19, 'factors': [[1, 15, 2], [1, 11, 11, 4]]},
    {'n': 6, 'beta': 0, 'q': 5, 'p': 19, 'factors': [[1, 18], [1, 18, 2, 15, 3, 12]]},
    {'n': 6, 'beta': 0, 'q': 3, 'p': 31, 'factors': [[1, 15], [1, 22, 22], [1, 30, 5, 16]]},
    {'n': 6, 'beta': 1, 'q': 5, 'p': 17, 'factors': [[1, 2], [1, 6, 12, 9, 0, 1]]},
    {'n': 6, 'beta': 1, 'q': 3, 'p': 41, 'factors': [[1, 22], [1, 23, 6], [1, 38, 12, 38]]},
    {'n': 6, 'beta': 2, 'q': 5, 'p': 17, 'factors': [[1, 5], [1, 9, 15, 11, 0, 9]]},
    {'n': 6, 'beta': 2, 'q': 3, 'p': 19, 'factors': [[1, 17], [1, 3, 13], [1, 9, 0, 18]]},
    {'n': 6, 'beta': 3, 'q': 5, 'p': 29, 'factors': [[1, 8], [1, 17, 25, 25, 27, 19]]},
    {'n': 6, 'beta': 3, 'q': 3, 'p': 19, 'factors': [[1, 3], [1, 18, 9], [1, 14, 5, 14]]},
    {'n': 6, 'beta': 4, 'q': 5, 'p': 23, 'factors': [[1, 12], [1, 2, 16, 11, 13, 12]]},
    {'n': 6, 'beta': 4, 'q': 3, 'p': 31, 'factors': [[1, 22], [1, 4, 6], [1, 3, 21, 20]]},
    {'n': 7, 'beta': 0, 'q': 3, 'p': 19, 'factors': [[1, 9], [1, 15], [1, 17, 10], [1, 8, 10, 11]]},
    {'n': 7, 'beta': 1, 'q': 3, 'p': 61, 'factors': [[1, 9, 55], [1, 29, 38], [1, 18, 47, 38]]},
    {'n': 7, 'beta': 2, 'q': 3, 'p': 67, 'factors': [[1, 3], [1, 25], [1, 4, 23], [1, 31, 18, 21]]},
    {'n': 7, 'beta': 3, 'q': 3, 'p': 19, 'factors': [[1, 4, 11], [1, 7, 4], [1, 2, 3, 8]]},
    {'n': 7, 'beta': 4, 'q': 3, 'p': 19, 'factors': [[1, 0, 7], [1, 11, 2], [1, 9, 4, 8]]},
    {'n': 8, 'beta': 0, 'q': 5, 'p': 43, 'factors': [[1, 34], [1, 21, 28], [1, 9, 5, 36, 19, 35]]},
    {'n': 8, 'beta': 1, 'q': 5, 'p': 23, 'factors': [[1, 7, 13, 21], [1, 19, 5, 6, 12, 5]]},
    {'n': 8, 'beta': 2, 'q': 5, 'p': 47, 'factors': [[1, 10], [1, 39], [1, 41], [1, 37, 30, 25, 20, 31]]},
    {'n': 8, 'beta': 3, 'q': 5, 'p': 43, 'factors': [[1, 4], [1, 25, 6], [1, 16, 30, 24, 33, 38]]},
    {'n': 8, 'beta': 4, 'q': 5, 'p': 29, 'factors': [[1, 15], [1, 19], [1, 27], [1, 6, 15, 17, 23, 8]]},
    {'n': 9, 'beta': 0, 'q': 5, 'p': 41, 'factors': [[1, 11, 9], [1, 17, 36], [1, 12, 7, 9, 38, 2]]},
    {'n': 9, 'beta': 1, 'q': 5, 'p': 29, 'factors': [[1, 6], [1, 24, 6, 24], [1, 2, 9, 21, 25, 10]]},
    {'n': 9, 'beta': 2, 'q': 5, 'p': 41, 'factors': [[1, 32], [1, 24, 37, 22], [1, 2, 22, 40, 11, 39]]},
    {'n': 9, 'beta': 3, 'q': 5, 'p': 29, 'factors': [[1, 10, 6], [1, 11, 6], [1, 0, 13, 9, 3, 9]]},
    {'n': 9, 'beta': 4, 'q': 5, 'p': 73, 'factors': [[1, 3], [1, 68, 66, 17], [1, 46, 23, 67, 34, 11]]},
    {'n': 10, 'beta': 0, 'q': 7, 'p': 59, 'factors': [[1, 30, 9, 27], [1, 11, 9, 2, 32, 8, 1, 32]]},
    {'n': 10, 'beta': 1, 'q': 7, 'p': 53, 'factors': [[1, 4], [1, 18, 51], [1, 35, 12, 12, 47, 14, 4, 52]]},
    {'n': 10, 'beta': 2, 'q': 7, 'p': 43, 'factors': [[1, 22], [1, 28, 35], [1, 27, 31, 7, 32, 4, 13, 33]]},
    {'n': 10, 'beta': 3, 'q': 7, 'p': 29, 'factors': [[1, 11], [1, 27, 11], [1, 5, 7, 3, 9, 14, 21, 24]]},
    {'n': 10, 'beta': 4, 'q': 7, 'p': 43, 'factors': [[1, 36], [1, 36, 33], [1, 25, 0, 19, 27, 16, 22, 28]]},
    {'n': 11, 'beta': 0, 'q': 7, 'p': 31, 'factors': [[1, 13, 2], [1, 20, 15], [1, 26, 18, 15, 15, 26, 12, 13]]},
    {'n': 11, 'beta': 1, 'q': 7, 'p': 149, 'factors': [[1, 54, 56, 145, 70], [1, 78, 140, 74, 133, 132, 110, 79]]},
    {'n': 11, 'beta': 2, 'q': 7, 'p': 31, 'factors': [[1, 24], [1, 2, 12, 28], [1, 24, 26, 6, 30, 9, 0, 21]]},
    {'n': 11, 'beta': 3, 'q': 7, 'p': 43, 'factors': [[1, 1], [1, 11], [1, 34, 26], [1, 22, 31, 10, 28, 0, 30, 3]]},
    {'n': 11, 'beta': 4, 'q': 7, 'p': 67, 'factors': [[1, 14, 30, 22, 28], [1, 17, 1, 41, 26, 60, 22, 46]]},
    {'n': 12, 'beta': 0, 'q': 7, 'p': 41, 'factors': [[1, 10], [1, 20, 32], [1, 33, 31], [1, 40, 4, 9, 10, 33, 29, 22]]},
    {'n': 12, 'beta': 1, 'q': 7, 'p': 89, 'factors': [[1, 63, 82, 59, 19, 35], [1, 4, 19, 46, 35, 59, 70, 28]]},
    {'n': 12, 'beta': 2, 'q': 7, 'p': 29, 'factors': [[1, 17, 23, 16, 14, 14], [1, 6, 18, 23, 22, 20, 8, 27]]},
    {'n': 12, 'beta': 3, 'q': 7, 'p': 37, 'factors': [[1, 27], [1, 28, 22, 18, 34], [1, 14, 10, 25, 2, 32, 12, 3]]},
    {'n': 12, 'beta': 4, 'q': 7, 'p': 59, 'factors': [[1, 17], [1, 30], [1, 43], [1, 7, 47], [1, 36, 42, 7, 55, 45, 29, 4]]},
    {'n': 13, 'beta': 0, 'q': 7, 'p': 31, 'factors': [[1, 28, 22, 5, 5, 2, 12], [1, 17, 27, 26, 16, 22, 10, 9]]},
    {'n': 13, 'beta': 1, 'q': 7, 'p': 41, 'factors': [[1, 33], [1, 4, 7], [1, 28, 6, 28], [1, 35, 9, 39, 24, 11, 23, 30]]},
    {'n': 13, 'beta': 2, 'q': 7, 'p': 37, 'factors': [[1, 20], [1, 21, 11, 4, 16, 32], [1, 6, 24, 28, 32, 20, 0, 9]]},
    {'n': 13, 'beta': 3, 'q': 7, 'p': 97, 'factors': [[1, 10, 12], [1, 50, 15], [1, 93, 24], [1, 55, 74, 70, 86, 0, 7, 96]]},
    {'n': 13, 'beta': 4, 'q': 7, 'p': 37, 'factors': [[1, 1], [1, 36, 14, 8, 16, 35], [1, 36, 27, 15, 33, 33, 18, 24]]},
    {'n': 15, 'beta': 0, 'q': 11, 'p': 37, 'factors': [[1, 1], [1, 23], [1, 36, 14], [1, 17, 6, 30, 10, 5, 32, 30, 28, 9, 5, 18]]},
    {'n': 15, 'beta': 1, 'q': 11, 'p': 41, 'factors': [[1, 1], [1, 23], [1, 23, 10], [1, 29, 3, 28, 4, 23, 37, 40, 22, 32, 24, 13]]},
    {'n': 15, 'beta': 2, 'q': 11, 'p': 41, 'factors': [[1, 30], [1, 4, 22, 2], [1, 16, 38, 6, 32, 8, 11, 14, 21, 2, 2, 9]]},
    {'n': 15, 'beta': 3, 'q': 11, 'p': 131, 'factors': [[1, 30], [1, 53], [1, 25, 116], [1, 31, 92, 96, 73, 97, 110, 87, 18, 106, 84, 3]]},
    {'n': 15, 'beta': 4, 'q': 11, 'p': 67, 'factors': [[1, 14], [1, 38, 18, 4], [1, 32, 32, 13, 39, 41, 6, 7, 33, 55, 51, 6]]},
    {'n': 18, 'beta': 0, 'q': 11, 'p': 71, 'factors': [[1, 30], [1, 60, 3, 67, 35, 9, 66], [1, 21, 69, 62, 46, 0, 49, 49, 27, 39, 8, 25]]},
    {'n': 18, 'beta': 1, 'q': 11, 'p': 193, 'factors': [[1, 83, 19], [1, 154, 95, 24, 92, 53], [1, 105, 94, 144, 103, 99, 60, 116, 35, 9, 163, 52]]},
    {'n': 18, 'beta': 2, 'q': 11, 'p': 71, 'factors': [[1, 56], [1, 48, 42, 56, 20, 52, 27], [1, 43, 45, 51, 62, 67, 42, 60, 5, 25, 3, 38]]},
    {'n': 18, 'beta': 3, 'q': 11, 'p': 43, 'factors': [[1, 12, 34, 14, 38, 34, 3, 26], [1, 22, 40, 0, 37, 37, 7, 41, 34, 2, 10, 42]]},
    {'n': 18, 'beta': 4, 'q': 11, 'p': 197, 'factors': [[1, 101], [1, 137], [1, 56, 74, 146, 52, 110], [1, 102, 97, 68, 23, 158, 76, 131, 168, 24, 71, 86]]},
    {'n': 19, 'beta': 0, 'q': 11, 'p': 61, 'factors': [[1, 32], [1, 4, 39], [1, 5, 22], [1, 28, 35, 24], [1, 48, 31, 32, 40, 7, 56, 58, 34, 9, 55, 39]]},
    {'n': 19, 'beta': 1, 'q': 11, 'p': 173, 'factors': [[1, 107], [1, 25, 129, 39], [1, 54, 29, 104, 90], [1, 21, 171, 124, 73, 169, 112, 160, 81, 171, 152, 96]]},
    {'n': 19, 'beta': 2, 'q': 11, 'p': 43, 'factors': [[1, 19], [1, 5, 41], [1, 30, 35, 11, 42, 25], [1, 1, 12, 4, 42, 22, 17, 34, 29, 6, 29, 17]]},
    {'n': 19, 'beta': 3, 'q': 11, 'p': 67, 'factors': [[1, 48, 5, 49], [1, 22, 30, 37, 40, 55], [1, 13, 38, 4, 50, 12, 29, 1, 50, 42, 11, 20]]},
    {'n': 19, 'beta': 4, 'q': 11, 'p': 67, 'factors': [[1, 18], [1, 48, 6], [1, 31, 30, 41, 45, 1], [1, 5, 42, 7, 49, 51, 25, 2, 3, 65, 44, 38]]},
]


def prime(n):
    return n >= 2 and all(n % a for a in range(2, isqrt(n) + 1))


def prime_divisors(n):
    return [a for a in range(2, n + 1) if n % a == 0 and prime(a)]


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def subtract(a, b, p):
    return trim([((a[i] if i < len(a) else 0)
                  - (b[i] if i < len(b) else 0)) % p
                 for i in range(max(len(a), len(b)))])


def multiply(a, b, p):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] = (result[i + j] + x * y) % p
    return trim(result)


def remainder(a, b, p):
    a = trim([x % p for x in a])
    assert b != [0]
    inverse = pow(b[-1], -1, p)
    while a != [0] and len(a) >= len(b):
        shift = len(a) - len(b)
        scale = a[-1] * inverse % p
        for j, x in enumerate(b):
            a[shift + j] = (a[shift + j] - scale * x) % p
        trim(a)
    return a


def polynomial_gcd(a, b, p):
    while b != [0]:
        a, b = b, remainder(a, b, p)
    inverse = pow(a[-1], -1, p)
    return [(x * inverse) % p for x in a]


def power_mod(a, exponent, f, p):
    result = [1]
    a = remainder(a, f, p)
    while exponent:
        if exponent & 1:
            result = remainder(multiply(result, a, p), f, p)
        a = remainder(multiply(a, a, p), f, p)
        exponent //= 2
    return result


def irreducible_rabin(f, p):
    """Rabin's necessary and sufficient criterion in F_p[X]."""
    degree = len(f) - 1
    assert prime(p) and degree >= 1 and f[-1] == 1
    x = remainder([0, 1], f, p)
    powers = [x]
    for _ in range(degree):
        powers.append(power_mod(powers[-1], p, f, p))
    if powers[degree] != x:
        return False
    return all(polynomial_gcd(subtract(powers[degree // ell], x, p), f, p)
               == [1] for ell in prime_divisors(degree))


def coefficients(n, beta):
    denominator = factorial(n + beta - 1)
    return [comb(n, j) * factorial(2 * n + beta - j - 1) // denominator
            for j in range(n + 1)]


def valuation(a, p):
    assert a != 0
    value = 0
    while a % p == 0:
        a //= p
        value += 1
    return value


def verify_modular_certificates():
    seen = set()
    targets = {4: [3], 5: [2], 6: [5, 3], 7: [3], 8: [5], 9: [5],
               10: [7], 11: [7], 12: [7], 13: [7], 15: [11],
               18: [11], 19: [11]}
    for certificate in CERTIFICATES:
        n, beta, q, p = (certificate[key] for key in ('n', 'beta', 'q', 'p'))
        key = n, beta, q
        assert key not in seen
        seen.add(key)
        assert prime(p) and prime(q)
        factors = [list(reversed(g)) for g in certificate['factors']]
        factor_degrees = [len(g) - 1 for g in factors]
        assert factor_degrees.count(q) == 1
        assert all(gcd(q, degree) == 1 for degree in factor_degrees if degree != q)
        actual_product = [1]
        for factor in factors:
            assert irreducible_rabin(factor, p), (key, p, factor)
            actual_product = multiply(actual_product, factor, p)
        f = [a % p for a in coefficients(n, beta)]
        assert actual_product == f, (key, p, 'product')
        derivative = [(j * f[j]) % p for j in range(1, len(f))]
        assert polynomial_gcd(f, trim(derivative), p) == [1], (key, p, 'squarefree')
        if n >= 8:
            assert n < 2 * q and q <= n - 3
        elif n == 7:
            assert prime(n) and q <= n - 3
        elif n == 6:
            assert q in (5, 3)
        elif n == 5:
            assert prime(n) and q == 2 and q <= n - 3
        else:
            assert n == 4 and q == 3
    expected = {(n, beta, q) for n, qs in targets.items()
                for beta in range(5) for q in qs}
    assert seen == expected and len(seen) == 70
    return {(n, beta) for n, beta, _ in seen}


def verify_newton_cases():
    prime_windows = {
        14: 11, 16: 13, 17: 13,
        20: 17, 21: 17, 22: 17, 23: 17,
        24: 19, 25: 19, 26: 19,
        27: 23, 28: 23, 29: 23, 30: 23, 31: 23, 32: 23,
        33: 29, 34: 29, 35: 29, 36: 29,
    }
    covered = set()
    for n, q in prime_windows.items():
        assert prime(q) and 3 * q > 2 * n + 3 and q <= n - 3
        assert q * q > 2 * n + 3
        for beta in range(5):
            values = [valuation(a, q) for a in coefficients(n, beta)]
            floor_values = [(2 * n + beta - 1 - j) // q - j // q - (n - j) // q
                            for j in range(n + 1)]
            assert values == floor_values
            assert values[0] == 1
            assert all(value >= 1 for value in values[1:q])
            assert all(value == 0 for value in values[q:])
            covered.add((n, beta))
    assert len(covered) == 100
    # Boundary checks for the explicit linear inequalities in the infinite proof.
    assert 2 * 37 + 3 > 3 * 25
    assert 4 * 37 + 6 < 5 * (37 - 3)
    assert (2 * 37 + 3) ** 2 > 9 * (2 * 37 + 3)
    return covered


def odd_double_factorial(n):
    return prod(range(1, n + 1, 2))


def squareclass_representative(n, beta):
    sign = (-1) ** (n // 2)
    if beta == 0:
        return sign * (n if n % 2 else 2)
    if beta == 1:
        return sign * odd_double_factorial(2 * n - 1)
    if beta == 2:
        return sign * ((n + 1) // 2 if n % 2 else 1)
    if beta == 3:
        divisor = n + 2 if n % 2 else n + 1
        return sign * (odd_double_factorial(2 * n + 1) // divisor)
    assert beta == 4
    return sign * (n + 3 if n % 2 else 2 * (n + 1) * (n + 2))


def rational_square(x):
    x = Fraction(x)
    return (x > 0 and isqrt(x.numerator) ** 2 == x.numerator
            and isqrt(x.denominator) ** 2 == x.denominator)


def bareiss_determinant(matrix):
    matrix = [row[:] for row in matrix]
    size = len(matrix)
    if size == 0:
        return 1
    sign, previous = 1, 1
    for column in range(size - 1):
        pivot_row = next((row for row in range(column, size)
                          if matrix[row][column]), None)
        if pivot_row is None:
            return 0
        if pivot_row != column:
            matrix[column], matrix[pivot_row] = matrix[pivot_row], matrix[column]
            sign = -sign
        pivot = matrix[column][column]
        for row in range(column + 1, size):
            for j in range(column + 1, size):
                numerator = matrix[row][j] * pivot - matrix[row][column] * matrix[column][j]
                assert numerator % previous == 0
                matrix[row][j] = numerator // previous
            matrix[row][column] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def direct_discriminant(f):
    """Sylvester resultant and fraction-free elimination, independently of Schur."""
    n = len(f) - 1
    derivative = [j * f[j] for j in range(1, n + 1)]
    f_descending = list(reversed(f))
    derivative_descending = list(reversed(derivative))
    size = 2 * n - 1
    matrix = []
    for shift in range(n - 1):
        matrix.append([0] * shift + f_descending + [0] * (size - shift - n - 1))
    for shift in range(n):
        matrix.append([0] * shift + derivative_descending + [0] * (size - shift - n))
    return (-1) ** (n * (n - 1) // 2) * bareiss_determinant(matrix)


def verify_discriminants():
    for n in range(1, 201):
        for beta in range(5):
            parity_product = ((-1) ** (n // 2)
                              * prod(range(1, n + 1, 2))
                              * prod(2 * n + beta - j for j in range(2, n + 1, 2)))
            representative = squareclass_representative(n, beta)
            assert rational_square(Fraction(parity_product, representative)), (n, beta)
            if n <= 9:
                schur = prod(j ** j * (j - 2 * n - beta) ** (j - 1)
                             for j in range(2, n + 1))
                assert direct_discriminant(coefficients(n, beta)) == schur, (n, beta)
            if n >= 2:
                if beta == 0:
                    expected = n % 2 == 1 and isqrt(n) ** 2 == n
                elif beta in (1, 3):
                    expected = False
                elif beta == 2:
                    half = (n + 1) // 2
                    expected = n % 4 == 0 or (n % 2 == 1 and isqrt(half) ** 2 == half
                                              and isqrt(half) % 2 == 1)
                else:
                    test = n + 3 if n % 2 else 2 * (n + 1) * (n + 2)
                    expected = isqrt(test) ** 2 == test
                assert rational_square(representative) == expected, (n, beta)
    # The even beta=4 branch is n+1=a^2, not (n+1)/2=a^2.
    assert rational_square(squareclass_representative(48, 4))
    assert rational_square(squareclass_representative(13, 4))
    assert not rational_square(squareclass_representative(2, 2))
    for exponent in range(2, 10):
        assert rational_square(squareclass_representative(2 ** exponent, 2))
    for n, p in [(5, 11), (9, 13), (13, 17), (17, 23), (21, 29)]:
        assert prime(p) and n + 2 < p <= 2 * n + 1
        assert valuation(odd_double_factorial(2 * n + 1) // (n + 2), p) == 1


def main():
    modular = verify_modular_certificates()
    newton = verify_newton_cases()
    low = {(n, beta) for n in (2, 3) for beta in range(5)}
    assert not modular & newton and not modular & low and not newton & low
    assert modular | newton | low == {(n, beta) for n in range(2, 37) for beta in range(5)}
    verify_discriminants()
    print('Verified 70 squarefree modular certificates with independent Rabin tests.')
    print('Verified 100 bounded Newton cases and complete degree coverage below 37.')
    print('Verified 1,000 squareclass reductions and 45 independent Sylvester discriminants.')
    print('Checked the dyadic upper-neighbor boundary and the beta=4 Pell branch.')


if __name__ == '__main__':
    main()
