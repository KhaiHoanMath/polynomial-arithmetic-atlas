#!/usr/bin/env python3
"""Exact checks for the Bateman cofactor and successor theorems.

The unbounded proofs are in bateman-cofactors.html.  This verifier constructs
coefficients from factorials, checks local polygons and actual Hensel quotients,
and compares the claimed local invariants with exact rational discriminants.
"""

from argparse import ArgumentParser
from bisect import bisect_right
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import factorial, gcd, isqrt

import sympy as sp

X = sp.Symbol("X")


def vp_integer(n, p):
    if not n:
        raise ValueError("valuation of zero")
    n, v = abs(int(n)), 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vp(q, p):
    q = Fraction(q)
    return vp_integer(q.numerator, p) - vp_integer(q.denominator, p)


def factorial_valuation(n, p):
    v = 0
    while n:
        n //= p
        v += n
    return v


def coefficient_valuation(n, j, p):
    return (factorial_valuation(n + j, p)
            - factorial_valuation(n - j, p)
            - 3 * factorial_valuation(j, p))


@lru_cache(None)
def coefficients(n):
    return tuple(Fraction((-1) ** j * factorial(n + j),
                          factorial(n - j) * factorial(j) ** 3)
                 for j in range(n + 1))


@lru_cache(None)
def discriminant(n):
    if n < 2:
        return Fraction(1)
    f = sp.Poly.from_list(
        [sp.Rational(x.numerator, x.denominator)
         for x in reversed(coefficients(n))], X, domain="QQ")
    return Fraction(sp.discriminant(f))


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


def parameters(p, a, e):
    assert sp.isprime(p) and p > 2 and 1 <= a < p and e >= 1
    P, h = p ** e, (p ** e - 1) // (p - 1)
    delta = int(2 * a > p)
    b, c = (p - 1 - a, 2 * a - p + 1) if delta else (a, 0)
    return P, h, delta, b, c


def residue(q, modulus):
    q = Fraction(q)
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def unit_residue(q, p):
    return residue(Fraction(q) / Fraction(p) ** vp(q, p), p)


