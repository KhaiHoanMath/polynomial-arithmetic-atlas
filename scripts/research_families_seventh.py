#!/usr/bin/env python3
"""Exact staircase-tail certificates, including unbounded positive k, d <= 3.

The infinite conclusions use the written proof and the cited published
Laguerre and prime-interval theorems. This script proves the whole finite
bridge, checks the algebra independently, and exhaustively reproduces the
exception table. It performs no factorization or Galois-group calls and
does not use network access or website downloads.
"""

import json
from functools import cache
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, isqrt, lcm, prod
from pathlib import Path

from research_wronskian_two_sixth import (
    derivative, discriminant, gcd_poly, hermite, irreducible, multiply,
    prime, valuation,
)


ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = ROOT / "content/named-updates/2026-12-08-seventh/families-staircase-certificates.json"
ALTERNATING = {
    (4, 8), (5, 8), (4, 9), (5, 9), (8, 16), (9, 16),
    (12, 24), (13, 24), (12, 25), (13, 25), (16, 32), (17, 32),
}
SCALES = (1, 2, -1, -2)


def coefficients(d, a):
    # Recursively form the tail products, avoiding factorial-sized division.
    result = [0] * (d + 1)
    tail = 1
    for j in range(d, -1, -1):
        result[j] = (-1) ** (d - j) * comb(d, j) * tail
        tail *= 2 * j + a
    return result


@cache
def squareclass_factors(value):
    """Signed squareclass, using trial division only on the small input."""
    assert value
    result = {-1} if value < 0 else set()
    value = abs(value)
    p = 2
    while p * p <= value:
        while value % p == 0:
            result.symmetric_difference_update({p})
            value //= p
        p += 1
    if value > 1:
        result.symmetric_difference_update({value})
    return frozenset(result)


def evaluate(coeffs, x):
    value = 0
    for c in reversed(coeffs):
        value = value * x + c
    return value


