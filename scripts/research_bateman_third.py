#!/usr/bin/env python3
"""Exact checks for the unbounded Bateman theorems of 7 December 2026.

The all-degree arguments are in the companion proof; this script checks
their factorial algebra and the finite certificates without numerical roots.
Copyright 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
"""

from fractions import Fraction
from functools import lru_cache
from math import factorial, gcd, lcm
import warnings

from sympy import Poly, Symbol, discriminant, factorint, factor_list, isprime
from sympy.utilities.exceptions import SymPyDeprecationWarning

warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)
X = Symbol("X")


def vp_integer(a, p):
    a = abs(int(a))
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def vp(a, p):
    a = Fraction(a)
    return vp_integer(a.numerator, p) - vp_integer(a.denominator, p)


def factorial_valuation(n, p):
    answer = 0
    while n:
        n //= p
        answer += n
    return answer


def digit_sum(n, p):
    answer = 0
    while n:
        n, r = divmod(n, p)
        answer += r
    return answer


def coefficient_valuation(n, j, p):
    return (factorial_valuation(n + j, p)
            - factorial_valuation(n - j, p)
            - 3 * factorial_valuation(j, p))


@lru_cache(None)
def coefficients(n):
    return tuple(Fraction((-1)**j * factorial(n + j),
                          factorial(n - j) * factorial(j)**3)
                 for j in range(n + 1))


@lru_cache(None)
def rational_polynomial(n):
    return Poly.from_list(list(reversed(coefficients(n))), X, domain="QQ")


