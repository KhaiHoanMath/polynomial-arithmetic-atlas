#!/usr/bin/env python3
"""Low degrees for the Bateman result. Python 3.8+, standard library."""
from fractions import Fraction as F
from math import factorial, comb
if not __debug__:
    raise RuntimeError("Run without -O.")


def Z(n):
    return [F((-1)**j * comb(n, j) * comb(n+j, j), factorial(j)) for j in range(n+1)]


def mod(f, p):
    return [int(c) % p for c in f]


def low_degrees():
    patterns = [(3, 7, [3]), (3, 11, [1, 2]),
                (4, 11, [4]), (4, 17, [1, 3]),
                (5, 11, [5]), (5, 17, [1, 1, 1, 2])]
    for n, p, ds in patterns:
        f = [factorial(n)*x for x in Z(n)]
        assert all(x.denominator == 1 for x in f)
        a = mod(f, p)
        assert a[n]
        roots = [x for x in range(p) if sum(c*x**i for i, c in enumerate(a)) % p == 0]
        assert len(roots) == ds.count(1)
        for x in roots:
            assert sum(i*c*x**(i-1) for i, c in enumerate(a) if i) % p != 0
        if n >= 4 and not roots:
            # Exclude every monic quadratic divisor.
            for u in range(p):
                for v in range(p):
                    b = a[:]
                    for j in range(n, 1, -1):
                        b[j-1] -= u*b[j]
                        b[j-2] -= v*b[j]
                    assert b[0] % p or b[1] % p
        # The remaining degree, if 2 or 3, has no root, so it is irreducible.
    print("Degree 3, 4, 5 factor degree certificates passed.")


def resultant(f, g):  # coefficients in descending order
    n, m = len(f)-1, len(g)-1
    A = [[F(0)]*i+f+[F(0)]*(m-1-i) for i in range(m)]
    A += [[F(0)]*i+g+[F(0)]*(n-1-i) for i in range(n)]
    det = F(1)
    for i in range(m+n):
        if A[i][i] == 0:
            j = next(j for j in range(i+1, m+n) if A[j][i])
            A[i], A[j] = A[j], A[i]
            det *= -1
        det *= A[i][i]
        for j in range(i+1, m+n):
            t = A[j][i]/A[i][i]
            A[j] = [a-t*b for a, b in zip(A[j], A[i])]
    return det


def discriminants():
    for n, v in [(8, 64), (9, 68)]:
        f = [c*2**i for i, c in enumerate(Z(n))]
        g = [c*(n-i) for i, c in enumerate(f[:-1])]
        unit = (-1)**(n*(n-1)//2)*resultant(f, g)/2**v
        assert unit.denominator % 2 == 1 and (unit.numerator-3*unit.denominator) % 8 == 0
        print("Degree", n, "valuation", v, "and odd part congruent to 3 modulo 8 passed.")


if __name__ == '__main__':
    low_degrees()
    discriminants()
