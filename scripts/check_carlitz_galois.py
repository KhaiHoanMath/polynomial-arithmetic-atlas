#!/usr/bin/env python3
"""Exact, independent finite checks of the attached Carlitz Galois proof.

Code provenance: written from scratch for the 10 December 2026 audit by
the reviewing assistant. No implementation was copied/imported from the
attachment's verify_carlitz.py. This program uses only Python's standard
library. Mathematical formulas being checked are from Parts II and III
of the supplied Carlitz notes; the Carlitz coefficient recurrence is the
independent input used to reconstruct the polynomials.

These bounded checks test identities and transcription. The all-index
proof and the analytic gluing argument are audited in
literature/reviews/2026-12-10-carlitz/carlitz_galois.md;
they are not inferred from this program's finite range.
"""

import argparse
import json
from fractions import Fraction
from math import comb, factorial, isqrt
from pathlib import Path
from time import monotonic


def trim(a):
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def add(a, b, shift=0, multiplier=1, modulus=None):
    out = a + [0] * max(0, len(b) + shift - len(a))
    for i, coefficient in enumerate(b):
        out[i + shift] += multiplier * coefficient
    if modulus:
        out = [coefficient % modulus for coefficient in out]
    return trim(out)


def geometric_multiple(a, length, shift=0):
    """Multiply by q^shift (1+q+...+q^(length-1))."""
    if not a:
        return []
    out = [0] * (len(a) + length - 1)
    running = 0
    for i in range(len(out)):
        if i < len(a):
            running += a[i]
        if i >= length:
            running -= a[i - length]
        out[i] = running
    return [0] * shift + out


def next_carlitz_row(previous, n):
    return [
        add(
            geometric_multiple(previous[k], k + 1) if k < n - 1 else [],
            geometric_multiple(previous[k - 1], n - k, k) if k else [],
        )
        for k in range(n)
    ]


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def valuation(a, p):
    assert a
    exponent = 0
    while a % p == 0:
        a //= p
        exponent += 1
    return exponent


def lower_hull(points):
    hull = []
    for point in points:
        while len(hull) > 1 and (
            (hull[-1][1] - hull[-2][1]) * (point[0] - hull[-1][0])
            >= (point[1] - hull[-1][1]) * (hull[-1][0] - hull[-2][0])
        ):
            hull.pop()
        hull.append(point)
    return hull


def reduce_mod(polynomial, p):
    return [trim([coefficient % p for coefficient in row]) for row in polynomial]


def multiply_linear(polynomial, exponent, p):
    """Multiply a polynomial in T over F_p[q] by 1-q^exponent T."""
    return [
        add(
            polynomial[k] if k < len(polynomial) else [],
            polynomial[k - 1] if k else [],
            exponent,
            -1,
            p,
        )
        for k in range(len(polynomial) + 1)
    ]


def check_frobenius_identity(rows, n, p):
    """Check (1-q^p) C_n = D times the numerator in (A.3)."""
    r = n - p
    first = reduce_mod(rows[r], p)
    for i in range(p, p + r + 1):
        first = multiply_linear(first, i, p)
    second = [
        [0] * (p * k) + row for k, row in enumerate(reduce_mod(rows[r], p))
    ]
    for i in range(r + 1):
        second = multiply_linear(second, i, p)
    assert len(first) == len(second) == 2 * r + 1
    rhs = [add(a, b, p, -1, p) for a, b in zip(first, second)]
    for i in range(r + 1, p):
        rhs = multiply_linear(rhs, i, p)
    lhs = [add(row, row, p, -1, p) for row in rows[n]]
    assert lhs == rhs, (n, p, "Frobenius identity")


