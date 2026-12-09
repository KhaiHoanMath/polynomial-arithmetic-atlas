#!/usr/bin/env python3
"""Exact supplementary checks for the complete windmill degree ranges.

The infinite proofs are in windmill-residue-complete.html. This checker is
deliberately finite: it checks discriminants independently by Sylvester
determinants, all wild coefficient primes in bounded degree ranges, and explicit
local transposition witnesses. It uses Python's standard library only.
"""
import json
from math import gcd, isqrt, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'content/named-updates/2026-12-10-continuation/windmill-residue-certificates.json'


def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def factor_small(n):
    assert n >= 1
    original, factors, d = n, [], 2
    while d * d <= n:
        if n % d == 0:
            exponent = 0
            while n % d == 0:
                n //= d
                exponent += 1
            assert trial_prime(d)
            factors.append((d, exponent))
        d += 1
    if n > 1:
        assert trial_prime(n)
        factors.append((n, 1))
    assert prod(p ** e for p, e in factors) == original
    return factors


def valuation(n, p):
    assert n and trial_prime(p)
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def bareiss_determinant(matrix):
    """Fraction-free exact determinant, with row pivoting."""
    a = [row[:] for row in matrix]
    size, sign, previous = len(a), 1, 1
    assert all(len(row) == size for row in a)
    for k in range(size - 1):
        pivot_row = next((i for i in range(k, size) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def discriminant_by_sylvester(n, p):
    # Descending coefficients are constructed without using the closed formula.
    f = [1, -1] + [0] * (n - 2) + [-p]
    derivative = [(n - i) * f[i] for i in range(n)]
    m, size = n - 1, 2 * n - 1
    matrix = []
    for shift in range(m):
        matrix.append([0] * shift + f + [0] * (m - shift - 1))
    for shift in range(n):
        matrix.append([0] * shift + derivative + [0] * (n - shift - 1))
    assert len(matrix) == size
    return (-1) ** (n * (n - 1) // 2) * bareiss_determinant(matrix)


def gamma(n, p):
    return p * n ** n + (n - 1) ** (n - 1)


def check_wild(n, p):
    assert trial_prime(p) and p % 2 and (n - 1) % p == 0
    value = gamma(n, p)
    assert valuation(value, p) == 1
    b = value // p
    assert b > 0 and b % 2 and b % p
    assert isqrt(b) ** 2 != b
    return b


def odd_admissible(n):
    return n >= 3 and n % 2 and n % 8 != 1 and len(factor_small(n)) != 1


def even_admissible(n):
    return n >= 4 and n % 2 == 0 and all(
        r % 8 != (n - 1) % 8 for r, _ in factor_small(n - 1))


def main():
    data = json.loads(DATA.read_text())
    assert data['schemaVersion'] == 1

    determinant_cases = 0
    for n in range(2, data['discriminantMaxDegree'] + 1):
        for p in data['discriminantCoefficientPrimes']:
            assert trial_prime(p) and p % 2
            expected = (-1) ** ((n - 1) * (n + 2) // 2) * p ** (n - 2) * gamma(n, p)
            assert discriminant_by_sylvester(n, p) == expected
            determinant_cases += 1
    assert determinant_cases == data['expectedCounts']['sylvesterDiscriminants']

    odd_degrees = [n for n in range(3, data['oddDegreeBound'] + 1) if odd_admissible(n)]
    odd_wild = 0
    for n in odd_degrees:
        for p, _ in factor_small(n - 1):
            if p == 2:
                continue
            b = check_wild(n, p)
            assert b % 8 == n % 8 != 1
            odd_wild += 1
    assert len(odd_degrees) == data['expectedCounts']['oddDegrees']
    assert odd_wild == data['expectedCounts']['oddWildPrimes']

    even_degrees = [n for n in range(4, data['evenDegreeBound'] + 1) if even_admissible(n)]
    even_wild = 0
    for n in even_degrees:
        q = n - 1
        for p, _ in factor_small(q):
            b = check_wild(n, p)
            assert b % 8 == q * p % 8 != 1
            even_wild += 1
        for p in (3, 5, 7, 11):
            if q % p:
                value = gamma(n, p)
                assert value % p and value % 8 == q % 8
                if n % 8 != 2:
                    assert isqrt(value) ** 2 != value
        if n % 8 == 2:
            assert not trial_prime(q)
            assert len(factor_small(n)) != 1
    assert len(even_degrees) == data['expectedCounts']['evenDegrees']
    assert even_wild == data['expectedCounts']['evenWildPrimes']

    prime_power_cases = 0
    for q in range(3, data['primePowerPredecessorBound'] + 1, 2):
        factors = factor_small(q)
        if len(factors) != 1:
            continue
        r, e = factors[0]
        n, exponent = q + 1, e * q - 1
        b = check_wild(n, r)
        assert b == n ** n + r ** exponent
        assert exponent >= e and gcd(r, n) == 1
        # If B were square, coprime prime-power factors force this difference
        # to vanish. Its residue is 3, excluding every q>3 simultaneously.
        assert (2 * pow(n, n // 2, q) - pow(r, exponent, q) + 1) % q == 3 % q
        if q > 3:
            assert 3 % q != 0
        else:
            assert b == 265 and 16 ** 2 < b < 17 ** 2
        prime_power_cases += 1
    assert prime_power_cases == data['expectedCounts']['primePowerWildPrimes']

    witnesses = data['transpositionWitnesses']
    assert len({(row['degree'], row['coefficientPrime']) for row in witnesses}) == len(witnesses)
    for row in witnesses:
        n, p, ell = row['degree'], row['coefficientPrime'], row['transpositionPrime']
        assert trial_prime(p) and p % 2 and trial_prime(ell) and ell % 2 and ell != p
        q = n - 1
        assert q % p == 0 and n * q % ell != 0
        value = gamma(n, p)
        assert valuation(value, ell) == row['discriminantValuation']
        assert row['discriminantValuation'] % 2
        beta = q * pow(n, -1, ell) % ell
        assert beta == row['doubleRoot'] and beta
        assert (pow(beta, n, ell) - pow(beta, q, ell) - p) % ell == 0
        assert pow(beta, n - 2, ell) * (n * beta - q) % ell == 0
        assert n * pow(beta, n - 2, ell) % ell != 0
    assert len(witnesses) == data['expectedCounts']['localWitnesses']

    for s in range(101):
        assert odd_admissible(24 * s + 15)
        assert odd_admissible(24 * s + 21)
    progression_cases = 0
    for s in range(data['oddProgressionParameterBound'] + 1):
        for n, plus_divisor, power_two_predecessor in (
                (60 * s + 47, 5, False),
                (120 * s + 59, 5, False),
                (168 * s + 5, 7, False),
                (2 ** (6 * s + 2) + 1, 7, True)):
            assert n >= 5 and n % 6 == 5
            assert (pow(n, n, 3) - 2 * pow(n - 1, (n - 1) // 2, 3)) % 3 == 0
            assert (pow(n, n, plus_divisor)
                    + 2 * pow(n - 1, (n - 1) // 2, plus_divisor)) % plus_divisor == 0
            if power_two_predecessor:
                assert n - 1 == 2 ** (6 * s + 2)
            else:
                assert n % 8 in (3, 5, 7)
            progression_cases += 1
    assert progression_cases == data['expectedCounts']['oddProgressionCases']
    candidate_identities = 0
    for n in data['primePowerSquareIdentityDegrees']:
        assert n >= 3 and n % 2 and len(factor_small(n)) == 1
        qroot = (n - 1) ** ((n - 1) // 2)
        assert 2 * qroot + 1 < n ** n
        for sign in (-1, 1):
            candidate = n ** n + sign * 2 * qroot
            square_root = n ** n + sign * qroot
            assert gamma(n, candidate) == square_root ** 2
            candidate_identities += 1
    assert candidate_identities == data['expectedCounts']['primePowerSquareIdentities']
    for base, factors in ((15, (3, 5)), (21, (3, 7)), (35, (5, 7)), (161, (7, 23))):
        assert prod(factors) == base and all(trial_prime(r) for r in factors)
        for exponent in (1, 3, 5, 7, 9):
            q = base ** exponent
            assert all(r % 8 != q % 8 for r in factors)
            if base == 161:
                assert (q + 1) % 3 == 0 and pow(q, q, 3) == 2
            else:
                assert (q + 1) % 8 != 2
    fermat_factors = data['fermatNumberFactorizations']
    for row in fermat_factors:
        j, factors = row['index'], row['primeFactors']
        assert prod(factors) == 2 ** (2 ** j) + 1
        assert all(trial_prime(r) for r in factors)
        for r in factors:
            if j >= 2:
                assert pow(2, 2 ** j, r) == r - 1
                assert pow(2, 2 ** (j + 1), r) == 1
                assert r % 8 == 1
    for s in range(2, len(fermat_factors) + 1):
        n = 2 ** (2 ** s)
        assert prod(prod(row['primeFactors']) for row in fermat_factors[:s]) == n - 1
        assert n % 8 == 0
        assert all(r % 8 != 7 for row in fermat_factors[:s] for r in row['primeFactors'])

    print(f'Verified {determinant_cases} discriminants by independent exact Sylvester determinants.')
    print(f'Verified {odd_wild} wild primes in {len(odd_degrees)} odd admissible degrees, and '
          f'{even_wild} wild primes in {len(even_degrees)} even admissible degrees.')
    print(f'Verified the factor-splitting obstruction at {prime_power_cases} odd prime-power predecessors.')
    print(f'Verified {len(witnesses)} explicit odd-valuation primes and their unique double roots.')
    print(f'Verified {progression_cases} odd-progression residue cases and '
          f'{candidate_identities} exact prime-power discriminant-square identities.')
    print('Verified the displayed progression, odd-power, and Fermat-number constructions in exact sample ranges.')


if __name__ == '__main__':
    main()
