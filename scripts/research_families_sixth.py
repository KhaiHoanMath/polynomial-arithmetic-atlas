#!/usr/bin/env python3
"""Exact certificates for the two complete Wronskian Hermite hook families.

The infinite assertions use the proofs and cited theorems in
content/named-updates/2026-12-08/families-wronskian.html. This script verifies
their finite inputs and checks the algebraic identities independently.
No numerical approximations, internet access, or generated data files are used.
"""

from itertools import combinations
from math import comb, isqrt, prod

import sympy as sp


X = sp.Symbol("X")
Y = sp.Symbol("Y")
POSITIVE_CHAIN = (13, 17, 29, 53, 101, 197, 389, 773, 1493)
TWIST_CHAIN = (7, 11, 19, 31, 59, 107, 211, 419, 827, 1627)
SPLIT_CERTIFICATES = (
    (2, 11, (1, 2), 2),
    (3, 79, (25, 40, 41), 41),
    (4, 73, (13, 36, 70, 71), 13),
    (5, 4111, (784, 2056, 2428, 3051, 4079), 4079),
)


def prime_by_trial_division(p):
    return p >= 2 and all(p % a for a in range(2, isqrt(p) + 1))


def coefficients(d, sign):
    return [
        (-1) ** (d - j) * comb(d, j)
        * prod(2 * i + sign * 3 for i in range(j + 1, d + 1))
        for j in range(d + 1)
    ]


def qpoly(d, sign, variable=Y):
    return sp.Poly.from_list(coefficients(d, sign)[::-1], variable, domain=sp.ZZ)


def val(a, p):
    assert a
    a = abs(a)
    count = 0
    while a % p == 0:
        count += 1
        a //= p
    return count


def wronskian(partition):
    """Definition via the Hermite degree sequence, without Laguerre identities."""
    r = len(partition)
    degrees = tuple(partition[r - 1 - j] + j for j in range(r))
    denominator = prod(b - a for a, b in combinations(degrees, 2))
    hermites = [sp.hermite_prob(n, X) for n in degrees]
    return sp.Poly(sp.wronskian(hermites, X) / denominator, X).as_expr()


def check_identities():
    for sign in (-1, 1):
        for d in range(0, 17):
            expected = (-2) ** d * sp.factorial(d) * sp.assoc_laguerre(
                d, sp.Rational(sign * 3, 2), Y / 2
            )
            q = qpoly(d, sign).as_expr()
            assert sp.expand(q - expected) == 0
            ode = 2 * Y * sp.diff(q, Y, 2) + (2 + sign * 3 - Y) * sp.diff(q, Y) + d * q
            assert sp.expand(ode) == 0
    for n in range(1, 31):
        h = sp.hermite_prob(n + 1, X)
        w = sp.expand((X * sp.diff(h, X) - h) / n)
        if n % 2:
            expected = qpoly((n + 1) // 2, -1, X).as_expr().subs(X, X ** 2)
        else:
            expected = X ** 3 * qpoly((n - 2) // 2, 1, X).as_expr().subs(X, X ** 2)
        assert sp.expand(w - expected) == 0
    for n in range(1, 9):
        direct = wronskian((n, 1))
        conjugate = wronskian((2,) + (1,) * (n - 1))
        assert sp.expand(conjugate - (-sp.I) ** (n + 1) * direct.subs(X, sp.I * X)) == 0


def check_prime_coverings():
    for p in POSITIVE_CHAIN:
        assert prime_by_trial_division(p) and p % 4 == 1
    for p in TWIST_CHAIN:
        assert prime_by_trial_division(p) and p % 4 == 3
    for d in range(6, 884):
        assert any(d + 3 < p <= 2 * d + 1 for p in POSITIVE_CHAIN)
    for d in range(5, 887):
        assert any(d < p <= 2 * d - 3 for p in TWIST_CHAIN)
    # The remaining intervals follow from N(4)=887 and the published factor 1.048.
    assert 131 * (884 + 3) < 125 * (2 * 884 + 1)
    assert 131 * 887 < 125 * (2 * 887 - 3)


def check_local_calculations():
    # Check representative instances at every small degree and both endpoint
    # degrees for each prime in the covering. Valuations are exact integers.
    examples = [(d, next(p for p in POSITIVE_CHAIN if d + 3 < p <= 2 * d + 1))
                for d in range(6, 81)]
    examples += [(d, p) for p in POSITIVE_CHAIN for d in ((p - 1) // 2, p - 4)]
    for d, p in examples:
        k = (p - 3) // 2
        assert 0 < k < d < p and k % 2 == 1
        c = coefficients(d, 1)
        assert [val(a, p) for a in c] == [1] * k + [0] * (d + 1 - k)
        if d <= 80:
            reduction = sp.Poly.from_list(c[::-1], Y, modulus=p)
            h = reduction.exquo(sp.Poly(Y ** k, Y, modulus=p))
            assert h.eval(0) != 0 and sp.gcd(h, h.diff()).degree() == 0


def check_frobenius_table():
    for d, p, roots, nonsquare in SPLIT_CERTIFICATES:
        assert prime_by_trial_division(p)
        assert len(set(roots)) == d and 0 not in roots
        q = qpoly(d, 1)
        product = sp.Poly(prod(Y - a for a in roots), Y, modulus=p)
        assert product == sp.Poly(q, Y, modulus=p)
        assert [a for a in roots if pow(a, (p - 1) // 2, p) == p - 1] == [nonsquare]
        # Physicists' normalization replaces every squared root by its half.
        inverse_two = pow(2, -1, p)
        assert sum(pow(a * inverse_two % p, (p - 1) // 2, p) == p - 1 for a in roots) == 1


def check_twists():
    for d in range(1, 17):
        q = qpoly(d, -1)
        D = 2 ** (d * (d - 1) // 2) * prod(
            j ** j * (2 * j - 3) ** (j - 1) for j in range(1, d + 1)
        )
        assert sp.discriminant(q.as_expr(), Y) == D
        if d >= 3 and d % 2:
            r = (d - 1) // 2
            P = prod(range(1, 2 * d - 2, 2))
            representative = 2 ** r * prod(range(1, d + 1, 2)) * prod(
                4 * j - 1 for j in range(1, r + 1)
            )
            quotient = sp.Rational(P * D, representative)
            assert isqrt(int(quotient.p)) ** 2 == quotient.p
            assert isqrt(int(quotient.q)) ** 2 == quotient.q
    # A separate exact degree-six Galois calculation checks the exceptional
    # signed action. The proof in the note does not depend on this computation.
    exceptional = 8 * X ** 6 + 36 * X ** 4 + 18 * X ** 2 - 3
    group, in_alternating = sp.polys.numberfields.galois_group(exceptional, X)
    assert group.order() == 24 and not in_alternating
    ordinary = X ** 6 + 9 * X ** 4 + 9 * X ** 2 - 3
    group, in_alternating = sp.polys.numberfields.galois_group(ordinary, X)
    assert group.order() == 48 and not in_alternating


if __name__ == "__main__":
    check_identities()
    check_prime_coverings()
    check_local_calculations()
    check_frobenius_table()
    check_twists()
    print("Wronskian hook certificates passed: identities, prime coverings, local factors, Frobenius witnesses, discriminants and normalization exception.")
