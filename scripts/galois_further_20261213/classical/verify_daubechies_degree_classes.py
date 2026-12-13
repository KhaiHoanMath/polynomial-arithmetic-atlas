#!/usr/bin/env python3
"""Exact finite proof bridge for the Daubechies degree-class theorem.

Standard library only. Reconstructs the entire finite parameter range rather
than trusting a list of degrees; checks each witness by exact trial division;
and verifies every exceptional Frobenius factor by Rabin's criterion.
Run from any working directory. No machine-specific paths are used.
"""

from collections import Counter
from fractions import Fraction
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent


def sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * (
                (limit - p * p) // p + 1
            )
    return [p for p in range(2, limit + 1) if flags[p]]


def prime_divisors(value):
    out = []
    d = 2
    while d * d <= value:
        if value % d == 0:
            out.append(d)
            while value % d == 0:
                value //= d
        d += 1
    if value > 1:
        out.append(value)
    return out


def finite_parameters():
    parameters = {}
    supports = 0
    counts = Counter()
    for radical in range(3, 1201, 2):
        primes = prime_divisors(radical)
        product = 1
        for p in primes:
            product *= p
        if product != radical:
            continue
        supports += 1
        bound = 50 * radical * radical - 4

        def recurse(i, degree):
            if i == len(primes):
                assert degree not in parameters
                parameters[degree] = radical
                counts[len(primes)] += 1
                return
            while degree <= bound:
                recurse(i + 1, degree)
                degree *= primes[i]

        recurse(0, radical)
    assert supports == 485
    assert len(parameters) == 6453
    assert max(parameters) == 70327359
    assert dict(counts) == {1: 408, 2: 2811, 3: 3019, 4: 215}
    return parameters, supports, counts


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def subtract(a, b, p):
    return trim([
        ((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p
        for i in range(max(len(a), len(b)))
    ])


def multiply(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return trim(out)


def remainder(a, b, p):
    a, b = trim(a), trim(b)
    assert b
    inverse = pow(b[-1], -1, p)
    while len(a) >= len(b):
        offset = len(a) - len(b)
        coefficient = a[-1] * inverse % p
        for j, value in enumerate(b):
            a[offset + j] = (a[offset + j] - coefficient * value) % p
        a = trim(a)
    return a


def poly_gcd(a, b, p):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, remainder(a, b, p)
    if not a:
        return []
    inverse = pow(a[-1], -1, p)
    return [(x * inverse) % p for x in a]


def power_mod(a, exponent, modulus, p):
    out = [1]
    a = remainder(a, modulus, p)
    while exponent:
        if exponent & 1:
            out = remainder(multiply(out, a, p), modulus, p)
        a = remainder(multiply(a, a, p), modulus, p)
        exponent //= 2
    return out


def assert_irreducible(f, p):
    assert len(f) >= 2 and f[-1] == 1
    assert all(isinstance(x, int) and 0 <= x < p for x in f)
    degree = len(f) - 1
    x = remainder([0, 1], f, p)
    frobenius = [x]
    for _ in range(degree):
        frobenius.append(power_mod(frobenius[-1], p, f, p))
    assert frobenius[degree] == x
    for r in prime_divisors(degree):
        assert poly_gcd(f, subtract(frobenius[degree // r], x, p), p) == [1]


def main():
    data = json.loads((HERE / "daubechies_smooth_prime_witnesses.json").read_text())
    exceptional = json.loads((HERE / "daubechies_small_frobenius.json").read_text())
    parameters, support_count, counts = finite_parameters()
    rows = data["witnesses"]
    assert data["bound_modulus"] == 1200
    assert data["exceptional_degrees"] == [3, 5, 9, 21]
    assert len(rows) == 6449
    maximum = max(row["prime"] for row in rows)
    assert maximum == 70327373
    divisors = sieve(isqrt(maximum))

    def is_prime(value):
        if value < 2:
            return False
        assert value <= maximum
        for p in divisors:
            if p * p > value:
                return True
            if value % p == 0:
                return False
        return True

    witnessed = set()
    for row in rows:
        n, radical, q = row["degree"], row["radical"], row["prime"]
        assert n in parameters and parameters[n] == radical
        assert n not in witnessed
        witnessed.add(n)
        assert n + 4 <= q <= 2 * n - 2
        assert gcd(n, q - 1) == 1
        assert is_prime(q)
        r, ell = 2 * n + 1 - q, q - n - 1
        assert r >= 3 and ell >= 3 and r + ell == n and gcd(r, ell) == 1
    remaining = sorted(set(parameters) - witnessed)
    assert remaining == [3, 5, 9, 21]
    for n in remaining:
        assert not any(
            is_prime(q) and gcd(n, q - 1) == 1
            for q in range(n + 4, 2 * n - 1)
        )

    cases = exceptional["cases"]
    assert sorted(case["degree"] for case in cases) == remaining
    checked_reductions = set()
    checked_factors = set()
    reduction_summary = []
    for case in cases:
        n = case["degree"]
        assert set(case["certificates"]) == {
            "point_stabilizer_cycle", "transposition_power"
        }
        for role, cert in case["certificates"].items():
            p = cert["prime"]
            assert is_prime(p)
            factors = cert["factors"]
            degrees = sorted(len(f) - 1 for f in factors)
            assert sorted(cert["degrees"]) == degrees
            wanted = [1, n - 1] if role == "point_stabilizer_cycle" else sorted([2, n - 2])
            assert degrees == wanted
            actual = [comb(n + j, j) % p for j in range(n + 1)]
            assert actual[-1] != 0
            result = [cert["unit"] % p]
            assert result != [0]
            for f in factors:
                assert_irreducible(f, p)
                result = multiply(result, f, p)
                checked_factors.add((p, tuple(f)))
            assert result == actual
            derivative = [(i * actual[i]) % p for i in range(1, len(actual))]
            assert poly_gcd(actual, derivative, p) == [1]
            checked_reductions.add((n, p))
            reduction_summary.append({"degree": n, "prime": p, "role": role, "factor_degrees": degrees})
    assert len(checked_reductions) == 7
    assert len(checked_factors) == 14

    # Exact elementary inequalities used to make analytic endpoints explicit.
    # e < 5/2 + (1/6)/(1-1/4) = 49/18 < 11/4, by the series-tail ratio.
    assert Fraction(49, 18) < Fraction(11, 4)
    assert Fraction(11, 4) ** 6 < 450
    exp_partial = sum(Fraction(7, 2) ** j / factorial(j) for j in range(9))
    assert exp_partial > 29
    assert Fraction(210, 841) < Fraction(1, 4)
    assert Fraction(841, 7) > 120
    assert Fraction(3, 5) - Fraction(1, 3) == Fraction(4, 15)
    assert Fraction(3, 5) - Fraction(1, 3) - Fraction(1, 4) == Fraction(1, 60)

    report = {
        "status": "PASS",
        "scope_A": "odd n>=3, rad(n)<=1200",
        "scope_B": "odd n>=3, least_prime_factor(n)>=12*omega(n)+1",
        "squarefree_supports": support_count,
        "complete_finite_degrees": len(parameters),
        "counts_by_distinct_prime_factors": dict(sorted(counts.items())),
        "trial_division_prime_witnesses": len(rows),
        "maximum_degree": max(parameters),
        "maximum_witness_prime": maximum,
        "exceptional_degrees": remaining,
        "distinct_squarefree_reductions": len(checked_reductions),
        "distinct_rabin_verified_factors": len(checked_factors),
        "frobenius_certificates": reduction_summary,
        "arithmetic": "Exact integer, rational, and finite-field polynomial arithmetic; standard library only.",
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
