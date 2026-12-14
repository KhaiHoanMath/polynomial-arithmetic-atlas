#!/usr/bin/env python3
"""Exact checks for the dyadic Daubechies and reciprocal-filter proof.

The written argument is uniform. These checks verify the nontrivial coefficient
identities, Newton polygons, discriminants, and square-class parity matrix at
representative degrees. No numerical root or Galois-group oracle is used.
"""
from fractions import Fraction
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import json


def valuation(value, prime):
    if value == 0:
        raise ValueError("valuation of zero is not used")
    value = abs(value)
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def newton_polygon(values):
    points = []
    for x, y in enumerate(values):
        if y is None:
            continue
        while len(points) >= 2:
            x0, y0 = points[-2]
            x1, y1 = points[-1]
            if (y1-y0)*(x-x1) >= (y-y1)*(x1-x0):
                points.pop()
            else:
                break
        points.append((x, y))
    return points


def shift(poly, c):
    return [sum(poly[j]*comb(j, i)*c**(j-i)
                for j in range(i, len(poly)))
            for i in range(len(poly))]


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def next_prime(n):
    n += 1
    while not prime(n):
        n += 1
    return n


def binary_rank(rows, width):
    rows = rows[:]
    pivot = 0
    for bit in range(width):
        pos = next((j for j in range(pivot, len(rows))
                    if rows[j] >> bit & 1), None)
        if pos is None:
            continue
        rows[pivot], rows[pos] = rows[pos], rows[pivot]
        for j in range(len(rows)):
            if j != pivot and rows[j] >> bit & 1:
                rows[j] ^= rows[pivot]
        pivot += 1
    return pivot


def polynomial_multiply(a, b):
    result = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def polynomial_power(a, power):
    result = [1]
    while power:
        if power & 1:
            result = polynomial_multiply(result, a)
        a = polynomial_multiply(a, a)
        power >>= 1
    return result


def filter_integral(n):
    # 4^n Z^n D_n((2-Z-Z^-1)/4)
    result = [0]*(2*n+1)
    for j in range(n+1):
        term = polynomial_power([-1, 2, -1], j)
        scalar = comb(n+j, j)*4**(n-j)
        for k, value in enumerate(term):
            result[n-j+k] += scalar*value
    content = 0
    for value in result:
        content = gcd(content, abs(value))
    result = [value//content for value in result]
    if result[-1] < 0:
        result = [-value for value in result]
    return result


records = []
for a in range(1, 9):
    n = 2**a
    d = [comb(n+j, j) for j in range(n+1)]
    f = list(reversed(d))
    assert d[:-1] == [comb(n+j, j) for j in range(n)]
    assert all(value % 2 for value in d[:-1])
    assert d[-1] % 2 == 0
    assert sum(f) == comb(2*n+1, n)
    assert valuation(sum(f), 2) == 1
    shifted = shift(f, 1)
    polygon2 = newton_polygon([valuation(x, 2) for x in shifted])
    assert polygon2 == [(0, 1), (n-1, 0), (n, 0)]
    assert binary_rank([((1 << n)-1) ^ (1 << j) for j in range(n)], n) == n

    # Exact fractional-linear identity D=(1-X)^n T(X/(1-X)).
    transfer = [sum(comb(2*n+1, j)*comb(n-j, i-j)*(-1)**(i-j)
                    for j in range(i+1)) for i in range(n+1)]
    assert transfer == d

    # The coefficient identity giving the discriminant.
    left = [(i+1)*d[i+1] - (n+1+i)*d[i] for i in range(n)]
    left.append(-(2*n+1)*d[n])
    assert left == [0]*n + [-(2*n+1)*comb(2*n, n)]

    q = None
    if n >= 8:
        q = {8: 11, 16: 19}.get(n) or next_prime(n+2)
        assert prime(q)
        assert n+1 < q < (3*n+2)/2
        if n >= 32:
            assert 5*q < 6*(n+2)
        r, ell = 2*n+1-q, q-n-1
        t = [comb(2*n+1, j) for j in range(n+1)]
        translated = shift(t, -1)
        explicit = [(-1)**(n-i)*factorial(2*n+1) //
                    (factorial(i)*factorial(n-i)*factorial(n)*(2*n+1-i))
                    for i in range(n+1)]
        assert translated == explicit
        vq = [valuation(x, q) for x in translated]
        assert vq == [int(i != r) for i in range(n+1)]
        assert newton_polygon(vq) == [(0, 1), (r, 0), (n, 1)]
        assert r > ell > 0
    record = {"degree": n, "newton_polygon_at_2": polygon2,
              "filter_parity_rank": n, "projective_exclusion_prime": q}
    if q is not None:
        record["projective_exclusion_cycles"] = [r, ell]
    records.append(record)

# Independent symbolic determinant/factor checks in the small boundary range.
import sympy as sp
x = sp.Symbol("X")
for n in [1, 2, 4, 8, 16]:
    dpoly = sp.Poly(sum(comb(n+j, j)*x**j for j in range(n+1)), x)
    actual = int(sp.discriminant(dpoly.as_expr(), x))
    expected = ((-1)**(n*(n-1)//2)*(n+1)*(2*n+1)**(n-1)
                *Fraction(comb(2*n,n))**(n-2))
    assert actual == expected
    w = filter_integral(n)
    assert w == list(reversed(w))
    wpoly = sp.Poly(sum(value*x**i for i, value in enumerate(w)), x)
    factors = sp.factor_list(wpoly)[1]
    assert len(factors) == 1 and factors[0][0].degree() == 2*n and factors[0][1] == 1
assert filter_integral(1) == [1, -4, 1]

report = {
    "status": "passed",
    "scope": "The written proof covers every exponent; finite checks are supporting evidence.",
    "dyadic_identity_degrees": [r["degree"] for r in records],
    "independent_discriminant_and_filter_factor_degrees": [1, 2, 4, 8, 16],
    "checks": records,
}
out = Path(__file__).with_name("daubechies_dyadic_checks.json")
out.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({key: value for key, value in report.items() if key != "checks"}, indent=2))
