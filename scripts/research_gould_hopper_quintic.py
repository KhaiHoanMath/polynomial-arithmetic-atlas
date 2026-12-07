#!/usr/bin/env python3
"""Exact certificate for every folded quintic: 5d <= n < 6d, d >= 2.

The proof uses Nagura for d >= 11. This checks every bounded pair, all
seven exceptional pairs, and the one extra quadratic-residue certificate.
The reusable arithmetic and independent Rabin implementation are in the
companion verifier for folded degrees two through four.
"""

from math import gcd

import sympy as sp

from research_gould_hopper_band import (
    Z, assert_eisenstein, assert_mod_irreducible, folded,
    newton_vertices, primes_at_most, vals,
)


EXCEPTIONS = {(10, 2), (11, 2), (15, 3), (16, 3), (26, 5), (28, 5), (46, 9)}


def check_bounded_windows():
    count, missing = 0, set()
    for d in range(2, 11):
        for n in range(5 * d, 6 * d):
            count += 1
            g = folded(n, d)
            primes = primes_at_most(n)
            ss = [p for p in primes if n < 2 * p and p <= n - 2 * d]
            ps = [p for p in primes if n - 2 * d < p <= n - d]
            qs = [p for p in primes if n - d < p <= n]
            if not (ss and ps and qs):
                missing.add((n, d))
                continue
            s, p, q = ss[0], ps[0], qs[0]
            assert min(s, p, q) > max(d, 5)
            assert vals(g, q) == [1, 1, 1, 1, 1, 0]
            assert vals(g, p) == [1, 1, 1, 1, 0, 0]
            assert vals(g, s) == [1, 1, 1, 0, 0, 0]
            assert newton_vertices(vals(g, s)) == [(0, 1), (3, 0), (5, 0)]
    assert count == 54 and missing == EXCEPTIONS
    return count


def check_exceptional_groups():
    irreducible_mod = {(10, 2): 13, (16, 3): 19, (28, 5): 41}
    eisenstein = {(11, 2): 11, (15, 3): 13, (26, 5): 23, (46, 9): 41}
    four_cycle = {(10, 2): 7, (15, 3): 11, (16, 3): 11,
                  (26, 5): 17, (28, 5): 19, (46, 9): 29}
    three_newton = {(11, 2): 7, (28, 5): 17}
    three_mod = {
        (10, 2): (17, [Z + 3, Z - 5, Z**3 + 7*Z**2 - Z + 7]),
        (15, 3): (17, [Z + 1, Z - 6, Z**3 - 2*Z**2 - 3]),
        (16, 3): (29, [Z + 7, Z - 11, Z**3 + 9*Z + 14]),
        (26, 5): (43, [Z + 4, Z - 17, Z**3 + 17*Z**2 - 20*Z - 9]),
        (46, 9): (59, [Z**2 + 16*Z + 24, Z**3 - 12*Z**2 - 13*Z + 20]),
    }
    assert irreducible_mod.keys() | eisenstein.keys() == EXCEPTIONS
    assert three_newton.keys() | three_mod.keys() == EXCEPTIONS
    assert set(four_cycle) == EXCEPTIONS - {(11, 2)}
    for key, p in irreducible_mod.items():
        assert_mod_irreducible(folded(*key), p)
    for key, p in eisenstein.items():
        assert_eisenstein(folded(*key), p)
        assert p > 5
    for (n, d), p in four_cycle.items():
        assert p > max(5, d)
        assert vals(folded(n, d), p) == [1, 1, 1, 1, 0, 0]
        assert newton_vertices(vals(folded(n, d), p)) == [(0, 1), (4, 0), (5, 0)]
    for key, p in three_newton.items():
        assert vals(folded(*key), p) == [1, 1, 1, 0, 0, 0]
        assert newton_vertices(vals(folded(*key), p)) == [(0, 1), (3, 0), (5, 0)]
    for key, (p, factors) in three_mod.items():
        g = folded(*key).set_modulus(p)
        polynomials = [sp.Poly(f, Z, modulus=p) for f in factors]
        assert g == sp.Poly(sp.prod(factors), Z, modulus=p)
        assert sp.gcd(g, g.diff()).degree() == 0
        for f in polynomials:
            assert_mod_irreducible(f, p)
        degrees = [f.degree() for f in polynomials]
        assert degrees.count(3) == 1
        assert all(gcd(3, degree) == 1 for degree in degrees if degree != 3)


def check_exceptional_kummer():
    g = folded(11, 2)
    assert g.as_expr() == (Z**5 + 110*Z**4 + 3960*Z**3 + 55440*Z**2
                           + 277200*Z + 332640)
    discriminant = 2**40 * 3**9 * 5**6 * 7**2 * 11**4
    assert sp.discriminant(g) == discriminant
    assert discriminant // 3 == (2**20 * 3**4 * 5**3 * 7 * 11**2)**2
    p = 1103
    assert sp.isprime(p) and gcd(discriminant, p) == 1
    roots = [566, 902, 910, 922, 1002]
    assert len(set(roots)) == 5 and all(r % p for r in roots)
    assert g.set_modulus(p) == sp.Poly(sp.prod(Z - r for r in roots), Z, modulus=p)
    assert [pow(r, (p - 1) // 2, p) for r in roots] == [1, p - 1, p - 1, 1, 1]
    # The S5-conjugates of the character vector give every two-coordinate sum.
    for mask in range(1, 32):
        exponents = [(mask >> j) & 1 for j in range(5)]
        if sum(exponents) % 2 == 0:
            assert any((exponents[i] + exponents[j]) % 2
                       for i in range(5) for j in range(i + 1, 5))


def main():
    count = check_bounded_windows()
    check_exceptional_groups()
    check_exceptional_kummer()
    print(f'PASS: all {count} bounded quintic prime-window pairs and exactly 7 exceptions')
    print('PASS: all irreducibility, 3-cycle and 4-cycle certificates')
    print('PASS: exceptional quintic discriminant and split-prime Kummer certificate')


if __name__ == '__main__':
    main()