def quotient_coefficients(row, n):
    """Triangular reconstruction R=T^m sum a_k(q)(q^n T+T^-1)^(m-k)."""
    m = (n - 1) // 2
    reduced = row
    if n % 2 == 0:
        reduced = [row[0]]
        for k in range(1, n - 1):
            reduced.append(add(row[k], reduced[-1], n // 2, -1))
        assert add(row[-1], reduced[-1], n // 2, -1) == [0]
    quotient = []
    for k in range(m + 1):
        coefficient = reduced[k]
        for j in range(1, k // 2 + 1):
            coefficient = add(
                coefficient,
                quotient[k - 2 * j],
                n * j,
                -comb(m - k + 2 * j, j),
            )
        quotient.append(coefficient)
    # Reconstruct all T coefficients, including the upper reciprocal half.
    recovered = [[0] for _ in range(2 * m + 1)]
    for k, coefficient in enumerate(quotient):
        for j in range(m - k + 1):
            recovered[k + 2 * j] = add(
                recovered[k + 2 * j], coefficient, n * j, comb(m - k, j)
            )
    assert recovered == reduced, (n, "integral pair quotient")
    return quotient


def check_crossing_initial_form(quotient, n, p, d):
    """Recompute the full weighted initial form after q=varpi V, varpi^d=p.

    Substitute Z=p q^r w. Divide the initial form by its leading monomial.
    What remains must be w^2+(V^d-beta)w-beta*d/(r+d)*V^d.
    """
    r = n - p
    m = len(quotient) - 1
    s = r + d - 1
    beta = factorial(r - 1) * factorial(d - 1)
    beta = beta * pow(factorial(r + d - 1), -1, p) % p
    terms = []
    for k, coefficient in enumerate(quotient):
        for i, value in enumerate(coefficient):
            if not value:
                continue
            v = valuation(value, p)
            weight = d * v + i + (r + d) * (m - k)
            unit = ((-1) ** k * (value // p**v)) % p
            terms.append((weight, m - k, i + r * (m - k), unit))
    minimum = min(term[0] for term in terms)
    initial = [term for term in terms if term[0] == minimum]
    lead = [term for term in initial if term[1] == m - s + 1]
    assert len(lead) == 1
    _, _, lead_v, lead_coefficient = lead[0]
    normalized = {}
    for _, w_degree, v_degree, coefficient in initial:
        key = (w_degree - (m - s - 1), v_degree - lead_v)
        normalized[key] = (
            normalized.get(key, 0) + coefficient * pow(lead_coefficient, -1, p)
        ) % p
    normalized = {key: value for key, value in normalized.items() if value}
    expected = {
        (2, 0): 1,
        (1, d): 1,
        (1, 0): -beta % p,
        (0, d): -beta * d * pow(r + d, -1, p) % p,
    }
    assert normalized == expected, (n, p, d, normalized, expected)
    assert (-16 * beta**2 * d * r * pow((r + d) ** 2, -1, p)) % p
    assert d < p and r + d <= m < p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-max", type=int, default=40)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert args.n_max >= 10
    started = monotonic()
    counts = {
        "indices": [3, args.n_max],
        "integral_quotient_reconstructions": 0,
        "boundary_checks": 0,
        "admissible_n_p_pairs": 0,
        "exact_frobenius_identities": 0,
        "radial_polygon_checks": 0,
        "crossing_initial_forms": 0,
    }
    rows = {1: [[1]]}
    for n in range(2, args.n_max + 1):
        rows[n] = next_carlitz_row(rows[n - 1], n)
        if n < 3:
            continue
        m = (n - 1) // 2
        quotient = quotient_coefficients(rows[n], n)
        counts["integral_quotient_reconstructions"] += 1
        for k, coefficient in enumerate(quotient):
            e = k * (k + 1) // 2
            assert all(value == 0 for value in coefficient[:e])
            assert coefficient[e] == comb(n - 1, k)
            second = (n + 1) * comb(n - 1, k) - comb(n + 1, k + 1)
            if n % 2 == 0 and k == m:
                second -= comb(n - 1, m - 1)
            actual = coefficient[e + 1] if len(coefficient) > e + 1 else 0
            assert actual == second, (n, k, "second boundary coefficient")

        for p in range(n // 2 + 1, n):
            r = n - p
            if not is_prime(p) or not 1 <= r < m:
                continue
            counts["admissible_n_p_pairs"] += 1
            check_frobenius_identity(rows, n, p)
            counts["exact_frobenius_identities"] += 1
            for k, coefficient in enumerate(quotient):
                e = k * (k + 1) // 2
                assert valuation(coefficient[e], p) == int(k >= r)
                nonzero_indices = [
                    i - e for i, value in enumerate(coefficient) if value % p
                ]
                if r <= k < m:
                    assert nonzero_indices[0] == k - r + 1
                    assert coefficient[e + k - r + 1] % p == (-1) ** (k - r + 1) % p
                if k == m:
                    if n % 2 == 0:
                        assert nonzero_indices[0] == m - r + 1
                        assert coefficient[e + m - r + 1] % p == 2 * (-1) ** (m - r + 1) % p
                    else:
                        assert not nonzero_indices or nonzero_indices[0] >= p - r
                counts["boundary_checks"] += 1

            radii = {Fraction(2), Fraction(1, m - r)}
            for d in range(1, m - r + 1):
                radii.add(Fraction(1, d))
                if d < m - r:
                    radii.add((Fraction(1, d) + Fraction(1, d + 1)) / 2)
            for sigma in radii:
                values = [
                    min(
                        Fraction(valuation(value, p)) + i * sigma
                        for i, value in enumerate(coefficient)
                        if value
                    )
                    for coefficient in quotient
                ]
                target = [
                    k * (k + 1) * sigma / 2
                    + (0 if k < r else min(Fraction(1), (k - r + 1) * sigma))
                    for k in range(m)
                ] + [m * (m + 1) * sigma / 2 + 1]
                assert values == target, (n, p, sigma, "Gauss valuations")
                hull = lower_hull(list(enumerate(values)))
                slopes = []
                for (i, a), (j, b) in zip(hull, hull[1:]):
                    slopes.extend([(b - a) / (j - i)] * (j - i))
                expected = sorted(
                    [j * sigma for j in range(1, m + 1) if j != r]
                    + [r * sigma + 1]
                )
                assert slopes == expected, (n, p, sigma, "Newton polygon")
                counts["radial_polygon_checks"] += 1

            for d in range(1, m - r + 1):
                check_crossing_initial_form(quotient, n, p, d)
                counts["crossing_initial_forms"] += 1

        if n == 10:
            assert [sum(coefficient) for coefficient in quotient] == [
                1, 1012, 46824, 405328, 808336
            ]
    cubic = lambda x: (x**3 + 14 * x**2 + 8 * x + 18) % 19
    assert all(cubic(x) for x in range(19))
    assert cubic(0) == 18 and cubic(17) == 12
    quartic_descending = [1, -1012, 46824, -405328, 808336]
    assert [x % 19 for x in quartic_descending] == [1, 14, 8, 18, 0]
    counts["n10_mod19_factorization"] = "linear times irreducible cubic, squarefree"
    prime_table = {
        6:5, 7:5, 8:7, 9:7, 12:11, 13:11,
        14:13, 15:13, 16:13, 17:13, 18:17, 19:17,
        20:19, 21:19, 22:19, 23:19, 24:23, 25:23,
        26:23, 27:23, 28:23, 29:23, 30:29, 31:29,
        32:31, 33:31,
    }
    assert set(prime_table) == set(range(6, 34)) - {10, 11}
    for n, p in prime_table.items():
        m, r = (n - 1) // 2, n - p
        assert is_prime(p) and 1 <= r < m and 2 * (m - r + 1) > m
    counts["small_prime_table_entries"] = len(prime_table)
    counts["status"] = "PASS"
    counts["elapsed_seconds"] = round(monotonic() - started, 3)
    rendered = json.dumps(counts, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
