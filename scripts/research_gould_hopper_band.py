#!/usr/bin/env python3
"""Exact certificates for the Gould--Hopper arithmetic band, 7 December 2026.

The infinite coverage uses Nagura's theorem, as proved in the HTML note.
This verifier checks the complete finite remainder and every exceptional input.
It does not infer an unbounded theorem from numerical sampling.
"""
from fractions import Fraction
from math import factorial, gcd
from functools import reduce

import sympy as sp

Z = sp.Symbol("Z")


def primes_at_most(bound):
    return [p for p in range(2, bound + 1)
            if all(p % t for t in range(2, int(p**0.5) + 1))]


def valuation(value, p):
    value = abs(int(value))
    assert value
    exponent = 0
    while value % p == 0:
        value //= p
        exponent += 1
    return exponent


def folded(n, d):
    m = n // d
    return sp.Poly(sum(factorial(n) // (factorial(j) * factorial(n - d*j))
                       * Z**(m-j) for j in range(m + 1)), Z)


def vals(g, p):
    return [valuation(g.nth(j), p) for j in range(g.degree() + 1)]


def newton_vertices(heights):
    vertices = []
    for point in enumerate(heights):
        while len(vertices) >= 2:
            a, b = vertices[-2:]
            if ((b[1]-a[1]) * (point[0]-b[0])
                    < (point[1]-b[1]) * (b[0]-a[0])):
                break
            vertices.pop()
        vertices.append(point)
    return vertices


def assert_eisenstein(g, p):
    profile = vals(g, p)
    assert profile[-1] == 0 and profile[0] == 1
    assert all(v >= 1 for v in profile[:-1])


def mod_power(base, exponent, modulus):
    result = sp.Poly(1, Z, modulus=modulus.get_modulus())
    while exponent:
        if exponent & 1:
            result = (result * base).rem(modulus)
        base = (base * base).rem(modulus)
        exponent >>= 1
    return result


def assert_mod_irreducible(g, p):
    """Rabin test, independently of SymPy's polynomial-factorization routine."""
    g = g.set_modulus(p).monic()
    x = sp.Poly(Z, Z, modulus=p)
    degree = g.degree()
    assert (mod_power(x, p**degree, g) - x).rem(g).is_zero
    for prime in sp.factorint(degree):
        witness = (mod_power(x, p**(degree//prime), g) - x).rem(g)
        assert sp.gcd(g, witness).degree() == 0


def squareclass(value):
    return reduce(lambda acc, pair: acc * (pair[0] if pair[1] % 2 else 1),
                  sp.factorint(int(value)).items(), 1)


def check_finite_prime_windows():
    expected = {
        2: {(10,4), (14,5), (15,6), (16,6), (26,10), (46,18)},
        3: {(6,2), (10,3), (14,4), (15,5)},
        4: {(9,2), (13,3)},
    }
    tested = 0
    for m, threshold in [(2,21), (3,17), (4,13)]:
        missing = set()
        for d in range(2, threshold):
            first_r = (d+1)//2 if m == 2 else 0
            for r in range(first_r, d):
                n = m*d+r
                tested += 1
                g = folded(n,d)
                primes = primes_at_most(n)
                ps = [p for p in primes if 2*p > n and p > n-2*d and p <= n-d]
                qs = [p for p in primes if n-d < p <= n]
                if not ps or not qs:
                    missing.add((n,d))
                    continue
                p,q = ps[0],qs[0]
                assert p > max(d,m) and q > max(d,m)
                assert p*p > n and q*q > n
                assert vals(g,p) == [1]*(m-1)+[0,0]
                assert vals(g,q) == [1]*m+[0]
                assert newton_vertices(vals(g,p)) == [(0,1),(m-1,0),(m,0)]
        assert missing == expected[m], (m,missing)
    assert tested == 312
    return tested


def check_exceptional_quadratics():
    data = [
        (14,5,11,3,(1,4),(1,3)),
        (15,6,11,2,(4,9),(4,5)),
        (16,6,11,5,(1,3),(1,2)),
        (26,10,17,7,(1,3),(1,2)),
        (46,18,29,7,(2,5),(2,3)),
    ]
    for n,d,q,s,profile,roots in data:
        g = folded(n,d)
        assert_eisenstein(g,q)
        assert q > d
        assert (valuation(g.nth(1),s),valuation(g.nth(0),s)) == profile
        a,b = profile
        assert newton_vertices(vals(g,s)) == [(0,b),(1,a),(2,0)]
        assert tuple(sorted((a,b-a))) == roots
        assert gcd(roots[1]-roots[0],d) == 1
        assert d % s or (s,d) == (2,6)
    g = folded(10,4)
    assert g.as_expr() == Z**2+5040*Z+907200
    assert_eisenstein(g,7)
    assert sp.discriminant(g) == 720**2*42
    assert g.nth(0) == 360**2*7
    assert squareclass(g.nth(0)) not in {1,-1,42,-42}


def check_exceptional_cubics():
    g = folded(10,3)
    assert_mod_irreducible(g,11)
    assert vals(g,7) == [1,1,0,0]
    g = folded(14,4)
    assert_eisenstein(g,11)
    assert vals(g,3) == [4,3,1,0]
    assert newton_vertices(vals(g,3)) == [(0,4),(2,1),(3,0)]
    g = folded(15,5)
    assert_eisenstein(g,11)
    assert vals(g,2) == [10,7,3,0]
    assert newton_vertices(vals(g,2)) == [(0,10),(2,3),(3,0)]
    g = folded(6,2)
    assert_eisenstein(g,5)
    assert sp.discriminant(g) == 2**11*3**4*5**2
    roots = [9,11,19]
    assert g.set_modulus(23) == sp.Poly(sp.prod(Z-r for r in roots),Z,modulus=23)
    assert [pow(r,11,23) for r in roots] == [1,22,22]
    assert gcd(int(sp.discriminant(g)),23) == 1


def check_exceptional_quartics():
    g = folded(9,2)
    assert_mod_irreducible(g,13)
    assert vals(g,7) == [1,1,1,0,0]
    g = folded(13,3)
    assert_eisenstein(g,11)
    h = sp.Poly(Z**3-5*Z**2-6*Z-3,Z)
    assert_mod_irreducible(h,29)
    assert g.set_modulus(29) == sp.Poly((Z+10)*h.as_expr(),Z,modulus=29)
    assert h.eval(-10) % 29
    assert vals(g,7) == [1,1,0,0,0]
    assert g.set_modulus(7) == sp.Poly(Z**2*(Z**2+Z+3),Z,modulus=7)
    assert (1-4*3) % 7 and 3 % 7


def check_specialization_primes():
    """Exact, explicit examples of the unconditional progression criterion."""
    examples = []
    for n,d in [(5,2),(6,2),(9,2),(10,4),(13,3),(14,4),(15,5),(46,18)]:
        g = folded(n,d)
        forbidden = abs(d*int(g.nth(0))*int(sp.discriminant(g)))
        ell = next(p for p in primes_at_most(200) if forbidden % p)
        assert valuation(ell,ell) == 1
        examples.append((n,d,ell,ell**2))
    return examples


if __name__ == "__main__":
    count = check_finite_prime_windows()
    check_exceptional_quadratics()
    check_exceptional_cubics()
    check_exceptional_quartics()
    examples = check_specialization_primes()
    print(f"PASS: all {count} bounded prime-window pairs and exactly 12 exceptions")
    print("PASS: exceptional Newton polygons, Rabin irreducibility tests, discriminants, squareclasses and residue signs")
    print("Specialization progressions (n,d,ell,ell^2):",examples)
