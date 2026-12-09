#!/usr/bin/env python3
"""Replay every finite input for six complete all-power Stern composition families.

Only the standard library is used.  Every factor in the JSON certificate is
proved irreducible by finite-field Frobenius powers; factor products, distinctness,
prime cycle witnesses, quadratic characters, and the square-composition
factorizations are checked independently.  The proof for every positive exponent is
in stern-even-towers.html, not an extrapolation from a bounded computation.
"""

from functools import lru_cache
from math import isqrt, lcm, gcd as integer_gcd
from pathlib import Path
import json


def prime(n):
    return n >= 2 and all(n % a for a in range(2, isqrt(n) + 1))


def trim(a, p):
    a = [x % p for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def sub(a, b, p):
    c = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] -= x
    return trim(c, p)


def mul(a, b, p):
    if not a or not b:
        return []
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c, p)


def rem(a, b, p):
    a, b = trim(a, p), trim(b, p)
    assert b
    inverse = pow(b[-1], -1, p)
    while len(a) >= len(b):
        degree = len(a) - len(b)
        c = a[-1] * inverse % p
        for i, x in enumerate(b):
            a[degree + i] = (a[degree + i] - c * x) % p
        a = trim(a, p)
    return a


def gcd(a, b, p):
    a, b = trim(a, p), trim(b, p)
    while b:
        a, b = b, rem(a, b, p)
    if not a:
        return []
    inverse = pow(a[-1], -1, p)
    return [(x * inverse) % p for x in a]


def powmod(a, exponent, f, p):
    result, a = [1], rem(a, f, p)
    while exponent:
        if exponent % 2:
            result = rem(mul(result, a, p), f, p)
        a = rem(mul(a, a, p), f, p)
        exponent //= 2
    return result


