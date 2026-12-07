#!/usr/bin/env python3
"""Exact certificates for the pentagon and hexagon Galois proofs.

Reconstruct the classical formula; use integer resultants and finite fields.
No guessed factorization, floating-point root, or Galois-group oracle is used.
"""
from itertools import combinations

import sympy as sp


Z, T = sp.symbols("Z T")


def heron_factor(sides_squared, product):
    sigma = [None] + [
        sum(sp.prod(c) for c in combinations(sides_squared, k))
        for k in range(1, 6)
    ]
    u = -Z / 4
    t1 = sigma[1]
    t2 = -sigma[2] + t1**2 / 4 - u
    t3 = sigma[3] + t1 * t2 / 2 - 2 * product
    t4 = -sigma[4] + t2**2 / 4 + t1 * product
    t5 = sigma[5] + t2 * product
    expr = 2**18 * (
        t3**2 * t4**2 - 4 * u * t4**3 - 4 * t3**3 * t5
        + 18 * u * t3 * t4 * t5 - 27 * u**2 * t5**2
    )
    poly = sp.Poly(sp.expand(expr), Z, T, domain=sp.ZZ)
    assert poly.degree(Z) == 7
    assert sp.Poly(poly.as_expr(), Z).LC() == 1
    return poly.as_expr()


def finite_poly(expr, variable, prime):
    return sp.Poly(expr, variable, modulus=prime)


def powmod_poly(base, exponent, modulus):
    result = sp.Poly(1, *modulus.gens, modulus=modulus.get_modulus())
    while exponent:
        if exponent & 1:
            result = (result * base).rem(modulus)
        base = (base * base).rem(modulus)
        exponent >>= 1
    return result


def check_prime_degree_irreducible(expr, prime):
    f = finite_poly(expr, Z, prime)
    assert f.degree() == 7
    z = finite_poly(Z, Z, prime)
    assert (powmod_poly(z, prime**7, f) - z).rem(f).is_zero
    assert sp.gcd(f, powmod_poly(z, prime, f) - z).degree() == 0
    assert sp.gcd(f, f.diff()).degree() == 0


def check_cycle_factors(expr, prime, factors):
    f = finite_poly(expr, Z, prime)
    polynomials = [finite_poly(h, Z, prime) for h in factors]
    assert sorted(h.degree() for h in polynomials) == [1, 1, 2, 3]
    assert finite_poly(sp.prod(factors), Z, prime) == f
    for h in polynomials:
        if h.degree() > 1:
            assert all(int(h.eval(a)) % prime for a in range(prime))
    assert sp.gcd(f, f.diff()).degree() == 0


def main():
    f5 = heron_factor([sp.Integer(a) for a in [1, 4, 9, 16]] + [T], sp.Integer(0))
    f6 = heron_factor([sp.Integer(a) for a in [1, 4, 9, 16, 36]] + [T**2], 144 * T)
    g5, g6 = f5.subs(T, 25), f6.subs(T, 5)

    check_prime_degree_irreducible(g5, 29)
    check_prime_degree_irreducible(g6, 23)
    check_cycle_factors(g5, 61, [
        Z + 12, Z + 16, Z**2 + 3 * Z + 4,
        Z**3 + 8 * Z**2 + 23 * Z - 23,
    ])
    check_cycle_factors(g6, 151, [
        Z + 18, Z - 8, Z**2 + 75 * Z + 55,
        Z**3 + 4 * Z**2 - 28 * Z - 28,
    ])

    D5, D6 = (sp.discriminant(f, Z) for f in [f5, f6])
    A5 = T * (T - 1) * (T - 4) * (T - 9) * (T - 16)
    A6 = sp.prod(T**2 - a**2 for a in [1, 2, 3, 4, 6])
    P = (-4*T**10 - 2*T**9 + 5*T**8 - 3*T**7 + T**6
         - 5*T**5 - 4*T**4 + 2*T**3 + T**2 + 5)
    Q = (-T**21 - 5*T**20 - 2*T**19 - 6*T**18 - 2*T**16 - 2*T**15
         + 4*T**14 + 6*T**13 - 4*T**12 + 2*T**11 + 5*T**10 - T**9
         + 6*T**8 - 5*T**7 + 5*T**6 + 2*T**5 + 5*T**4 + 4*T**3
         + 5*T**2 + 4*T + 1)
    assert finite_poly(D5 + A5**2 * P**3, T, 13).is_zero
    assert finite_poly(D6 - 9 * A6**2 * Q**3, T, 13).is_zero
    p, q = finite_poly(P, T, 13), finite_poly(Q, T, 13)
    assert p.degree() == 10 and q.degree() == 21
    assert sp.gcd(p, p.diff()).degree() == 0
    assert sp.gcd(q, q.diff()).degree() == 0
    assert sp.gcd(q, finite_poly(Q.subs(T, -T), T, 13)).degree() == 0
    assert not finite_poly(D5, T, 13).is_zero
    assert not finite_poly(D6, T, 13).is_zero

    coefficient = sp.Poly(f6, Z).coeff_monomial(Z**5)
    assert sp.expand((coefficient - coefficient.subs(T, -T))/2) == -59904*T**3 - 3953664*T
    norm = sp.Poly(sp.expand(f6 * f6.subs(T, -T)), T, Z)
    assert all(t_power % 2 == 0 for (t_power, _), _coefficient in norm.terms())
    assert norm.degree(Z) == 14
    print("Heron certificates passed: two S7 specializations, both discriminants, "
          "independent hexagon sign fields, and quadratic descent.")


if __name__ == "__main__":
    main()
