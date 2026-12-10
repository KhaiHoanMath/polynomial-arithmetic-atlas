#!/usr/bin/env python3
"""Low cases and coefficient identities for the Bateman degree sequence 2^e+2."""
from fractions import Fraction as F
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Enable assertions.")


# Exact arithmetic in F_p[X], constant term first.
def strip(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def remainder(f, g, p):
    f = f.copy()
    t = pow(g[-1], -1, p)
    while len(f) >= len(g):
        i = len(f)-len(g)
        u = t*f[-1] % p
        for j, b in enumerate(g):
            f[i+j] = (f[i+j]-u*b) % p
        strip(f)
    return f


def gcddeg(f, g, p):
    while g:
        f, g = g, remainder(f, g, p)
    return len(f)-1


def product(f, g, h, p):
    a = [0]*(len(f)+len(g))
    for i, u in enumerate(f):
        for j, v in enumerate(g):
            a[i+j] += u*v
    return remainder(strip([v % p for v in a]), h, p)


def power(f, k, h, p):
    a = [1]
    while k:
        if k & 1:
            a = product(a, f, h, p)
        f = product(f, f, h, p)
        k //= 2
    return a


def difference(f):
    a = f.copy()+[0, 0]
    a[1] -= 1
    return strip(a)


def poly(n):
    return [(-1)**j*comb(n, j)*comb(n+j, j)*factorial(n)//factorial(j)
            for j in range(n+1)]


def irreducible(n, p):
    f = [c % p for c in poly(n)]
    assert f[-1]
    y = [0, 1]
    for j in range(1, n+1):
        y = power(y, p, f, p)
        if j < n and n % j == 0:
            assert gcddeg(f, difference(y), p) == 0
    assert y == [0, 1]


def residues():
    # Uniform values of 4t_j/N^2 at N=0 after cancellation.
    for j, expected in [(5, 6), (6, 5), (8, 4), (10, 4)]:
        # In the numerator, n-2=N occurs exactly three times.
        a = F((-1)**j * 4, factorial(j))
        for i in range(j):
            if i != 2:
                a *= (2-i)**3
            if i != 4:
                a /= 4-i
        a /= 2  # remaining factor 2N in the denominator
        assert a.denominator % 2
        assert a.numerator * pow(a.denominator, -1, 8) % 8 == expected
    r = remainder([0, 0, 0, 0, 0, 6, 5, 0, 4, 0, 4], [1, -2, 3], 8)
    assert r == [5]
    print("Four coefficient residues and the quadratic remainder passed.")


def multiply(f, g):
    a = [F(0)]*(len(f)+len(g)-1)
    for i, u in enumerate(f):
        for j, v in enumerate(g):
            a[i+j] += u*v
    return a


def add(f, g):
    return [(f[i] if i < len(f) else 0)+(g[i] if i < len(g) else 0)
            for i in range(max(len(f), len(g)))]


def leading_expression():
    a, b, c = [1, -12, 12], [3, -15, 12], [F(9, 2), -6]
    B, C, D = [3, -6], [9, -12], [0, -84, 216, -144]
    R = [0, -1, -1]
    theta = lambda f: [i*v for i, v in enumerate(f)]
    LR = add(add(multiply(a, R), multiply(b, theta(R))), multiply(c, theta(theta(R))))
    result = add([F(9, 4)*v for v in D], [2*v for v in multiply(C, LR)])
    assert result == [0, -342, 834, 240, -1656, 864]
    print("Second transport leading expression passed.")


if __name__ == '__main__':
    for n, p in [(6, 29), (10, 37), (18, 59)]:
        irreducible(n, p)
    f = [c % 19 for c in poly(6)]
    y, totals = [0, 1], []
    for j in range(1, 4):
        y = power(y, 19, f, 19)
        totals.append(gcddeg(f, difference(y), 19))
    assert totals == [1, 3, 4]  # one factor each of degrees 1, 2, 3
    assert gcddeg(f, [i*f[i] % 19 for i in range(1, 7)], 19) == 0
    print("Three irreducible reductions and the (1,2,3) pattern passed.")
    residues()
    leading_expression()