def primitive_polynomial(n):
    c = coefficients(n)
    denominator = lcm(*(v.denominator for v in c))
    integers = [int(v * denominator) for v in c]
    content = gcd(*integers)
    return Poly.from_list([v // content for v in reversed(integers)], X)


def lower_hull(points):
    result = []
    for point in points:
        while len(result) >= 2:
            a, b = result[-2:]
            if ((b[0] - a[0]) * (point[1] - b[1])
                    > (b[1] - a[1]) * (point[0] - b[0])):
                break
            result.pop()
        result.append(point)
    return result


def polynomial_power_mod(base, exponent, modulus):
    one = Poly(1, X, modulus=modulus.get_modulus())
    result = one
    while exponent:
        if exponent & 1:
            result = (result * base).rem(modulus)
        exponent >>= 1
        if exponent:
            base = (base * base).rem(modulus)
    return result


def rabin_irreducible(f, p):
    """Independently certify each finite-field factor returned by factor_list."""
    f = f.monic()
    degree = f.degree()
    x = Poly(X, X, modulus=p).rem(f)
    powers = {0: x}
    current = x
    for j in range(1, degree + 1):
        current = polynomial_power_mod(current, p, f)
        powers[j] = current
    assert (powers[degree] - x).rem(f).is_zero
    for prime in factorint(degree):
        assert f.gcd(powers[degree // int(prime)] - x).degree() == 0


def small_factor_certificates():
    records = [(4, 17, [1, 3]), (4, 59, [1, 1, 2]),
               (5, 17, [1, 1, 1, 2]),
               (6, 13, [1, 5]), (6, 19, [1, 2, 3]),
               (7, 89, [2, 5])]
    factors_checked = 0
    for n, p, degrees in records:
        assert isprime(p)
        f = primitive_polynomial(n)
        assert int(f.LC()) % p
        reduction = Poly(f.as_expr(), X, modulus=p)
        assert reduction.gcd(reduction.diff()).degree() == 0
        scalar, factors = factor_list(reduction)
        assert sorted(g.degree() for g, e in factors) == degrees
        product = Poly(int(scalar), X, modulus=p)
        for g, multiplicity in factors:
            assert multiplicity == 1
            rabin_irreducible(g, p)
            product *= g
            factors_checked += 1
        assert product == reduction
    return len(records), factors_checked


def check_prime_power(p, e):
    n = p**e
    h = (n - 1) // (p - 1)
    assert gcd(n, h) == 1
    values = [coefficient_valuation(n, j, p) for j in range(n + 1)]
    assert values[0] == 0 and values[n] == -h
    for j in range(1, n):
        assert values[j] == e - vp_integer(j, p) - factorial_valuation(j, p)
        excess = Fraction(digit_sum(j, p), p - 1) - Fraction(j, n * (p - 1))
        assert excess > 0
        assert vp_integer(j, p) + values[j] + Fraction(j * h, n) - e == excess
        assert values[j] + Fraction(j * h, n) > 0
    assert lower_hull(list(enumerate(values))) == [(0, 0), (n, -h)]
    if n <= 80:
        assert [vp(c, p) for c in coefficients(n)] == values
    if n <= 30:
        actual = vp(Fraction(discriminant(rational_polynomial(n))), p)
        assert actual == n * e - (n - 1) * h
    return n + 1


def check_even_tower(p, e):
    P = p**e
    n = (p - 1) * P
    h = (P - 1) // (p - 1)
    t = Fraction(P - 2, n)
    assert gcd(n, P - 2) == 1
    values = [coefficient_valuation(n, j, p) for j in range(n + 1)]
    assert values[0] == 0 and values[n] == 2 - P
    for j in range(1, n):
        k, r = divmod(j, P)
        vj = vp_integer(j, p)
        assert 0 <= k <= p - 2 and vj <= e
        if r == 0:
            expected = e + 1 - k * h
            excess = 1 - Fraction(k, p - 1)
        else:
            expected = e - factorial_valuation(r, p) + (1 - k * h if k else 0)
            excess = Fraction(digit_sum(r, p), p - 1) - Fraction(2 * r, P * (p - 1))
            if k:
                excess += 1 - Fraction(k, p - 1)
            assert digit_sum(r, p) > Fraction(2 * r, P)
        assert values[j] + vj == expected
        assert expected + j * t - e == excess > 0
        assert values[j] + j * t > 0
    assert lower_hull(list(enumerate(values))) == [(0, 0), (n, 2 - P)]
    expected_disc = n * e - (n - 1) * (P - 2)
    assert expected_disc % 2
    if n <= 80:
        assert [vp(c, p) for c in coefficients(n)] == values
    if n <= 30:
        assert vp(Fraction(discriminant(rational_polynomial(n))), p) == expected_disc
    return n + 1


def check_large_cycle():
    """Check all prime witnesses below 301, including the whole finite bridge."""
    cases = 0
    finite_bridge = [(8, 9, 5), (10, 13, 7), (14, 21, 11),
                     (22, 33, 17), (34, 45, 23), (46, 50, 29)]
    for left, right, q in finite_bridge:
        assert isprime(q)
        for n in range(left, right + 1):
            assert Fraction(n, 2) < q <= n - 3
    for n in range(8, 301):
        for q in range(n // 2 + 1, n - 2):
            if not isprime(q):
                continue
            assert q * q > 2 * n
            values = [coefficient_valuation(n, j, q) for j in range(n + 1)]
            assert values == [(n + j) // q - (n - j) // q - 3 * (j // q)
                              for j in range(n + 1)]
            assert all(v >= 0 for v in values[:q])
            assert values[q] == -1 and all(v >= -1 for v in values[q + 1:])
            assert lower_hull(list(enumerate(values)))[:2] == [(0, 0), (q, -1)]
            cases += 1
    return cases


def main():
    valuation_checks = prime_power_cases = even_tower_cases = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for e in range(1, 7):
            if p**e <= 1500:
                valuation_checks += check_prime_power(p, e)
                prime_power_cases += 1
        for e in range(7):
            if (p - 1) * p**e <= 1500:
                valuation_checks += check_even_tower(p, e)
                even_tower_cases += 1
    cycles = check_large_cycle()
    certificates, factors = small_factor_certificates()
    print(f"Bateman: {prime_power_cases} prime-power cases; {even_tower_cases} even towers; "
          f"{valuation_checks} factorial valuations; {cycles} prime-cycle polygons; "
          f"{certificates} finite reductions and {factors} Rabin-certified factors passed.")


if __name__ == "__main__":
    main()