def determinant(matrix):
    """Fraction-free Bareiss determinant with exact pivoting."""
    a = [row[:] for row in matrix]
    size = len(a)
    previous = 1
    sign = 1
    for k in range(size - 1):
        if not a[k][k]:
            pivot = next((r for r in range(k + 1, size) if a[r][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def wronskian_value(partition, x, physical=False):
    degrees = [partition[-1 - j] + j for j in range(len(partition))]
    polynomials = []
    for degree in degrees:
        if not physical:
            p = hermite(degree)
        else:
            p = [0] * (degree + 1)
            for r in range(degree // 2 + 1):
                p[degree - 2 * r] = (
                    (-1) ** r * factorial(degree) * 2 ** (degree - 2 * r)
                    // (factorial(r) * factorial(degree - 2 * r))
                )
        polynomials.append(p)
    matrix = []
    for order in range(len(degrees)):
        matrix.append([evaluate(p, x) for p in polynomials])
        polynomials = [derivative(p) for p in polynomials]
    denominator = prod(b - a for a, b in combinations(degrees, 2))
    if physical:
        denominator *= 2 ** sum(degrees)
    return determinant(matrix), denominator


def conjugate(partition):
    return tuple(sum(part >= j for part in partition) for j in range(1, partition[0] + 1))


def parameters(n, k):
    if (n - k) % 2:
        return 2 * k + 1, (n - k - 1) // 2, (k + 1) * (k + 2) // 2
    return -(2 * k + 1), (n + k) // 2, k * (k - 1) // 2


def check_wronskian_identities():
    # Independent defining determinants at more points than the degree.
    # Both Hermite conventions and conjugate partitions are included.
    count = 0
    for k in range(1, 5):
        for n in range(k, k + 4):
            partition = (n,) + tuple(range(k, 0, -1))
            a, d, power = parameters(n, k)
            q = coefficients(d, a)
            for transpose in (False, True):
                shape = conjugate(partition) if transpose else partition
                for physical in (False, True):
                    c = (2 if physical else 1) * (-1 if transpose else 1)
                    for x in range(sum(shape) + 1):
                        numerator, denominator = wronskian_value(shape, x, physical)
                        expected = x ** power * evaluate(q, c * x * x)
                        # Make the scaled residual monic. The forced X power
                        # is identical for a partition and its conjugate.
                        assert numerator * c ** d == denominator * expected, (
                            shape, physical, x, a, d,
                        )
                    count += 1

    # Euler-operator formula in every tail length, independently using the
    # Hermite recurrence rather than Laguerre coefficients.
    for k in range(1, 18):
        for n in range(k, k + 17):
            a, d, power = parameters(n, k)
            m = n + k
            h = hermite(m)
            denominator = prod(m - (2 * i - 1) for i in range(1, k + 1))
            core = k * (k - 1) // 2
            result = [0] * (len(h) + core)
            for j, value in enumerate(h):
                numerator = value * prod(j - (2 * i - 1) for i in range(1, k + 1))
                assert numerator % denominator == 0
                result[j + core] = numerator // denominator
            expected = [0] * (power + 2 * d + 1)
            expected[power::2] = coefficients(d, a)
            assert result == expected
    return count


def check_discriminants_and_ode():
    # A modest collection of exact resultant computations checks the
    # normalization in Schur's formula. The infinite formula is cited.
    total = 0
    for k in range(1, 18):
        for side in (-1, 1):
            a = side * (2 * k + 1)
            degrees = {2, 3, 4, k, k + 1}
            for d in sorted(degrees):
                if d < 2 or side < 0 and d < k:
                    continue
                q = coefficients(d, a)
                predicted = 2 ** (d * (d - 1) // 2) * prod(
                    j ** j * (2 * j + a) ** (j - 1) for j in range(1, d + 1)
                )
                assert discriminant(q) == predicted, (k, side, d)
                for j in range(d):
                    assert (j + 1) * (2 * j + a + 2) * q[j + 1] + (d - j) * q[j] == 0
                total += 1
    return total


def check_finite_kernel_bridge(data):
    certificates = {(item["k"], item["side"], item["d"]): item for item in data["frobenius"]}
    assert len(certificates) == len(data["frobenius"]) == 249
    local_count = frobenius_count = factor_count = 0
    seen = set()
    for k in range(1, 18):
        for side in ("minus", "plus"):
            a = (-1 if side == "minus" else 1) * (2 * k + 1)
            for d in range(max(k, 2) if side == "minus" else 2, 47):
                if side == "plus" and (k, d) == (10, 3):
                    continue
                q = coefficients(d, a)
                p = next((p for p in range(max(d, abs(a)) + 1, 2 * d + a - 1) if prime(p)), None)
                key = (k, side, d)
                if p is not None:
                    assert key not in certificates
                    t = (p - a) // 2
                    assert 0 < t < d and p > max(d, abs(a))
                    assert [valuation(value, p) for value in q] == [1] * t + [0] * (d + 1 - t)
                    h = [value % p for value in q[t:]]
                    assert h[0] and gcd_poly(h, derivative(h), p) == [1]
                    assert (2 * t) % p and p not in (2,)
                    local_count += 1
                    continue
                certificate = certificates[key]
                seen.add(key)
                p = certificate["p"]
                assert p % 8 == 1 and prime(p)
                factors = certificate["factors"]
                product = [1]
                for factor in factors:
                    assert factor[-1] == 1 and factor[0]
                    assert all(0 <= value < p for value in factor)
                    assert irreducible(factor, p)
                    product = [value % p for value in multiply(product, factor)]
                    factor_count += 1
                assert product == [value % p for value in q]
                assert gcd_poly(product, derivative(product), p) == [1]
                degrees = [len(factor) - 1 for factor in factors]
                exponent = lcm(*degrees)
                weight = sum(
                    degree for degree, factor in zip(degrees, factors)
                    if exponent // degree % 2
                    and pow((-1) ** degree * factor[0] % p, (p - 1) // 2, p) == p - 1
                )
                assert weight == certificate["weight"]
                assert 0 < weight < d or weight == d == 2
                assert all(pow(c % p, (p - 1) // 2, p) == 1 for c in SCALES)
                frobenius_count += 1
    assert seen == set(certificates)
    assert (local_count, frobenius_count, factor_count) == (1160, 249, 863)
    assert max(item["p"] for item in certificates.values()) == 521
    return local_count, frobenius_count, factor_count


def check_exception_table(data):
    exceptions = []
    tests = 0
    for side in ("minus", "plus"):
        for k in range(1, 18):
            a = (-1 if side == "minus" else 1) * (2 * k + 1)
            root_class = disc_class = frozenset()
            for d in range(1, 887):
                root_class ^= squareclass_factors(2 * d + a)
                disc_class ^= squareclass_factors(
                    (2 if (d - 1) % 2 else 1)
                    * (d if d % 2 else 1)
                    * ((2 * d + a) if (d - 1) % 2 else 1)
                )
                if d < 2 or side == "minus" and d < k:
                    continue
                if side == "plus" and (k, d) == (10, 3):
                    continue
                folded = "A" if side == "minus" and (k, d) in ALTERNATING else "S"
                assert (not disc_class) == (folded == "A")
                for c in SCALES:
                    scaled = root_class ^ (squareclass_factors(c) if d % 2 else frozenset())
                    group = ("E" if not scaled else "M" if folded == "S" and scaled == disc_class else "F") + folded
                    if group != "FS":
                        exceptions.append([side, k, d, c, group, prod(scaled), prod(disc_class)])
                    if d >= 36 or side == "plus":
                        assert group == "FS", (side, k, d, c, group)
                    tests += 1
    assert exceptions == data["exceptional_groups"]
    assert len(exceptions) == 109
    assert max(item[2] for item in exceptions) == 35
    assert len({tuple(row[:3] + [row[4]]) for row in exceptions}) == 53
    return tests


def check_positive_extension(data):
    certificates = {(item["k"], item["d"]): item for item in data["positive_extension_frobenius"]}
    assert len(certificates) == len(data["positive_extension_frobenius"]) == 24
    local = witnessed = factors_count = squareclasses = 0
    used = set()
    for k in range(18, 46):
        a = 2 * k + 1
        # Coefficient identity for this larger tail length, with the
        # positive-parity degrees independent of the finite certificates.
        for d in range(9):
            n = k + 1 + 2 * d
            m = n + k
            h = hermite(m)
            denominator = prod(m - (2 * i - 1) for i in range(1, k + 1))
            surviving = []
            for j in range(2 * k + 1, m + 1, 2):
                numerator = h[j] * prod(j - (2 * i - 1) for i in range(1, k + 1))
                assert numerator % denominator == 0
                surviving.append(numerator // denominator)
            assert surviving == coefficients(d, a)

        for d in range(2, 92):
            q = coefficients(d, a)
            p = next((p for p in range(max(d, a) + 1, 2 * d + a - 1) if prime(p)), None)
            if p is not None:
                assert (k, d) not in certificates
                t = (p - a) // 2
                assert 0 < t < d
                assert [valuation(value, p) for value in q] == [1] * t + [0] * (d + 1 - t)
                h = [value % p for value in q[t:]]
                assert h[0] and gcd_poly(h, derivative(h), p) == [1]
                local += 1
                continue
            certificate = certificates[k, d]
            used.add((k, d))
            p = certificate["p"]
            assert prime(p) and p % 8 == 1 and q[0] % p
            factors = certificate["factors"]
            product = [1]
            for factor in factors:
                assert factor[-1] == 1 and factor[0]
                assert all(0 <= value < p for value in factor)
                assert irreducible(factor, p)
                product = [value % p for value in multiply(product, factor)]
                factors_count += 1
            assert product == [value % p for value in q]
            assert gcd_poly(product, derivative(product), p) == [1]
            degrees = [len(factor) - 1 for factor in factors]
            exponent = lcm(*degrees)
            weight = sum(
                degree for degree, factor in zip(degrees, factors)
                if exponent // degree % 2
                and pow((-1) ** degree * factor[0] % p, (p - 1) // 2, p) == p - 1
            )
            assert weight == certificate["weight"]
            assert 0 < weight < d or weight == d == 2
            assert all(pow(c % p, (p - 1) // 2, p) == 1 for c in SCALES)
            witnessed += 1

        root_class = disc_class = frozenset()
        for d in range(1, 887):
            root_class ^= squareclass_factors(2 * d + a)
            disc_class ^= squareclass_factors(
                (2 if (d - 1) % 2 else 1)
                * (d if d % 2 else 1)
                * ((2 * d + a) if (d - 1) % 2 else 1)
            )
            if d < 2:
                continue
            assert disc_class
            for c in SCALES:
                scaled = root_class ^ (squareclass_factors(c) if d % 2 else frozenset())
                assert scaled and scaled != disc_class, (k, d, c)
                squareclasses += 1
    assert used == set(certificates)
    assert (local, witnessed, factors_count, squareclasses) == (2496, 24, 45, 99120)
    assert max(item["p"] for item in certificates.values()) == 73
    assert max(item["d"] for item in certificates.values()) == 4
    assert 92 > 91 and 6 * 92 < 5 * (2 * 92 + 37 - 2)
    split = [k for k in range(18, 46) if isqrt(2 * k + 3) ** 2 == 2 * k + 3]
    assert split == [23, 39]
    return local, witnessed, factors_count, squareclasses


def check_boundaries_and_reducible_cases():
    # Analytic inputs are Nagura and Cullinan-Hajir; only their application
    # inequalities are checked here, using exact integers.
    assert 47 >= 25 and 47 > 35
    assert 6 * 47 <= 5 * (2 * 47 - 37)
    assert 131 * 887 < 125 * (2 * 887 - 37)

    split = []
    for side in ("minus", "plus"):
        for k in range(1, 18):
            if side == "minus" and k > 1:
                continue
            a = (-1 if side == "minus" else 1) * (2 * k + 1)
            for c in SCALES:
                value = (a + 2) * c  # Same squareclass as (a+2)/c.
                if value > 0 and isqrt(value) ** 2 == value:
                    split.append((side, k, c))
    assert split == [("minus", 1, -1), ("plus", 3, 1), ("plus", 11, 1)]

    assert coefficients(3, 21) == multiply([-15, 1], [1035, -66, 1])
    assert 1035 == 9 * 115 and 66 ** 2 - 4 * 1035 == 36 * 6
    assert squareclass_factors(115) not in (frozenset(), squareclass_factors(6))
    fields = {squareclass_factors(z) for z in (6, 115, 690)}
    assert all(squareclass_factors(15 * c) not in fields for c in SCALES)


def check_unbounded_small_degrees():
    """Uniform algebra and the finite group facts in the low-degree proof.

    Sympy is used only for polynomial expansion and exact resultants.
    No factorization, numerical roots, or Galois-group calculation occurs.
    Checking all odd residue classes modulo eight verifies the stated
    valuation conditions for every odd integer parameter, not a cutoff.
    """
    from sympy import Poly, discriminant as symbolic_discriminant, expand, symbols

    m, y, z, t, r, k = symbols("m y z t r k")
    q2 = y ** 2 - 2 * m * y + m * (m - 2)
    q3 = y ** 3 - 3 * m * y ** 2 + 3 * m * (m - 2) * y - m * (m - 2) * (m - 4)
    assert expand(q2.subs(m, 2 * k + 5) - sum(c * y ** j for j, c in enumerate(coefficients(2, 2 * k + 1)))) == 0
    assert expand(q3.subs(m, 2 * k + 7) - sum(c * y ** j for j, c in enumerate(coefficients(3, 2 * k + 1)))) == 0
    assert symbolic_discriminant(q2, y) == 8 * m
    assert expand(symbolic_discriminant(q3, y) - 864 * m ** 2 * (m - 2)) == 0
    assert expand(q3.subs(y, z + m) - (z ** 3 - 6 * m * z - 8 * m)) == 0
    assert expand(m * (m - 2) - ((m - 1) ** 2 - 1)) == 0
    assert expand(2 * (2 * r * (r + 1) - 1) + 3 - (2 * r + 1) ** 2) == 0
    a = m * (m - 2) * (m - 4)
    d = 864 * m ** 2 * (m - 2)
    assert expand(2 * a * d - (24 * m * (m - 2)) ** 2 * 3 * m * (m - 4)) == 0
    shifted = [
        -m ** 3 + 9 * m ** 2 - 17 * m + 1,
        6 * (m ** 2 - 4 * m + 1),
        3 * (m ** 2 - 8 * m + 5),
        4 * (5 - 3 * m), 3 * (5 - m), 6, 1,
    ]
    actual = Poly(q3.subs(y, (1 + t) ** 2), t)
    assert all(expand(actual.nth(j) - c) == 0 for j, c in enumerate(shifted))
    for residue in (1, 3, 5, 7):
        b = [int(c.subs(m, residue)) if hasattr(c, "subs") else c for c in shifted]
        assert b[0] % 4 == 0
        assert b[1] % 8 == 4
        assert b[2] % 4 == 2
        assert b[3] % 8 == 0 and b[4] % 2 == 0
        assert (b[5], b[6]) == (6, 1)
        assert 3 * residue * (residue - 4) % 4 == 3

    # The rational-root divisor argument is exhaustive, including signs.
    roots = []
    for divisor in (-8, -4, -2, -1, 1, 2, 4, 8):
        if (divisor - 1) % 3:
            continue
        root = (divisor - 1) // 3
        roots.append((root, Fraction(8 * root ** 3, divisor)))
    assert sorted(roots) == [(-3, 27), (-1, 4), (0, 0), (1, 2)]
    assert [value for _, value in roots if value >= 9 and value.denominator == 1 and value.numerator % 2] == [27]

    # Independently enumerate every S_3-invariant subspace of F_2^3.
    permutations3 = list(permutations(range(3)))
    def permute(vector, permutation):
        return sum(((vector >> j) & 1) << permutation[j] for j in range(3))

    invariant_subspaces = set()
    for mask in range(1, 256, 2):
        subspace = frozenset(vector for vector in range(8) if mask >> vector & 1)
        if any(a ^ b not in subspace for a in subspace for b in subspace):
            continue
        if all(permute(v, sigma) in subspace for v in subspace for sigma in permutations3):
            invariant_subspaces.add(subspace)
    assert invariant_subspaces == {
        frozenset({0}), frozenset({0, 7}),
        frozenset({0, 3, 5, 6}), frozenset(range(8)),
    }
    transpositions = [sigma for sigma in permutations3 if sum(sigma[i] == i for i in range(3)) == 1]
    assert len(transpositions) == 3
    lift_checks = 0
    for sigma in transpositions:
        fixed = next(i for i in range(3) if sigma[i] == i)
        for v in range(8):
            square_flip = v ^ permute(v, sigma)
            assert not (square_flip >> fixed & 1)
            assert square_flip != 7
            lift_checks += 1

    # The only possible internal sqrt(2)-twist is permutation parity;
    # its displayed map is a bijection on the entire signed group.
    elements = {(v, sigma) for v in range(8) for sigma in permutations3}
    def parity(sigma):
        return sum(sigma[i] > sigma[j] for i in range(3) for j in range(i + 1, 3)) % 2

    twist = lambda element: (element[0] ^ (7 if parity(element[1]) else 0), element[1])
    assert {twist(element) for element in elements} == elements
    assert all(twist(twist(element)) == element for element in elements)
    assert 4 * (3 - Fraction(1, 2)) == 10
    assert 4 * (Fraction(3, 4) + 2 * Fraction(3, 4)) == 9 < 10
    return len(invariant_subspaces), lift_checks, len(elements)


if __name__ == "__main__":
    data = json.loads(CERTIFICATE.read_text())
    determinants = check_wronskian_identities()
    discriminants = check_discriminants_and_ode()
    local, frobenius, factors = check_finite_kernel_bridge(data)
    squareclasses = check_exception_table(data)
    positive_local, positive_frobenius, positive_factors, positive_squares = check_positive_extension(data)
    check_boundaries_and_reducible_cases()
    invariant_subspaces, lift_checks, twist_elements = check_unbounded_small_degrees()
    print(
        f"Staircase Wronskian certificates passed: {determinants} defining "
        f"Wronskian identities in both normalizations and conjugate shapes; "
        f"{discriminants} exact discriminants; all {local + frobenius} small "
        f"cases ({local} local-prime and {frobenius} Frobenius witnesses, "
        f"{factors} independently certified factors); {squareclasses} signed "
        "squareclass decisions; exactly 109 exceptional normalization choices "
        "in 53 rows, none above folded degree 35; and every reducible boundary case."
    )
    print(
        "Positive-branch extension through k=45 passed: "
        f"all {positive_local + positive_frobenius} small kernel cases "
        f"({positive_local} local and {positive_frobenius} Frobenius witnesses, "
        f"{positive_factors} independently certified factors); "
        f"{positive_squares} further squareclass decisions; no smaller group "
        "in folded degree at least two, and exactly the additional split "
        "quadratics X^2-49 and X^2-81."
    )
    print(
        "Unbounded positive tail length, folded degrees 1, 2 and 3 passed: "
        "exact parameter identities and discriminants; every odd residue "
        "class modulo 8; the complete signed-divisor root calculation; "
        f"all {invariant_subspaces} invariant subspaces of the S_3 permutation module; "
        f"{lift_checks} transposition lifts; and the {twist_elements}-element signed twist."
    )
