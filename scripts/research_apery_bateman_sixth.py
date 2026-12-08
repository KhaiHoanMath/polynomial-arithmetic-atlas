#!/usr/bin/env python3
"""Exact certificates for fixed-cofactor Bateman towers and prime offsets.

The universal arguments are in content/named-updates/2026-12-08/
apery-bateman-{towers,offsets}.html. This script reconstructs the finite bridge
certificates, seed discriminants, and sample Newton/digit identities with exact
integer or rational arithmetic. A bounded check is not a proof of an infinite
family; those proofs are given in the accompanying chapter.
"""

from fractions import Fraction
from functools import lru_cache, reduce
from math import comb, gcd, isqrt

import sympy as sp


def prime_by_trial_division(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def valuation(n, p):
    assert n
    n = abs(n)
    answer = 0
    while n % p == 0:
        n //= p
        answer += 1
    return answer


def digit_sum(n, p):
    answer = 0
    while n:
        n, r = divmod(n, p)
        answer += r
    return answer


def factorial_valuations(n, p):
    result = [0] * (n + 1)
    for j in range(1, n + 1):
        result[j] = result[j - 1] + valuation(j, p)
    return result


def bateman_valuations(n, p):
    v = factorial_valuations(2 * n, p)
    return [v[n + j] - v[n - j] - 3 * v[j] for j in range(n + 1)]


def apery_valuations(n, p, nu):
    v = factorial_valuations(2 * n, p)
    return [2 * (v[n] - v[j] - v[n - j])
            + nu * (v[n + j] - v[j] - v[n]) for j in range(n + 1)]


def lower_hull(points):
    hull = []
    for c in points:
        while len(hull) > 1:
            a, b = hull[-2:]
            if (b[0] - a[0]) * (c[1] - b[1]) > (
                    b[1] - a[1]) * (c[0] - b[0]):
                break
            hull.pop()
        hull.append(c)
    return hull


def denominator_divisor(hull):
    denominators = [(b[0] - a[0]) // gcd(b[0] - a[0], b[1] - a[1])
                    for a, b in zip(hull, hull[1:])]
    return reduce(gcd, denominators)


def tower_constants(m, p):
    H = 3 * digit_sum(m, p) - digit_sum(2 * m, p)
    B = (H - 1) // (p - 1)
    C = 0
    while p**(C + 1) <= H:
        C += 1
    K = B + C
    return H, B, C, K, m * p**K


def check_tower_identity(m, p, e):
    P, n = p**e, m * p**e
    H, B, C, K, _ = tower_constants(m, p)
    values = bateman_valuations(n, p)
    transformed = [(p - 1) * v + j for j, v in enumerate(values)]
    assert transformed[0] == 0 and transformed[n] == H
    for j, T in enumerate(transformed):
        assert T == 3 * digit_sum(j, p) + digit_sum(n - j, p) - digit_sum(n + j, p)
        assert T >= digit_sum(j, p)
        k, r = divmod(j, P)
        if r:
            base = 3 * digit_sum(k, p) + digit_sum(m - k, p) - digit_sum(m + k, p)
            rhs = base + (p - 1) * (e + valuation(m - k, p) - valuation(r, p)) + digit_sum(r, p)
            assert T == rhs
    original_hull = lower_hull(enumerate(values))
    sheared_hull = lower_hull(enumerate(transformed))
    assert [a[0] for a in original_hull] == [a[0] for a in sheared_hull]
    for j, T in sheared_hull[1:]:
        assert 1 <= T <= H
        assert j % p**max(e - B, 0) == 0
    for a, b in zip(sheared_hull, sheared_hull[1:]):
        assert 1 <= b[1] - a[1] <= H
    d = p**max(e - K, 0)
    assert denominator_divisor(original_hull) % d == 0
    return n + 1


def check_digit_bound():
    coefficient_checks = 0
    for p in (2, 3, 5, 7):
        for m in range(1, 17):
            for e in range(3):
                coefficient_checks += check_tower_identity(m, p, e)
    # These parameters also test cases where naive exact scaling of the
    # smaller Newton polygon fails. The proved digit bound still applies.
    for m, p, e in ((1094, 3, 1), (1094, 3, 2), (1563, 5, 1)):
        coefficient_checks += check_tower_identity(m, p, e)
    return coefficient_checks


BRIDGES = (
    (5, 0, 5, 5, None),
    (5, 1, 5, 5, 13),
    (5, 2, 3, 3, 43),
    (5, 3, 3, 9, 131),
    (5, 4, 3, 27, 401),
    (5, 5, 3, 81, 1213),
    (5, 6, 3, 243, 3643),
    (5, 7, 3, 729, 10909),
    (5, 8, 3, 2187, 32803),
    (7, 0, 7, 7, None),
    (7, 1, 3, 3, 19),
    (7, 2, 3, 9, 61),
    (7, 3, 3, 27, 181),
    (7, 4, 3, 81, 563),
    (7, 5, 3, 243, 1699),
    (7, 6, 3, 729, 5101),
    (7, 7, 3, 2187, 15307),
    (7, 8, 3, 6561, 45893),
)


def check_bridges():
    for m, e, p, g, q in BRIDGES:
        n = m * 3**e
        hull = lower_hull(enumerate(bateman_valuations(n, p)))
        assert denominator_divisor(hull) == g, (m, e, hull)
        if q is None:
            assert g == n
            continue
        assert prime_by_trial_division(q)
        assert n - g < q < n and 2 * q > n and q * q > 2 * n
        q_hull = lower_hull(enumerate(bateman_valuations(n, q)))
        assert q_hull[:2] == [(0, 0), (q, -1)]
    for m, T, expected in ((5, 8, (7, 3, 1, 4, 405)),
                            (7, 6, (5, 2, 1, 3, 189))):
        assert tower_constants(m, 3) == expected
        _, _, _, K, M = expected
        assert T**3 > M - 1
        x = (M - 1) * 3**(9 - K)
        assert x >= max(89693, 3**T)
    return len(BRIDGES)


def check_offset_stability_and_successors():
    stable = 0
    for p in (3, 5, 7, 11):
        for m in range(1, 30, 2):
            _, _, _, K, _ = tower_constants(m, p)
            for e in (K + 1, K + 2):
                N = m * p**e
                if N > 100000:
                    continue
                core = lower_hull(enumerate(bateman_valuations(N, p)))
                for a in range(1, (p - 1) // 2 + 1, 2):
                    extended = lower_hull(enumerate(bateman_valuations(N + a, p)))
                    assert extended == core + [(N + a, core[-1][1])]
                    stable += 1
    for m, e, p, g, q in BRIDGES:
        n = m * 3**e + 1
        if q is None:
            q = n - 1
        values = bateman_valuations(n, p)
        hull = lower_hull(enumerate(values))
        assert hull[-2][0] == n - 1 and hull[-1] == (n, hull[-2][1])
        assert denominator_divisor(hull[:-1]) == g
        assert g % 2 == 1 and 0 < n - q <= g
        assert prime_by_trial_division(q) and 2 * q > n and q*q > 2*n
        assert lower_hull(enumerate(bateman_valuations(n, q)))[:2] == [(0, 0), (q, -1)]
        binary_values = bateman_valuations(n, 2)
        if n % 4 == 0:
            assert denominator_divisor(lower_hull(enumerate(binary_values))) % 2 == 0
        else:
            assert n % 4 == 2
            assert all(binary_values[n - i] - binary_values[n] >= 2 for i in range(3, n + 1))
            ratio = Fraction(1)
            for i, residue in ((1, 2), (2, 3)):
                ratio *= Fraction(-(n - i + 1)**3, i * (2*n - i + 1))
                assert ratio.denominator % 2 == 1
                assert ratio.numerator * pow(ratio.denominator, -1, 4) % 4 == residue
    for m, T in ((5, 8), (7, 6)):
        _, _, _, K, M = tower_constants(m, 3)
        assert 9 > K and T**3 >= M
        assert (M - 1) * 3**(9 - K) + 1 >= max(89693, 3**T)
    return stable, len(BRIDGES)


@lru_cache(None)
def bateman_coefficients(n):
    result = [Fraction(1)]
    for j in range(1, n + 1):
        result.append(result[-1] * Fraction(-(n - j + 1) * (n + j), j**3))
    return tuple(result)


def bateman_mod(n, p):
    assert n < p
    result = [1]
    for j in range(1, n + 1):
        result.append(result[-1] * (-(n - j + 1) * (n + j)) * pow(j**3, -1, p) % p)
    return result


def apery_mod(n, p, nu):
    return [comb(n, j)**2 * comb(n + j, j)**nu % p for j in range(n + 1)]


def check_discriminants():
    x = sp.Symbol("x")
    expected = {
        2: Fraction(2**3 * 3),
        4: Fraction(2**10 * 5**3 * 7 * 31, 3),
        6: Fraction(2**5 * 3 * 7**5 * 11 * 120299947, 5),
    }
    for n, D in expected.items():
        f = sp.Poly(sum(sp.Rational(c.numerator, c.denominator) * x**j
                        for j, c in enumerate(bateman_coefficients(n))), x)
        assert Fraction(f.discriminant()) == D
    assert prime_by_trial_division(120299947)
    assert 120299947 % 16 == 11
    for m, modulus, residue in ((2, 8, 3), (4, 16, 5), (6, 16, 7)):
        numerator_factors = sp.factorint(expected[m].numerator)
        assert all(prime_by_trial_division(int(p)) for p in numerator_factors)
        assert all(p <= 2 * m + 1 or p % modulus != residue for p in numerator_factors)
    assert sp.discriminant(1 + 36 * x + 36 * x*x, x) == 1152 == 24**2 * 2
    return len(expected)


def check_bateman_offsets():
    instances = 0
    for m in (2, 4, 6, 8, 10):
        t = 1
        while 2**(t - 1) <= m:
            t += 1
        for q in range(2 * m + 3, 600):
            if q % 2**t != m + 1 or not prime_by_trial_division(q):
                continue
            n = q - m - 1
            values = bateman_valuations(n, q)
            assert values == [0] * (m + 1) + [1] * (n - m)
            assert lower_hull(enumerate(values)) == [(0, 0), (m, 0), (n, 1)]
            seed = bateman_mod(m, q)
            assert bateman_mod(n, q) == seed + [0] * (n - m)
            binary = denominator_divisor(lower_hull(enumerate(bateman_valuations(n, 2))))
            assert binary % 2**(valuation(n, 2) - 1) == 0
            assert binary > m
            assert n - m < q and (n - m) % 2 == 0
            instances += 1
    return instances


def check_apery_offsets():
    instances = 0
    for nu in (1, 2):
        for m in (2, 4, 6, 8, 10):
            t = 1
            while 2**(t - (nu == 2)) <= m:
                t += 1
            for p in range(2 * m + 3, 400):
                if p % 2**t != m + 1 or not prime_by_trial_division(p):
                    continue
                n = p - m - 1
                values = apery_valuations(n, p, nu)
                assert values == [0] * (m + 1) + [nu] * (n - m)
                assert lower_hull(enumerate(values)) == [(0, 0), (m, 0), (n, nu)]
                binary = denominator_divisor(lower_hull(enumerate(apery_valuations(n, 2, nu))))
                expected = 2**(valuation(n, 2) - (nu == 2))
                assert binary % expected == 0 and expected > m
                if nu == 1:
                    residue = [(-1)**j * comb(m + j, j)**2 * comb(m, j) % p
                               for j in range(m + 1)]
                else:
                    residue = apery_mod(m, p, 2)
                    D, B = (n - m) // 2, 2**(t - 1)
                    assert all(k % B for k in (m, D, D + m, 2 * D))
                assert apery_mod(n, p, nu) == residue + [0] * (n - m)
                if nu == 2 and m == 2:
                    assert p % 8 == 3
                    assert pow(2, (p - 1) // 2, p) == p - 1
                instances += 1
    return instances


def check_apery_quartic_offsets():
    """Combine the established local degree-four theorem with p == 7 mod 8."""
    instances = 0
    for p in range(7, 600, 8):
        if not prime_by_trial_division(p):
            continue
        n, D = p - 3, (p - 5) // 2
        assert n % 8 == 4 and D % 4 == 1
        possible = (1, 2, D, D + 1, D + 2, 2*D, 2*D + 1)
        assert all(k % 4 for k in possible)
        assert lower_hull(enumerate(apery_valuations(n, p, 2))) == [(0, 0), (2, 0), (n, 2)]
        assert apery_mod(n, p, 2) == apery_mod(2, p, 2) + [0] * (n - 2)
        instances += 1
    return instances


def quotient_ring_multiply(a, b, f, modulus):
    """Multiply in (Z/modulus Z)[X]/(f), whose leading term is a unit."""
    m = len(f) - 1
    result = [0] * (2 * m - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            result[i + j] = (result[i + j] + u * v) % modulus
    inverse = pow(f[m], -1, modulus)
    for k in range(2 * m - 2, m - 1, -1):
        quotient = result[k] * inverse % modulus
        for j in range(m + 1):
            result[k - m + j] = (result[k - m + j] - quotient * f[j]) % modulus
    return result[:m]


def quotient_ring_power(a, e, f, modulus):
    result = [1] + [0] * (len(f) - 2)
    while e:
        if e & 1:
            result = quotient_ring_multiply(result, a, f, modulus)
        a = quotient_ring_multiply(a, a, f, modulus)
        e //= 2
    return result


def quotient_ring_evaluate(coefficients, a, f, modulus):
    result = [0] * (len(f) - 1)
    for c in reversed(coefficients):
        result = quotient_ring_multiply(result, a, f, modulus)
        result[0] = (result[0] + c) % modulus
    return result


SEPARABLE_SEEDS = (
    # nu, m, p, defect coefficients in ascending order, residue degrees
    (1, 2, 7, (1, 5), (1, 1)),
    (2, 2, 7, (2, 0), (1, 1)),
    (1, 3, 11, (1, 10, 1), (1, 2)),
    (1, 4, 17, (4, 10, 3, 4), (1, 3)),
    (1, 5, 13, (8, 10, 3, 4, 9), (1, 2, 2)),
)


def check_separable_seeds():
    x = sp.Symbol("x")
    evaluations = 0
    for nu, m, p, expected_defect, expected_degrees in SEPARABLE_SEEDS:
        modulus = p*p
        f = [comb(m, j)**2 * comb(m + j, j)**nu % modulus for j in range(m + 1)]
        residue = sp.Poly(sum(c * x**j for j, c in enumerate(f)), x, modulus=p)
        assert sp.gcd(residue, residue.diff()).degree() == 0
        factors = residue.factor_list()[1]
        assert all(e == 1 for _, e in factors)
        assert tuple(sorted(h.degree() for h, _ in factors)) == expected_degrees
        X = [0, 1] + [0] * (m - 2)
        Xp = quotient_ring_power(X, p, f, modulus)
        R = quotient_ring_evaluate(f, Xp, f, modulus)
        assert all(c % p == 0 for c in R)
        defect = tuple(c // p for c in R)
        assert defect == expected_defect
        defect_polynomial = sp.Poly(sum(c * x**j for j, c in enumerate(defect)), x, modulus=p)
        assert sp.gcd(residue, defect_polynomial).degree() == 0
        for e in range(1, 4 if p == 7 else 3):
            P, n = p**e, m * p**e
            coefficients = [comb(n, j)**2 * comb(n + j, j)**nu % modulus
                            for j in range(n + 1)]
            assert all(c == (f[j // P] if j % P == 0 else 0)
                       for j, c in enumerate(coefficients))
            # Directly reduce F_(mP) modulo f and check valuation exactly one
            # at every residue root. This avoids assuming the lifting claim.
            direct = quotient_ring_evaluate(coefficients, X, f, modulus)
            XP = quotient_ring_power(X, P, f, modulus)
            composed = quotient_ring_evaluate(f, XP, f, modulus)
            assert direct == composed
            assert all(c % p == 0 for c in direct)
            quotient = sp.Poly(sum((c // p) * x**j for j, c in enumerate(direct)), x, modulus=p)
            assert sp.gcd(residue, quotient).degree() == 0
            evaluations += 1
    for m, p in ((3, 19), (4, 13), (5, 43)):
        seed = sp.Poly(sum(comb(m, j)**2 * comb(m + j, j) * x**j
                          for j in range(m + 1)), x, modulus=p)
        assert seed.degree() == m and seed.is_irreducible
    return len(SEPARABLE_SEEDS), evaluations


def check_even_local_factors():
    """Binary slopes and the modulus-16 root obstruction for A_(2*7^e)."""
    for e in range(6):
        n = 2 * 7**e
        assert n % 16 in (2, 14)
        values = apery_valuations(n, 2, 2)
        hull = lower_hull(enumerate(values))
        assert hull[-1][0] - hull[-2][0] == 2
        for a, b in zip(hull[:-2], hull[1:-1]):
            denominator = (b[0] - a[0]) // gcd(b[0] - a[0], b[1] - a[1])
            assert denominator % 2 == 0
        assert all(i + values[n - i] - values[n] >= 4 for i in range(8, n + 1))
        ratio, residues = Fraction(1), [1]
        for i in range(1, min(n, 7) + 1):
            ratio *= Fraction((n - i + 1)**2, i * (2 * n - i + 1))
            u = 2**i * ratio**2
            assert u.denominator % 2 == 1
            residues.append(u.numerator * pow(u.denominator, -1, 16) % 16)
        for u in range(1, 16, 2):
            assert sum(c * pow(u, i, 16) for i, c in enumerate(residues)) % 16 != 0
    return 6


def main():
    count = check_digit_bound()
    bridges = check_bridges()
    stable, successor_bridges = check_offset_stability_and_successors()
    discriminants = check_discriminants()
    bateman = check_bateman_offsets()
    apery = check_apery_offsets()
    quartic_offsets = check_apery_quartic_offsets()
    seeds, evaluations = check_separable_seeds()
    binary_towers = check_even_local_factors()
    print(f"Digit identities and tower divisor: {count} coefficient checks passed.")
    print(f"Complete towers: {bridges} exact finite bridges and both e >= 9 thresholds passed.")
    print(f"Fixed offsets: {stable} stable polygons, {successor_bridges} successor bridges and both successor thresholds passed.")
    print(f"Seed discriminants: {discriminants} exact Bateman values and the Apéry quadratic passed.")
    print(f"Prime offsets: {bateman} Bateman and {apery} Apéry exact instances passed.")
    print(f"Apéry quartic-block extension: {quartic_offsets} further prime offsets passed.")
    print(f"Separable seeds: {seeds} remainder/gcd certificates, {evaluations} direct tower evaluations, and three base reductions passed.")
    print(f"Even local factors: {binary_towers} binary polygons and all eight odd modulus-16 residues passed.")
    print("All sixth-continuation Apéry/Bateman certificates passed.")


if __name__ == "__main__":
    main()