def is_square_qp(q, p):
    v = vp(q, p)
    return v % 2 == 0 and pow(unit_residue(q, p), (p - 1) // 2, p) == 1


def evaluate(cs, x, modulus):
    value = 0
    for a in reversed(cs):
        value = (value * x + a) % modulus
    return value


def check_newton_polygons():
    cases = identities = 0
    for p in list(sp.primerange(3, 40)):
        for a in range(1, p):
            for e in range(1, 7):
                P, h, delta, b, c = parameters(p, a, e)
                n = a * P
                if n > 2200:
                    continue
                vals = [coefficient_valuation(n, j, p) for j in range(n + 1)]
                for j in range(1, n + 1):
                    epsilon = int(j >= (p - a) * P)
                    expected = (e - vp_integer(j, p)
                                - factorial_valuation(j, p) + epsilon)
                    assert vals[j] == expected, (p, a, e, j)
                    identities += 1
                expected_hull = [(0, 0)]
                if delta and b:
                    expected_hull.append((b * P, -b * h))
                expected_hull.append((n, delta - a * h))
                assert lower_hull(vals) == expected_hull, (p, a, e)
                assert gcd(P, h) == 1
                if delta:
                    assert c % 2 == 0 and gcd(c * P, c * h - 1) == 1
                successor = [coefficient_valuation(n + 1, j, p)
                             for j in range(n + 2)]
                assert lower_hull(successor) == expected_hull + [
                    (n + 1, delta - a * h)]
                for j in range(2, n):
                    epsilon = int(j >= (p - a) * P)
                    eta = int(delta and j == (p - a) * P - 1)
                    expected = (e - vp_integer(j, p)
                                - factorial_valuation(j, p) + epsilon
                                + vp_integer(j + 1, p) - vp_integer(j - 1, p)
                                + eta)
                    assert successor[j] == expected, (p, a, e, j)
                cases += 1
    print(f"PASS: {cases} paired Newton polygons and {identities} coefficient identities")


def check_residual_coefficients():
    cases = 0
    for p in list(sp.primerange(3, 30)):
        for a in range(1, p):
            for e in (1, 2):
                P, h, delta, b, c = parameters(p, a, e)
                n = a * P
                if n > 180:
                    continue
                cs, seed = coefficients(n), coefficients(b)
                for k in range(b + 1):
                    actual = residue(cs[k * P] * p ** (k * h), p)
                    expected = residue(seed[k] * (-1) ** (k * h), p)
                    assert actual == expected, (p, a, e, k)
                if delta:
                    u_a = residue(cs[n] * p ** (a * h - 1), p)
                    u_b = residue(cs[b * P] * p ** (b * h), p)
                    quotient = u_a * pow(u_b, -1, p) % p
                    candidate = (-1) ** (b + 1) * c % p
                    assert pow(quotient * pow(candidate, -1, p) % p,
                               (p - 1) // 2, p) == 1
                cases += 1
    print(f"PASS: {cases} residual-polynomial and endpoint-unit computations")


def check_hensel_quotients():
    cases = [(3, 2, 2), (3, 2, 4), (5, 2, 2), (5, 3, 2),
             (5, 3, 3), (7, 3, 2), (7, 4, 1), (7, 5, 2),
             (11, 6, 1), (11, 5, 2)]
    for p, a, e in cases:
        P, h, delta, b, c = parameters(p, a, e)
        n, scaling = a * P, a * h - delta
        precision = scaling + e + 8
        modulus = p ** precision
        cs = coefficients(n + 1)
        integral = [residue(x * p ** scaling, modulus) for x in cs]
        derivative = [j * integral[j] % modulus for j in range(1, n + 2)]
        beta = pow(2, -1, p)
        for _ in range(precision.bit_length() + 2):
            beta = (beta - evaluate(integral, beta, modulus)
                    * pow(evaluate(derivative, beta, modulus), -1, modulus)) % modulus
        assert evaluate(integral, beta, modulus) == 0
        assert (2 * beta - 1) % (p ** e) == 0
        quotient = [0] * (n + 1)
        quotient[n] = integral[n + 1]
        for j in range(n, 0, -1):
            quotient[j - 1] = (integral[j] + beta * quotient[j]) % modulus
        assert (integral[0] + beta * quotient[0]) % modulus == 0
        scaled_H = [-beta * x % modulus for x in quotient]
        for j in range(1, n):
            epsilon = int(j >= (p - a) * P)
            bound = (e - vp_integer(j, p) - factorial_valuation(j, p)
                     + epsilon + scaling)
            assert bound >= 0
            assert scaled_H[j] % p ** bound == 0, (p, a, e, j, bound)
        original = coefficients(n)
        for k in range(a + 1):
            j = k * P
            epsilon = int(j >= (p - a) * P)
            val = -k * h + epsilon
            scale_j = scaling + val
            actual = scaled_H[j] // p ** scale_j % p
            expected = residue(original[j] / Fraction(p) ** val, p)
            assert actual == expected, (p, a, e, j)
    print(f"PASS: {len(cases)} actual unit-root quotients, including exponents through four")


def check_prime_witnesses():
    triples = [
        (2, 3, 5), (2, 5, 7), (2, 7, 11), (2, 9, 11),
        (2, 11, 13), (2, 13, 17), (2, 17, 19), (2, 19, 23), (2, 23, 29),
        (3, 5, 11), (3, 7, 17), (3, 11, 23), (4, 5, 17), (4, 7, 23)]
    for a, P, q in triples:
        assert sp.isprime(q) and (a - 1) * P < q < a * P
    for a, P, q in [(3, 5, 13), (3, 7, 17), (3, 11, 29)]:
        assert sp.isprime(q) and (a - 1) * P + 1 < q < a * P + 1
    expected = {(a, P) for a, P, q in triples}
    actual = set()
    for a in range(2, 7):
        for p in sp.primerange(a + 1, 26):
            for e in range(1, 6):
                P = int(p) ** e
                if (a - 1) * P < 25:
                    actual.add((a, P))
    assert expected == actual
    print("PASS: complete finite prime-interval bridge")


def check_uniform_cofactor_bound():
    """Prove the finite part with an exact Eratosthenes sieve, not samples."""
    limit = 3_000_000
    sieve = bytearray(b"\1") * (limit + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p:limit + 1:p] = b"\0" * ((limit - p * p) // p + 1)
    primes = [n for n in range(2, limit + 1) if sieve[n]]
    gaps = [(r, s - r) for r, s in zip(primes, primes[1:])
            if 127 <= r < 2_898_239]
    assert len(gaps) == 209_958
    assert gaps[0] == (127, 4) and gaps[-1] == (2_898_229, 10)
    assert all(gap * gap < r for r, gap in gaps)
    small = []
    for p in primes:
        if p < 3:
            continue
        if p >= 127:
            break
        P = p
        while P < 127:
            for a in range(2, min(p - 1, 126 // P + 1) + 1):
                for eta in (0, 1):
                    if eta and a % 2 == 0:
                        continue
                    x = (a - 1) * P + eta
                    if x >= 127:
                        continue
                    q = primes[bisect_right(primes, x)]
                    assert x < q < a * P + eta
                    small.append((a, p, P, eta, q))
            P *= p
    assert len(small) == 123
    digest = sha256("\n".join(",".join(map(str, row))
                             for row in small + gaps).encode()).hexdigest()
    assert digest == "5e24a1d2017d70f8eaccebe8978f296a6c117d4b231b6ea45d014d42e0a48e7f"
    # Exact rational upper bound for exp(1): sum through 1/3! plus its tail.
    upper_e = sum((Fraction(1, factorial(j)) for j in range(4)), Fraction(0))
    upper_e += Fraction(1, factorial(4)) / (1 - Fraction(1, 5))
    assert upper_e == Fraction(87, 32)
    for k, bound in [(14, 2_898_240), (19, 468_991_632),
                     (28, 1_800_000 ** 2 - 1), (30, 3_920_000 ** 2 - 1)]:
        assert upper_e ** k < bound
    assert 1700 ** 2 < 2_898_239 and 21657 ** 2 > 468_991_632
    assert 111 * 14 ** 2 == 21756 and 1700 * 99 > 21757
    assert 5000 * 19 ** 2 > 1_800_000
    assert 5000 * 28 ** 2 == 3_920_000
    assert 5000 * 30 ** 2 == 4_500_000
    print(f"PASS: {len(gaps)} prime gaps, {len(small)} small windows, "
          "and the exact inequalities for every cofactor through4,500,000")
    print("Prime-interval certificate SHA-256:", digest)


def squareclass_candidate(p, a, e):
    P, h, delta, b, c = parameters(p, a, e)
    if delta:
        return (Fraction(p) ** (b * e + 1)
                * (-1) ** (b * (P - 1) // 2 + c // 2 + b + 1)
                * c * discriminant(b))
    return (Fraction(p) ** (a * e)
            * (-1) ** (a * (P - 1) // 2) * discriminant(a))


def check_discriminants(extended):
    pairs = [(p, a, 1) for p in (3, 5, 7, 11, 13)
             for a in range(1, p) if a * p <= 35]
    pairs += [(3, 1, 2), (3, 2, 2), (5, 1, 2)]
    if extended:
        pairs += [(5, 2, 2), (5, 3, 2), (11, 5, 1), (11, 6, 1)]
    checks = 0
    for p, a, e in pairs:
        P, h, delta, b, c = parameters(p, a, e)
        n = a * P
        assert vp(discriminant(b), p) == 0
        candidate = squareclass_candidate(p, a, e)
        for shift in (0, 1):
            actual = discriminant(n + shift)
            expected = (n * e - (n - 1 + 2 * shift) * a * h
                        + delta * (c * P - 1 + 2 * shift))
            assert vp(actual, p) == expected, (p, a, e, shift)
            assert is_square_qp(actual / candidate, p), (p, a, e, shift)
            checks += 1
    print(f"PASS: {checks} exact rational discriminants and local squareclasses")


def check_examples():
    classes = [1, 1, 6, 1590, 3255, 124513095, 277892877570]
    for a in range(2, 7):
        quotient = discriminant(a) / classes[a]
        assert quotient > 0
        assert isqrt(quotient.numerator) ** 2 == quotient.numerator
        assert isqrt(quotient.denominator) ** 2 == quotient.denominator
    for p in sp.primerange(5, 1000):
        assert (pow(6, (p - 1) // 2, p) == p - 1) == (p % 24 in (7, 11, 13, 17))
    for p, a in [(5, 3), (7, 4), (7, 5), (11, 6)]:
        for e in range(1, 9):
            assert not is_square_qp(squareclass_candidate(p, a, e), p)
    for a, excluded in [(3, {53}), (5, {29, 103, 397})]:
        d = discriminant(a)
        actual = {int(p) for p in sp.factorint(d.numerator)
                  if p > 2 * a}
        assert actual == excluded
    print("PASS: all explicit symmetric-group examples and excluded seed primes")


def check_two_prime_powers():
    cases = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for u in range(1, 8):
            Q = p ** u
            if Q > 7000:
                continue
            for v in range(u):
                P, n = p ** v, Q + p ** v
                h_u, h_v = (Q - 1) // (p - 1), (P - 1) // (p - 1)
                vals = [coefficient_valuation(n, j, p) for j in range(n + 1)]
                assert lower_hull(vals) == [(0, 0), (Q, -h_u),
                                            (n, -h_u - h_v)]
                assert gcd(Q, h_u) == 1
                assert v == 0 or gcd(P, h_v) == 1
                assert Q % 2 == P % 2 == 1
                for j in range(n + 1):
                    assert vals[j] >= -factorial_valuation(j, p)
                cases += 1
            n = 2 * Q
            vals = [coefficient_valuation(n, j, p) for j in range(n + 1)]
            height = 2 - Q if p == 3 else -2 * ((Q - 1) // (p - 1))
            assert lower_hull(vals) == [(0, 0), (n, height)]
            denominator = Fraction(height, n).denominator
            assert denominator == (2 * Q if p == 3 else Q)
            cases += 1
    for n in range(2, 1026, 2):
        polygon = lower_hull([coefficient_valuation(n, j, 2)
                              for j in range(n + 1)])
        for (i, r), (j, s) in zip(polygon, polygon[1:]):
            denominator = Fraction(s - r, j - i).denominator
            assert denominator % 2 == 0 or (j - i == 2 and r == s)
    for n in range(2, 131, 4):
        cs = coefficients(n)
        monic = [residue(c / cs[-1], 4) for c in cs]
        assert monic == [0] * (n - 2) + [3, 2, 1]
        assert evaluate(monic, 1, 4) == evaluate(monic, 3, 4) == 2
    print(f"PASS: {cases} two-power Newton polygons and the even-factor obstruction")


def main():
    parser = ArgumentParser()
    parser.add_argument("--extended", action="store_true",
                        help="also check exact discriminants through degree76")
    args = parser.parse_args()
    check_newton_polygons()
    check_residual_coefficients()
    check_hensel_quotients()
    check_prime_witnesses()
    check_uniform_cofactor_bound()
    check_discriminants(args.extended)
    check_examples()
    check_two_prime_powers()


if __name__ == "__main__":
    main()
