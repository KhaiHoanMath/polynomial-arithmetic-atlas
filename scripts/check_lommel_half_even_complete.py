#!/usr/bin/env python3
"""Exact checks and group selector for every even Lommel index at order 1/2.

Python standard library only.  The unbounded proof is in
content/named-updates/2026-12-10-important/lommel-half-even-complete.html.
The default run checks its finite inputs; --classify M additionally evaluates
the theorem's integer square tests for the degree-2M polynomial h_{2M}(X;1/2).
No polynomial factorization or Galois-group oracle is used.
"""

import argparse
import json
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path

from check_lobatto_complete import check_factorization, pgcd, prime


DATA = (Path(__file__).resolve().parents[1] / "content" / "named-updates"
        / "2026-12-10-important" / "lommel-half-even-certificates.json")


def factorial_valuation(n, p):
    answer = 0
    while n:
        n //= p
        answer += n
    return answer


def integer_valuation(n, p):
    assert n
    n = abs(n)
    answer = 0
    while n % p == 0:
        answer += 1
        n //= p
    return answer


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def reciprocal_fold(m):
    """Ascending coefficients of the monic reciprocal polynomial f_m(Y)."""
    assert m >= 1
    result = []
    for j in range(m + 1):
        k = m - j
        numerator = factorial(2*m + 2*k)
        denominator = 2**(2*k) * factorial(2*m - 2*k) * factorial(2*k)
        assert numerator % denominator == 0
        result.append((-1)**k * (numerator // denominator))
    assert result[-1] == 1
    return result


def norm(m):
    numerator = factorial(4*m)
    denominator = 2**(2*m) * factorial(2*m)
    assert numerator % denominator == 0
    return numerator // denominator


def determinant(matrix):
    """Fraction-free Bareiss determinant, with exact division checks."""
    a = [row[:] for row in matrix]
    size = len(a)
    if not size:
        return 1
    assert all(len(row) == size for row in a)
    sign = previous = 1
    for k in range(size - 1):
        if not a[k][k]:
            row = next((j for j in range(k + 1, size) if a[j][k]), None)
            if row is None:
                return 0
            a[k], a[row] = a[row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = pivot*a[i][j] - a[i][k]*a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign*a[-1][-1]


def discriminant(m):
    """Hankel determinant of the Newton sums: the explicit D_m of the proof."""
    f = reciprocal_fold(m)
    c = [1] + list(reversed(f[:-1]))
    sums = [m]
    for k in range(1, 2*m - 1):
        if k <= m:
            value = -sum(c[j]*sums[k-j] for j in range(1, k)) - k*c[k]
        else:
            value = -sum(c[j]*sums[k-j] for j in range(1, m + 1))
        sums.append(value)
    return determinant([[sums[i+j] for j in range(m)] for i in range(m)])


def sylvester_discriminant(f):
    """Independent determinant identity for the small verification bridge."""
    m = len(f) - 1
    if m == 1:
        return 1
    fd = list(reversed(f))
    gd = list(reversed([j*f[j] for j in range(1, m + 1)]))
    rows = []
    for shift in range(m - 1):
        rows.append([0]*shift + fd + [0]*(m - 2 - shift))
    for shift in range(m):
        rows.append([0]*shift + gd + [0]*(m - 1 - shift))
    return (-1)**(m*(m-1)//2) * determinant(rows)


def classify(m):
    d, n = discriminant(m), norm(m)
    assert d > 0 and not square(n)
    if square(d):
        quotient, group = f"A_{m}", f"(C2)^{m} semidirect A_{m}"
    elif square(n*d):
        quotient = f"S_{m}"
        group = f"H_{m}: total flip parity equals pair-permutation parity"
    else:
        quotient, group = f"S_{m}", f"C2 wreath S_{m}"
    return {"m": m, "degree": 2*m, "irreducible": True,
            "D": d, "N": n, "quotient": quotient, "group": group}


def hull(points):
    result = []
    for x, y in points:
        while len(result) >= 2:
            a, b = result[-2], result[-1]
            if (y-b[1])*(b[0]-a[0]) > (b[1]-a[1])*(x-b[0]):
                break
            result.pop()
        result.append((x, y))
    return result


def derivative(poly):
    return [j*poly[j] for j in range(1, len(poly))] or [0]


def trim(poly):
    while len(poly) > 1 and not poly[-1]:
        poly.pop()
    return poly


def add(*polys):
    result = [0]*max(map(len, polys))
    for poly in polys:
        for j, value in enumerate(poly):
            result[j] += value
    return trim(result)


def scale_shift(poly, scale=1, shift=0):
    return [0]*shift + [scale*value for value in poly]


def check_identities():
    previous, current = [0], [1]
    count = 0
    for index in range(149):
        if index % 2 == 0 and index:
            m = index // 2
            f = reciprocal_fold(m)
            predicted = [0]*(index + 1)
            for j, value in enumerate(f):
                predicted[index-2*j] = (-1)**m*value
            assert current == predicted, index
            # This proves the recorded finite identities independently from
            # the factorial coefficient construction used for f_m.
            n = index*(index + 1)
            d1 = derivative(current)
            d2 = derivative(d1)
            d3 = derivative(d2)
            d4 = derivative(d3)
            ode = add(scale_shift(d4, 1, 4), scale_shift(d3, 10, 3),
                      scale_shift(d2, 24-2*n, 2), scale_shift(d2, 4),
                      scale_shift(d1, 12-6*n, 1),
                      scale_shift(current, n*(n-2)))
            assert ode == [0], index
            assert (-1)**m*f[0] == norm(m)
            count += 1
        previous, current = current, add(scale_shift(current, 2*index+1, 1),
                                         scale_shift(previous, -1))
    return count


def check_group_bridge():
    data = json.loads(DATA.read_text())
    witnesses = data["newtonWitnesses"]
    assert [row["m"] for row in witnesses] == list(range(8, 75))
    for row in witnesses:
        m, p = row["m"], row["p"]
        assert prime(p) and m < 2*p and p <= m - 3
        f = reciprocal_fold(m)
        valuations = []
        for j, coefficient in enumerate(f):
            v = (factorial_valuation(4*m-2*j, p)
                 - factorial_valuation(2*j, p)
                 - factorial_valuation(2*m-2*j, p))
            assert v == integer_valuation(coefficient, p)
            valuations.append((j, v))
        polygon = hull(valuations)
        assert [list(vertex) for vertex in polygon] == row["vertices"]
        assert any(Fraction(v-u, b-a).denominator == p
                   for (a, u), (b, v) in zip(polygon, polygon[1:])), (m, p)
    small = data["smallQuotientWitnesses"]
    assert [(row["m"], row["degrees"]) for row in small] == [
        (4, [1, 3]), (5, [2, 3]), (6, [1, 5]),
        (6, [1, 2, 3]), (7, [1, 1, 2, 3])]
    for row in small:
        m, p, factors = row["m"], row["p"], row["factors"]
        assert all(all(0 <= v < p for v in factor) for factor in factors)
        check_factorization(reciprocal_fold(m), row)
    return len(witnesses), len(small), sum(len(row["factors"]) for row in small)


def check_small_signs():
    # The zero cluster gives a single flip, and every other root is simple.
    for m, q in [(2, 7), (3, 11)]:
        f = reciprocal_fold(m)
        assert integer_valuation(f[0], q) == 1
        reduced = [c % q for c in f]
        assert reduced[0] == 0 and reduced[1]
        complement = reduced[1:]
        assert len(pgcd(complement, [v % q for v in derivative(complement)], q)) == 1
        assert not square(discriminant(m))
        assert not square(norm(m)*discriminant(m))
    assert reciprocal_fold(1) == [-3, 1]
    assert [discriminant(m) for m in range(1, 4)] == [1, 1605, 360275754825]


def check_dyadic_identities():
    previous, current = [1], [1, 1]
    for m in range(1, 75):
        assert current == [v % 2 for v in reversed(reciprocal_fold(m))]
        permutation = [2*j if 2*j <= m else 2*m+1-2*j
                       for j in range(1, m + 1)]
        assert sorted(permutation) == list(range(1, m + 1))
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(m) for j in range(i + 1, m))
        assert inversions % 2 == (m % 4 == 2)
        assert norm(m) % 8 == (3 if m % 2 else 1)
        previous, current = current, [v % 2 for v in add(
            scale_shift(current, 1, 1), previous)]


def check_finite_inputs():
    identities = check_identities()
    polygons, reductions, factors = check_group_bridge()
    check_small_signs()
    check_dyadic_identities()
    for m in range(1, 13):
        assert discriminant(m) == sylvester_discriminant(reciprocal_fold(m))
        assert discriminant(m) % 8 == (5 if m % 4 == 2 else 1)
    # Integer endpoint checks used by Nagura in the unbounded proof.
    assert Fraction(4*75, 5) >= 25
    assert Fraction(24*75, 25) <= 75 - 3
    assert Fraction(16*75*75, 25) > 4*75
    print(f"Lommel order 1/2, even indices: {identities} recurrence/coefficient/ODE "
          f"identities; {polygons} exact Newton polygons; {reductions} full modular "
          f"factorizations/{factors} irreducible factors; all small signed groups "
          "and dyadic identities; 12 independent discriminant determinants verified.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classify", type=int, metavar="M")
    args = parser.parse_args()
    check_finite_inputs()
    if args.classify is not None:
        if args.classify < 1:
            parser.error("M must be a positive integer")
        result = classify(args.classify)
        for key, value in result.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
