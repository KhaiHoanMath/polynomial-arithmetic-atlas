#!/usr/bin/env python3
"""Exact finite checks for the all-index binary-Stern Frobenius theorem.

The mathematical proof, including the unlimited dyadic-stability argument,
is in content/named-updates/2026-12-07-second/binary-stern.html.
No bounded factorization search is used to extrapolate irreducibility.
"""

from collections import Counter
from functools import lru_cache
from math import comb
import warnings

import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning


X = sp.Symbol("X")
warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)


@lru_cache(None)
def stern(n):
    if n < 2:
        return sp.Poly(n, X, domain=sp.ZZ)
    if n % 2 == 0:
        seed = stern(n // 2)
        return sp.Poly.from_dict({(2 * i,): c for (i,), c in seed.terms()}, X)
    return sp.Poly(X, X) * stern(n - 1) + stern(n + 1)


def signed_order(d):
    r, value = 1, 2 % d
    while value not in (1, d - 1):
        r += 1
        value = 2 * value % d
    return r


def expected_degrees(n):
    answer = Counter()
    for d in sp.divisors(n):
        if d == 1:
            continue
        e = signed_order(d)
        numerator = int(sp.totient(d))
        assert numerator % (2 * e) == 0
        answer[e] += numerator // (2 * e)
    assert sum(d * count for d, count in answer.items()) == (n - 1) // 2
    return answer


def main():
    previous, current = sp.Poly(0, X, modulus=2), sp.Poly(1, X, modulus=2)
    for n in range(1, 302):
        reduced = sp.Poly(stern(n), X, modulus=2)
        assert reduced == current
        explicit = sum((comb(n - 1 - j, j) % 2) * X**j
                       for j in range((n - 1) // 2 + 1))
        assert current == sp.Poly(explicit, X, modulus=2)
        if n > 1 and n % 2:
            assert current.gcd(current.diff()).degree() == 0
            _, factors = current.factor_list()
            actual = Counter()
            for factor, multiplicity in factors:
                assert multiplicity == 1
                actual[factor.degree()] += 1
            predicted = expected_degrees(n)
            assert actual == predicted, (n, actual, predicted)
            criterion = bool(sp.isprime(n) and signed_order(n) == (n - 1) // 2)
            assert (len(factors) == 1) == criterion
        previous, current = current, current + sp.Poly(X, X, modulus=2) * previous

    # Examples in the proof, including the cases outside the primitive-root rule.
    for p in (7, 23, 47, 71):
        assert sp.isprime(p)
        assert int(sp.n_order(2, p)) == (p - 1) // 2
        assert ((p - 1) // 2) % 2 == 1
        assert signed_order(p) == (p - 1) // 2
    for p in (19, 23, 47, 59, 67, 71):
        assert sp.isprime(p) and p % 4 == 3
        assert signed_order(p) == (p - 1) // 2
        assert stern(p).degree() % 2 == 1
        assert stern(p).TC() == stern(p).LC() == 1
        # Check the substitution normalization directly from the defining recurrence.
        for j in range(1, 5):
            substituted = sp.Poly.from_dict(
                {(2**j * i,): c for (i,), c in stern(p).terms()}, X)
            assert stern(2**j * p) == substituted

    # The dyadic Capelli exception would force a rational fourth power with
    # two-adic valuation -2*d. It never meets the divisibility requirement
    # for any odd d; these are illustrative checks of the displayed arithmetic.
    assert all((-2 * d) % 4 == 2 for d in range(1, 100, 2))
    print("PASS: original recurrence, Fibonacci formula and exact modular factor "
          "degrees at every odd index through 301; primitive and signed-order "
          "examples; dyadic substitution identities at six additional seeds.")


if __name__ == "__main__":
    main()
