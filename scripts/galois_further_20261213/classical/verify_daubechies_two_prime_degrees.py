#!/usr/bin/env python3
"""Exact exhaustive finite bridge for every odd two-prime-support degree."""

from fractions import Fraction
from math import factorial, gcd, isqrt
from pathlib import Path
import json

from verify_daubechies_degree_classes import sieve


HERE = Path(__file__).resolve().parent


def main():
    large_primes = [p for p in sieve(652) if p >= 17]
    assert len(large_primes) == 112
    expected = {}
    for p in (3, 5, 7, 11, 13):
        for q in large_primes:
            bound = (p * q) ** 2
            pa = p
            while pa * q < bound:
                qb = q
                while pa * qb < bound:
                    n = pa * qb
                    assert n not in expected
                    expected[n] = (p, q)
                    qb *= q
                pa *= p
    assert len(expected) == 3143
    assert max(expected) == 18478967

    data = json.loads((HERE / "daubechies_two_prime_witnesses.json").read_text())
    rows = data["witnesses"]
    assert len(rows) == len(expected)
    largest = max(row["witness"] for row in rows)
    assert largest == 18478973
    divisors = sieve(isqrt(largest))

    def prime(value):
        assert 2 <= value <= largest
        for p in divisors:
            if p * p > value:
                return True
            if value % p == 0:
                return False
        return True

    seen = set()
    for row in rows:
        n, p, q, r = (
            row["degree"], row["small_prime"], row["large_prime"], row["witness"]
        )
        assert n in expected and expected[n] == (p, q)
        assert n not in seen
        seen.add(n)
        assert n + 4 <= r <= 2 * n - 2
        assert gcd(n, r - 1) == 1
        assert prime(r)
    assert seen == set(expected)

    # Rational certificates for every new elementary numerical endpoint.
    assert sum(Fraction(4) ** j / factorial(j) for j in range(9)) > 51
    assert Fraction(5, 2) ** 10 > 8489
    assert Fraction(25, 84) - Fraction(1, 4) == Fraction(1, 21)
    assert Fraction(3, 5) - Fraction(1, 2) == Fraction(1, 10)
    assert 653 > 50 * 13
    assert 653 > 32 * 10
    assert 17 ** 2 > 50

    print(json.dumps({
        "status": "PASS",
        "scope": "Every odd n>=3 with omega(n)<=2 has Galois group S_n.",
        "finite_supports": 5 * len(large_primes),
        "complete_finite_degrees": len(expected),
        "exact_prime_witnesses": len(rows),
        "exceptional_degrees": [],
        "maximum_degree": max(expected),
        "maximum_witness_prime": largest,
        "arithmetic": "Exact integer and rational arithmetic; standard library only.",
    }, indent=2))


if __name__ == "__main__":
    main()