def irreducible(f, p):
    """Rabin's exact finite-field irreducibility criterion."""
    n = len(f) - 1
    assert n >= 1 and f[-1] == 1
    x = rem([0, 1], f, p)
    powers = [x]
    for _ in range(n):
        powers.append(powmod(powers[-1], p, f, p))
    if powers[n] != x:
        return False
    return all(
        gcd(f, sub(powers[n // q], x, p), p) == [1]
        for q in range(2, n + 1) if prime(q) and n % q == 0
    )


def check_factorization(coefficients, row):
    p = row["prime"]
    assert prime(p), p
    factors = row["factors"]
    assert len({tuple(f) for f in factors}) == len(factors)
    product = [1]
    for f in factors:
        assert all(0 <= a < p for a in f)
        assert irreducible(f, p), (p, f)
        product = mul(product, f, p)
    assert product == trim(coefficients, p), (p, product, coefficients)
    return [len(f) - 1 for f in factors]


def square_substitute(a):
    result = [0] * (2 * len(a) - 1)
    result[::2] = a
    return result


def cube_substitute(a):
    result = [0] * (3 * len(a) - 2)
    result[::3] = a
    return result


@lru_cache(None)
def stern(n):
    if n < 2:
        return [n]
    if n % 2 == 0:
        return square_substitute(stern(n // 2))
    left = [0] + square_substitute(stern(n // 2))
    right = square_substitute(stern(n // 2 + 1))
    left += [0] * max(0, len(right) - len(left))
    for i, coefficient in enumerate(right):
        left[i] += coefficient
    return left


def determinant(matrix):
    """Fraction-free Bareiss determinant, including row pivoting."""
    a = [row[:] for row in matrix]
    n, sign, previous = len(a), 1, 1
    assert all(len(row) == n for row in a)
    if n == 0:
        return 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def discriminant(coefficients):
    n = len(coefficients) - 1
    assert n > 0 and coefficients[-1] == 1
    derivative = [i * coefficients[i] for i in range(1, n + 1)]
    f, g = coefficients[::-1], derivative[::-1]
    size = 2 * n - 1
    matrix = []
    for shift in range(n - 1):
        row = [0] * size
        row[shift:shift + len(f)] = f
        matrix.append(row)
    for shift in range(n):
        row = [0] * size
        row[shift:shift + len(g)] = g
        matrix.append(row)
    return (-1)**(n * (n - 1) // 2) * determinant(matrix)


def verify_prime_certificates(certificates):
    """Lucas certificates: a has order p-1 modulo every prime divisor of p."""
    proven = {2}
    for text in sorted(certificates, key=int):
        n = int(text)
        assert n > 2
        row = certificates[text]
        product = 1
        seen = set()
        for q, exponent in row["factors"]:
            assert q in proven and q not in seen and exponent >= 1
            seen.add(q)
            product *= q**exponent
        assert product == n - 1
        a = row["witness"]
        assert 1 < a < n and pow(a, n - 1, n) == 1
        assert all(
            integer_gcd(pow(a, (n - 1) // q, n) - 1, n) == 1
            for q in seen
        )
        proven.add(n)
    return proven


def check_all_powers(root):
    path = root / "content/named-updates/2026-12-10-continuation/stern-all-power-certificates.json"
    data = json.loads(path.read_text())
    proven = verify_prime_certificates(data["prime_certificates"])
    assert [r["seed"] for r in data["seeds"]] == [13, 21, 29, 33, 37, 41]
    reductions = factors = 0
    for record in data["seeds"]:
        h, n, a = record["seed"], record["degree"], record["coefficients"]
        assert a == stern(h) and n == len(a) - 1
        assert all(coefficient in (0, 1) for coefficient in a)
        # Rouché on |X|=2: the leading monomial strictly dominates.
        assert sum(a[i] * 2**i for i in range(n)) < 2**n
        D = record["discriminant"]
        assert discriminant(a) == D
        primes = record["discriminant_factors"]
        assert len(set(primes)) == len(primes)
        product = 1
        for q in primes:
            assert q in proven
            product *= q
        assert product == abs(D) and D % 4 == 1
        assert integer_gcd(D, 6) == 1
        assert [r["ell"] for r in record["radicals"]] == [
            ell for ell in range(2, 4 * n) if prime(ell)
        ]
        for row in record["radicals"]:
            ell, p, eta = row["ell"], row["prime"], row["root_of_unity"]
            assert prime(ell) and ell < 4 * n
            degrees = check_factorization(a, row)
            assert p % ell == 1 and 1 < eta < p and pow(eta, ell, p) == 1
            characters = row["characters"]
            assert len(characters) == len(degrees)
            assert all(0 <= c < ell for c in characters)
            assert [
                pow((-1)**d * f[0] % p, (p - 1) // ell, p)
                for d, f in zip(degrees, row["factors"])
            ] == [pow(eta, c, p) for c in characters]
            M = lcm(*degrees)
            values = [M // d * c % ell for d, c in zip(degrees, characters)]
            assert M == row["frobenius_power"]
            assert values == row["translation_values"] and len(set(values)) > 1
            assert sum(d * v for d, v in zip(degrees, values)) % ell == 0
            reductions += 1
            factors += len(degrees)
        print(
            f"h={h}: fundamental discriminant {D}; every prime ell<{4*n} "
            f"verified ({len(record['radicals'])} witnesses).",
            flush=True,
        )
    assert reductions == 97
    print(
        f"All-power inputs: {reductions} radical witnesses, {factors} "
        f"irreducible factors, six exact discriminants, "
        f"and {len(proven)-1} recursive Lucas primality certificates."
    )
    print("The accompanying theorem determines every positive integer m.")


def main():
    root = Path(__file__).resolve().parents[1]
    path = root / "content/named-updates/2026-12-10-continuation/stern-even-certificates.json"
    data = json.loads(path.read_text())
    assert [r["seed"] for r in data["seeds"]] == [13, 21, 29, 33, 37, 41]
    reductions = factors = 0
    for record in data["seeds"]:
        h, n, a = record["seed"], record["degree"], record["coefficients"]
        assert a == stern(h)
        assert n == (h - 1) // 2 == len(a) - 1
        assert n >= 4 and n % 2 == 0 and a[0] == a[-1] == 1
        derivative = [i * a[i] for i in range(1, len(a))]
        assert gcd(a, derivative, 2) == [1], (h, "even discriminant")
        assert gcd(a, derivative, 3) == [1], (h, "discriminant divisible by three")
        rows = {}
        for row in record["reductions"]:
            p = row["prime"]
            assert p not in rows
            degrees = check_factorization(a, row)
            rows[p] = (degrees, row)
            reductions += 1
            factors += len(degrees)
        witnesses = record["witnesses"]
        assert rows[witnesses["irreducible"]][0] == [n]
        long_degrees = rows[witnesses["prime_cycle"]][0]
        assert any(2 * q > n and prime(q) for q in long_degrees)
        trans_degrees = rows[witnesses["transposition"]][0]
        assert trans_degrees.count(2) == 1
        assert all(d == 2 or d % 2 for d in trans_degrees)
        p = witnesses["kernel"]
        degrees, row = rows[p]
        assert p > 2
        characters = [
            1 if pow((-1)**d * f[0] % p, (p - 1) // 2, p) == 1 else -1
            for d, f in zip(degrees, row["factors"])
        ]
        assert characters == record["kernel_characters"]
        exponent = lcm(*degrees)
        weight = sum(
            d for d, sign in zip(degrees, characters)
            if sign == -1 and (exponent // d) % 2
        )
        assert weight == row["weight"] and 0 < weight < n and weight % 2 == 0
        # A separate certificate checks the signed Frobenius interpretation:
        # square roots of a square give two degree-d orbits, and a nonsquare
        # gives one degree-2d orbit.
        squared = record["squared_reduction"]
        assert squared["prime"] == p
        actual = check_factorization(square_substitute(a), squared)
        expected = []
        for d, sign in zip(degrees, characters):
            expected.extend([d, d] if sign == 1 else [2 * d])
        assert sorted(actual) == sorted(expected)
        reductions += 1
        factors += len(actual)
        print(
            f"h={h}, d={n}: S_d witnesses verified; p={p}, "
            f"Frobenius exponent={exponent}, sign weight={weight}.",
            flush=True,
        )
        cube = record["cubed_certificate"]
        p, eta = cube["prime"], cube["cube_root"]
        degrees = check_factorization(a, cube)
        assert p % 3 == 1 and 1 < eta < p and pow(eta, 3, p) == 1
        residues = [
            pow((-1)**d * f[0] % p, (p - 1) // 3, p)
            for d, f in zip(degrees, cube["factors"])
        ]
        characters = cube["characters"]
        assert len(characters) == len(degrees)
        assert all(0 <= c < 3 for c in characters)
        assert [pow(eta, c, p) for c in characters] == residues
        exponent = lcm(*degrees)
        values = [exponent // d * c % 3 for d, c in zip(degrees, characters)]
        assert exponent == cube["frobenius_power"]
        assert values == cube["translation_values"]
        assert len(set(values)) > 1
        assert sum(d * c for d, c in zip(degrees, values)) % 3 == 0
        reductions += 1
        factors += len(degrees)
        cubed = {"prime": p, "factors": cube["composition_factors"]}
        actual = check_factorization(cube_substitute(a), cubed)
        expected = []
        for d, c in zip(degrees, characters):
            expected.extend([d, d, d] if c == 0 else [3 * d])
        assert sorted(actual) == sorted(expected)
        reductions += 1
        factors += len(actual)
        print(
            f"  Cubic certificate: p={p}, eta={eta}, Frobenius "
            f"exponent={exponent}, nonconstant values={values}.",
            flush=True,
        )
    assert stern(13) == [1, 1, 1, 0, 0, 1, 1]
    print(
        f"Verified all six seeds: {reductions} reductions, {factors} irreducible "
        "finite-field factors, six discriminants coprime to 6, "
        "and all twelve translation vectors."
    )
    check_all_powers(root)


if __name__ == "__main__":
    main()
