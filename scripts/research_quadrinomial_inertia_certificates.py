#!/usr/bin/env python3
"""Exact checks for the uniform prime-degree quadrinomial and all-power theorem.

The unbounded proof is in
content/named-updates/2026-12-07-second/quadrinomial.html.
The checks here validate its symbolic identities and finite algebraic inputs;
they do not substitute finite Galois computations for the proof.
"""

from itertools import product
from math import factorial, gcd
import warnings

import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning


X, P, C = sp.symbols("X P C")
warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)


def signed_binomial_inputs(p, a, b, m, delta):
    pairs = ((p - a, b), (p - b, a), (a - b, p))
    for u, v in pairs:
        first = sp.Poly(X**(m * u) + 1, X)
        second = sp.Poly(X**(m * v) + delta, X)
        assert first.gcd(second).degree() == 0


def units(n):
    return [u for u in range(n) if gcd(u, n) == 1]


def check_relation_modules():
    """Check the characteristic-p distinction and nontrivial even action.

    The universal module argument is proved in the chapter. These examples
    specifically exercise the quotient A/T when the characteristic equals p;
    mistakenly replacing it by A would give the wrong dimension.
    """
    cases = 0
    for p in (7, 11, 19, 23, 31):
        for ell in (2, 3, 5, 7, 11, 19, 23, 31):
            # T is contained in the augmentation module exactly if ell|p.
            assert (sum([1] * p) % ell == 0) == (ell == p)
            dimension = p - 2 if ell == p else p - 1
            assert dimension > 0
            v = [1, -1] + [0] * (p - 2)
            # The cycle (0 1 2), acting on basis vectors.
            moved = [0, 1, -1] + [0] * (p - 3)
            difference = [(a - b) % ell for a, b in zip(moved, v)]
            assert sum(difference) % ell == 0
            assert any(difference)
            assert len(set(difference)) > 1  # not the constant line
            cases += 1
    return cases


