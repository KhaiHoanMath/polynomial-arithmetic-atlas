#!/usr/bin/env python3
"""Exact checks for the unbounded binary, ternary and quinary proof.

Uses only the Python standard library. The uniform theorem is proved in the
companion note; checking a finite interval does not establish periodicity.
"""

from fractions import Fraction
from math import comb, gcd


def trim(a, q):
    a = [x % q for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def mul(a, b, q):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % q
    return trim(out, q)


def remainder(a, b, q):
    a = trim(a, q)
    b = trim(b, q)
    assert b
    inverse = pow(b[-1], -1, q)
    while a and len(a) >= len(b):
        shift = len(a) - len(b)
        factor = a[-1] * inverse % q
        for i, x in enumerate(b):
            a[i + shift] = (a[i + shift] - factor * x) % q
        a = trim(a, q)
    return a


def resultant(a, b, q):
    a, b = trim(a, q), trim(b, q)
    if not a or not b:
        return 0
    value = 1
    while len(b) > 1:
        m, n = len(a) - 1, len(b) - 1
        if m < n:
            value = value * pow(-1, m * n, q) % q
            a, b = b, a
            continue
        r = remainder(a, b, q)
        if not r:
            return 0
        value = (
            value
            * pow(-1, m * n, q)
            * pow(b[-1], m - len(r) + 1, q)
        ) % q
        a, b = b, r
    return value * pow(b[0], len(a) - 1, q) % q


def falling(n, q):
    f = [1]
    for j in range(n):
        f = mul(f, [-j, 1], q)
    return f


def discriminant(f, q):
    n = len(f) - 1
    assert f[-1] == 1
    df = trim([i * f[i] for i in range(1, n + 1)], q)
    return pow(-1, n * (n - 1) // 2, q) * resultant(f, df, q) % q


def rational_resultant(f, g):
    """Euclidean resultant over Q, used for small integer-lift identities."""
    f, g = list(map(Fraction, f)), list(map(Fraction, g))
    value = Fraction(1)
    while len(g) > 1:
        m, n = len(f) - 1, len(g) - 1
        if m < n:
            value *= (-1) ** (m * n)
            f, g = g, f
            continue
        r = f[:]
        while r and len(r) >= len(g):
            shift = len(r) - len(g)
            scalar = r[-1] / g[-1]
            for i, c in enumerate(g):
                r[i + shift] -= scalar * c
            while r and r[-1] == 0:
                r.pop()
        if not r:
            return Fraction(0)
        value *= (-1) ** (m * n) * g[-1] ** (m - len(r) + 1)
        f, g = g, r
    return value * g[0] ** (len(f) - 1)


def binary_divmod(a, b):
    """Packed F2 polynomials: bit i is the coefficient of X^i."""
    quotient = 0
    assert b
    while a.bit_length() >= b.bit_length():
        shift = a.bit_length() - b.bit_length()
        quotient ^= 1 << shift
        a ^= b << shift
    return quotient, a


def binary_gcd(a, b):
    while b:
        a, b = b, binary_divmod(a, b)[1]
    return a


def binary_factor_count(f):
    """Count factors of a squarefree binary polynomial by degree splitting."""
    derivative = sum(
        ((f >> i) & 1) << (i - 1) for i in range(1, f.bit_length(), 2)
    )
    assert binary_gcd(f, derivative) == 1
    h, degree, count = 2, 1, 0
    while 2 * degree <= f.bit_length() - 1:
        squared = sum(((h >> i) & 1) << (2 * i)
                      for i in range(h.bit_length()))
        h = binary_divmod(squared, f)[1]
        factor = binary_gcd(h ^ 2, f)
        if factor != 1:
            factor_degree = factor.bit_length() - 1
            assert factor_degree % degree == 0
            count += factor_degree // degree
            f, rem = binary_divmod(f, factor)
            assert rem == 0
            h = binary_divmod(h, f)[1]
        degree += 1
    return count + (f != 1)


def formula(n):
    k, r = divmod(n, 3)
    assert n >= 5 and n % 2 == 1 and r in (1, 2)
    factor = -1 if k % 3 == 1 else 1
    exponent = k // 2 if r == 1 else (k + 1) // 2
    return pow(-1, exponent, 3) * factor % 3


def power_mod(a, exponent, modulus, q):
    out = [1]
    while exponent:
        if exponent % 2:
            out = remainder(mul(out, a, q), modulus, q)
        a = remainder(mul(a, a, q), modulus, q)
        exponent //= 2
    return out


def formula_five(n):
    k, r = divmod(n, 5)
    assert n >= 11 and n % 2 == 1 and r in (1, 2, 3, 4)
    ds = {
        1: [-k - 1, 0, 1],
        2: [2 * k, -1, 1],
        3: [-2 * (k + 1), -1, 1],
        4: [k, 0, 1],
    }
    vs = {
        1: [0, 1],
        2: [1, 2, 1],
        3: [0, 1, -2, 1],
        4: [1, 0, -2, 0, 1],
    }
    d = [x % 5 for x in ds[r]]
    w = [0, 1, 0, -2, 0, 1]
    value = remainder(mul(vs[r], power_mod(w, k, d, 5), 5), d, 5)
    value += [0] * (2 - len(value))
    a, b = (1 - value[0]) % 5, -value[1] % 5
    norm = (a * a - d[1] * a * b + d[0] * b * b) % 5
    return (
        pow(-1, (n - 1) // 2 + k + r - 1, 5) * pow(r, n, 5) * norm
    ) % 5


def accepted_five(n):
    k, r = divmod(n, 5)
    assert n % 2 == 1 and r in (1, 2, 3, 4)
    if r == 1:
        return k % 20 in (6, 8, 12, 18)
    if r == 2:
        return (
            k % 5 in (0, 2)
            or (k % 5 == 3 and k % 4 == 3)
            or (k % 5 == 4 and k % 4 == 1)
            or (k % 5 == 1 and k % 24 in (1, 3, 13, 17, 21, 23))
        )
    if r == 3:
        return (
            k % 5 in (2, 4)
            or (k % 5 in (0, 1) and k % 4 == 0)
            or (k % 5 == 3 and k % 24 in (4, 8, 12, 14, 16, 18))
        )
    return k % 20 in (1, 3, 11, 17)


def translated(f, a, q):
    """f(a-X), independently expanded by the binomial theorem."""
    out = [0] * len(f)
    for i, coefficient in enumerate(f):
        for j in range(i + 1):
            out[j] += coefficient * comb(i, j) * pow(a, i - j) * (-1) ** j
    return trim(out, q)


EXPECTED = {
    1: 1, 5: 1, 7: 2, 11: 1, 13: 2, 17: 2,
    19: 2, 23: 2, 25: 1, 29: 2, 31: 1, 35: 1,
}


def main():
    checked = 0
    for n in range(5, 438, 2):
        if n % 3 == 0:
            continue
        f = falling(n, 3)
        f[0] = (f[0] + 1) % 3
        exact = discriminant(f, 3)
        assert exact == formula(n) == EXPECTED[n % 36], (n, exact)
        assert all(sum(c * pow(x, i, 3) for i, c in enumerate(f)) % 3 == 1
                   for x in range(3))
        checked += 1
    assert {r for r, value in EXPECTED.items() if value == 2} == {
        7, 13, 17, 19, 23, 29
    }
    # The polynomial identities in the resultant computation, independently
    # reduced for every k modulo 6 allowed by the parity of n.
    for k in range(1, 37):
        r_value = 2 if k % 3 == 1 else 1
        if k % 2 == 0:
            assert (1 - pow(k, 2 * k, 3)
                    * pow(k + 1, k + 1, 3)) % 3 == r_value
        else:
            assert (1 - pow(-k - 1, 2 * k + 2, 3)
                    * pow(-k, k, 3)) % 3 == r_value
    translations = 0
    for q in (3, 5, 7):
        for n in range(3, 32, 2):
            f = falling(n, q)
            plus = f[:]
            plus[0] = (plus[0] + 1) % q
            minus = f[:]
            minus[0] = (minus[0] - 1) % q
            assert translated(plus, n - 1, q) == [(-x) % q for x in minus]
            translations += 1
    five_checked, five_hits = 0, 0
    for n in range(11, 610, 2):
        if n % 5 == 0:
            continue
        f = falling(n, 5)
        f[0] = (f[0] + 1) % 5
        exact = discriminant(f, 5)
        assert exact == formula_five(n) == formula_five(n + 600), (n, exact)
        assert (exact in (2, 3)) == accepted_five(n), (n, exact)
        five_checked += 1
        five_hits += exact in (2, 3)
    assert (five_checked, five_hits) == (240, 132)
    # Every monic quadratic algebra over F5, and every one of its elements:
    # the exact identity x^122=x^2 is the finite algebra behind period 120.
    algebra_checks = 0
    for d0 in range(5):
        for d1 in range(5):
            d = [d0, d1, 1]
            for a in range(5):
                for b in range(5):
                    x = [a, b]
                    assert power_mod(x, 122, d, 5) == power_mod(x, 2, d, 5)
                    algebra_checks += 1
    units = [n for n in range(1, 1800) if gcd(n, 1800) == 1]
    combined = sum(
        EXPECTED[n % 36] == 2 or accepted_five(n)
        for n in units
    )
    assert (combined, len(units)) == (372, 480)
    integer_discriminants = 0
    for m in range(1, 9):
        n = 2 * m + 1
        g = [0] * (n + 1)
        for j in range(m + 1):
            g[m + 1 + j] = comb(m, j)
        g[0] = 1
        derivative = [i * g[i] for i in range(1, len(g))]
        actual = (-1) ** m * rational_resultant(g, derivative)
        expected = (-1) ** m * n ** n - m ** m * (m + 1) ** (m + 1)
        assert actual == expected, (n, actual, expected)
        integer_discriminants += 1
    binary_checks = 0
    for n in range(7, 162, 2):
        m = (n - 1) // 2
        f = 1 << (m + 1)
        for _ in range(m):
            f = (f << 1) ^ f
        f ^= 1
        factors = binary_factor_count(f)
        assert (n - factors) % 2 == (n % 8 in (3, 5))
        binary_checks += 1
    all_three = sum(
        n % 8 in (3, 5) or EXPECTED[n % 36] == 2 or accepted_five(n)
        for n in units
    )
    assert all_three == 426
    print(f"PASS: {checked} independently computed discriminants; "
          f"12 residue classes; 36 quadratic-resultant values; "
          f"{translations} affine identities.")
    print(f"PASS: {five_checked} modulo-five discriminants and periodic "
          f"norm values; {five_hits} accepted classes; "
          f"{algebra_checks} quadratic-algebra identities; "
          f"{combined}/{len(units)} combined reduced classes.")
    print(f"PASS: {integer_discriminants} exact integer-lift discriminants; "
          f"{binary_checks} binary factor counts; "
          f"{all_three}/{len(units)} classes using all three primes.")


if __name__ == "__main__":
    main()
