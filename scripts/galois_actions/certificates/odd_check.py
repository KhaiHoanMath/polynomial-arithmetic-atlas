"""Exact checks for the section on power substitutions in all odd degrees.

Run with Python 3.9 or later. The only transcendental input is the
elementary pair of bounds 3.1415926 < pi < 3.1415927.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, prod


if not __debug__:
    raise SystemExit("Run without -O or -OO")


def cosine_bounds():
    """Enclose 2000 cos(2 pi k / 27) by Taylor bounds with rational endpoints."""
    coefficients = (2000, 1946, 1787, 1532, 1194, 792, 347, -116, -574,
                    -1000, -1372, -1671, -1879, -1986)
    for k, c in enumerate(coefficients):
        lo = 2 * k * Q(31415926, 10**7) / 27
        hi = 2 * k * Q(31415927, 10**7) / 27
        # In this range cosine decreases. The next term bounds the
        # alternating tail, starting with the negative term of degree 18.
        def series(x, orders):
            return 2000 * sum((-1)**j * x**(2*j) / factorial(2*j)
                              for j in range(orders))
        assert c - 1 < series(hi, 10) <= series(lo, 9) < c + 1
    return coefficients


def interval_product(a, b):
    products = [x*y for x, y in product(a, b)]
    return min(products), max(products)


def interval_sum(a, b):
    return a[0]+b[0], a[1]+b[1]


def interval_difference(a, b):
    return a[0]-b[1], a[1]-b[0]


def square(a):
    return interval_product(a, a)


def magnitude(a):
    return max(map(abs, a))


def degree_nine():
    coefficients = cosine_bounds()
    automorphisms = [v for v in range(1, 14) if gcd(v, 27) == 1]
    table = [[0]*3 for _ in range(3)]
    for e in product(range(3), repeat=4):
        def interval(v):
            residues = [(v * (i + 9*t)) % 27 for i, t in enumerate(e, 1)]
            center = 1000 + sum(coefficients[min(a, 27-a)] for a in residues)
            return Q(center-4, 1000), Q(center+4, 1000)
        h1 = interval_sum(interval(1), (-Q(1, 40), Q(1, 40)))
        h2 = interval_sum(interval(2), (-Q(1, 20), Q(1, 20)))
        w = magnitude(interval_difference(square(h1), h2))
        bounds = [
            Q(2, 5)*magnitude(interval_product(interval_sum(h1, interval(1)), interval(2)))
            + Q(4, 5)*magnitude(square(interval(1)))
        ]
        for v in automorphisms[1:]:
            bounds.append(magnitude(interval_difference(
                interval_product(square(h1), interval(2*v)),
                interval_product(h2, square(interval(v))))))
        scaled = 1000 * w**3 * prod(bounds) / (1458**3 * 2**9 * 3**22)
        row, col = e[:2]
        table[row][col] = max(table[row][col], scaled.numerator // scaled.denominator)
    assert table == [[541, 0, 4], [0, 0, 0], [0, 0, 0]]
    print("Degree 9 interval matrix", table)


def degree_twenty_seven():
    assert Q(2, 27) + 1 + Q(197, 100) + Q(61, 5000) + Q(101, 100) < Q(41, 10)
    assert 4*26 < 27 * Q(197, 100)**2 and 26 < Q(51, 10)**2
    assert Q(2, 27**2)**27 * 3**67 * Q(2*3**15, 27**2)**12 > Q(9, 2)**27
    print("Degree 27 inequalities passed")


def general_bounds():
    assert Q(1, 90) + Q(101, 100)*(Q(354, 1000) + Q(1, 8)) < Q(1, 2)
    assert 8*354**2 > 1000**2
    assert 4**20 * 2**4 > 5**17
    assert Q(36, 45**3)**9 * Q(2, 45**2)**4 * 3**94 > 1
    for n, nu, target in ((15, 10, Q(11, 10)), (21, 13, Q(14, 10)),
                           (33, 19, 6), (39, 22, 16)):
        phi = sum(gcd(x, n) == 1 for x in range(n))
        val, work = 0, factorial(n//3)
        while work % 3 == 0:
            val += 1
            work //= 3
        assert nu == n + 1 - n//3 - val
        assert Q(36, n**3)**phi * Q(2 * 3**nu, n**2)**(n-1-phi) > target**phi
    print("General numerical bounds passed")


if __name__ == "__main__":
    general_bounds()
    degree_twenty_seven()
    degree_nine()