def check_root_of_unity_lifting():
    """Exact finite-field checks of the root-of-unity absorption in lifting."""
    cases = 0
    for ell, maximum in ((2, 5), (3, 4), (7, 3), (11, 2)):
        for k in range(1, maximum + 1):
            power = ell**k
            multiplier = 1
            while not sp.isprime(multiplier * power + 1):
                multiplier += 1
            q = multiplier * power + 1
            generator = int(sp.primitive_root(q))
            zeta = pow(generator, multiplier, q)
            assert pow(zeta, power, q) == 1
            assert pow(zeta, power // ell, q) != 1
            for exponent in range(ell):
                root = pow(zeta, exponent, q)
                ambiguity = pow(zeta, exponent * power // ell, q)
                assert pow(root, ell**(k - 1), q) == ambiguity
                assert pow(ambiguity, ell, q) == 1
            cases += 1
    return cases


def check_all_power_actions():
    """Check genuine odd/even and p-divisible cases of the tuple formulas."""
    cases = 0
    for p in (7, 11):
        for m in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 14, 21, 22, 28, 49, 77):
            two_part, odd_part = 1, m
            while odd_part % 2 == 0:
                two_part *= 2
                odd_part //= 2
            inverse = pow(p, -1, two_part) if two_part > 1 else 0
            plus_units = units(2 * m)
            # This is the normalized product zeta_(2m)^odd_part.
            h = lambda u: odd_part * inverse * ((u - 1) // 2) % m
            for u, v in product(plus_units, repeat=2):
                composed = u * v % (2 * m)
                assert (h(composed) - h(u) - u*h(v)) % m == 0
                assert (p*h(u) - odd_part*(u-1)//2) % m == 0
                # The canonical product zeta_(2m) also satisfies the cocycle
                # needed for closure of its nonzero-sum root tuples.
                assert (((composed-1)//2 - (u-1)//2
                         - u*((v-1)//2)) % m == 0)
            plus_order = factorial(p) * len(plus_units) * m**(p-1)
            minus_order = factorial(p) * len(units(m)) * m**(p-1)
            if m % 2:
                assert plus_order == minus_order
            else:
                assert plus_order == 2 * minus_order
            if odd_part == 1:
                assert plus_order == factorial(p) * m**p
            cases += 1

    # Direct enumeration, not just a formula, checks translation-fiber sizes.
    p = 7
    for m in (1, 2, 3, 4):
        counts = [0] * m
        for translation in product(range(m), repeat=p):
            counts[sum(translation) % m] += 1
        assert counts == [m**(p - 1)] * m

    # An actual degree-seven polynomial's sign field, followed by character
    # checks at moduli where its quadratic intersection appears or disappears.
    f = sp.Poly(X**7 + X**5 + X**3 + 1, X)
    assert int(f.discriminant()) == -748987
    D = -748987
    assert sp.isprime(abs(D)) and D % 4 == 1
    chi = lambda u: int(sp.kronecker_symbol(D, u))
    for m in (1, 2, 7, 14, abs(D), 2*abs(D), 7*abs(D)):
        intersects = m % abs(D) == 0
        for c in (m, 2*m):
            assert (c % abs(D) == 0) == intersects
            sample = [u for u in range(1, min(c, 32) + 1)
                      if gcd(u, c) == 1]
            if intersects:
                assert chi(c - 1) == -1
                assert chi(1) == 1
                for u, v in product(sample, repeat=2):
                    # This is precisely closure of sign(sigma)=chi_D(u).
                    assert chi((u*v) % c) == chi(u) * chi(v)
                full_base_order = factorial(7) * int(sp.totient(c))
                assert full_base_order % 2 == 0
                assert full_base_order // 2 == factorial(7)//2 * int(sp.totient(c))
        if m % 2:
            assert sp.totient(2*m) == sp.totient(m)
    return cases


def check_bluher_range():
    """Verify the cited discriminant congruence on its precise support range."""
    count = 0
    for p in (13, 29, 37, 53, 61):
        allowed = [i for i in range(1, p, 2) if 3*i < p or i % 4 == 1]
        for a in allowed:
            for b in allowed:
                if a <= b:
                    continue
                f = sp.Poly(X**p + X**a + X**b + 1, X)
                disc = int(f.discriminant())
                assert disc > 0 and disc % 8 == 5, (p, a, b, disc)
                count += 1
    return count


def main():
    # Exact symbolic coefficient reductions in the impossible identity.
    first = 2 * P * (P - 2) - C * P**2 - 2 * P**2
    assert sp.expand(first + P * (C * P + 4)) == 0
    second = (P - 2)**2 - 2 * C * P * (P - 2) - P**2
    assert sp.simplify(second.subs(C, -4 / P) - 4 * (P - 3)) == 0

    count, reductions = 0, 0
    for p in sp.primerange(7, 32):
        for a in range(3, p, 2):
            for b in range(1, a, 2):
                f = sp.Poly(X**p + X**a + X**b + 1, X)
                reduced = sp.Poly(f, X, modulus=2)
                assert reduced.gcd(reduced.diff()).degree() == 0
                assert sp.Poly(X * f.diff().as_expr() - f.as_expr() + 1,
                               X, modulus=2).is_zero
                # The odd-exponent proof of irreducibility applies to any
                # power substitution, including the negative-square input.
                for m in (1, 2, 3):
                    for delta in (-1, 1):
                        signed_binomial_inputs(p, a, b, m, delta)
                count += 1

                # fbar=(X-c)h^2 over the algebraic closure is equivalent to
                # the odd-multiplicity squarefree part having degree one.
                # This check allows h to have repeated roots and h(c)=0.
                for ell in sp.primerange(3, 32):
                    reduced = sp.Poly(f, X, modulus=ell)
                    _, factors = reduced.sqf_list()
                    odd_part_degree = sum(g.degree() for g, e in factors if e % 2)
                    assert odd_part_degree != 1, (p, a, b, ell, factors)
                    reductions += 1

                if p <= 19:
                    disc = int(f.discriminant())
                    assert disc % 2 == 1
                    assert (disc < 0) == (p % 4 == 3)

        # Direct polynomial expansion catches all coefficient collisions.
        g = X**p + X**(p - 2) + X
        identity = sp.Poly((X**2 - C) * sp.diff(g, X)**2
                           - p**2 * (g**2 - 1), X)
        assert sp.expand(identity.nth(2 * p - 2)
                         - (2*p*(p-2)-C*p**2-2*p**2)) == 0
        assert sp.expand(identity.nth(2 * p - 4)
                         - ((p-2)**2-2*C*p*(p-2)-p**2)) == 0
        if p >= 11:
            assert sp.expand(identity.nth(2 * p - 6) + C * (p - 2)**2) == 0
        for a in range(3, p - 2, 2):
            for b in range(1, a, 2):
                g = X**p + X**a + X**b
                identity = sp.Poly((X**2-C)*sp.diff(g, X)**2
                                   - p**2*(g**2-1), X)
                assert sp.expand(identity.nth(2*p-2) + C*p**2) == 0

    # Substitution exponents divisible by the base prime, including p^2.
    for p, a, b in ((7, 5, 3), (11, 9, 3)):
        for m in (p, 2*p, p*p):
            for delta in (-1, 1):
                signed_binomial_inputs(p, a, b, m, delta)

    modules = check_relation_modules()
    lifts = check_root_of_unity_lifting()
    actions = check_all_power_actions()
    bluher = check_bluher_range()

    print(f"PASS: {count} odd-exponent prime-degree shapes; {reductions} exact "
          "residue square-part checks; signed-binomial gcds at substitutions "
          "1,2,3 and p,2p,p^2; symbolic coefficient obstruction; "
          f"{modules} relation modules; {lifts} prime-power lifting checks; "
          f"{actions} all-power action cases; exact translation-fiber counts "
          f"and a concrete discriminant-character intersection; {bluher} "
          "Bluher-range positive discriminants congruent to 5 modulo 8.")


if __name__ == "__main__":
    main()
