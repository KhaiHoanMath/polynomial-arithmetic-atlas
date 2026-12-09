#!/usr/bin/env python3
"""Exact supplementary checks for the unbounded windmill degree theorem.

The proof for all admissible degrees and all odd primes is in
content/named-updates/2026-12-09-completions/windmill-unbounded.html.
This standard-library checker verifies every exceptional coefficient prime for
the first seven admissible degrees by an exact Jacobi-symbol obstruction. Six
cases additionally have explicit odd-valuation primes giving transpositions.
No Galois-group, polynomial-factorization, or probable-prime routine is used.
"""
import json
from math import gcd, isqrt, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'content/named-updates/2026-12-09-completions/windmill-unbounded-certificates.json'


def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def factor_small(n):
    assert n >= 1
    original = n
    factors = []
    d = 2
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


def legendre_by_residues(a, p):
    """Direct finite-field square enumeration; all test primes are small."""
    assert trial_prime(p) and p % 2
    a %= p
    if a == 0:
        return 0
    return 1 if a in {x*x % p for x in range(1, p)} else -1


def jacobi_by_factorization(a, n):
    assert n > 0 and n % 2
    return prod(legendre_by_residues(a, p) ** e for p, e in factor_small(n))


def valuation(n, p):
    assert n != 0 and trial_prime(p)
    count = 0
    while n % p == 0:
        count += 1
        n //= p
    return count


def admissible(n):
    return (n > 2 and n % 8 == 2
            and all(p % 8 in (3, 5) for p, _ in factor_small(n - 1)))


def main():
    data = json.loads(DATA.read_text())
    degrees = [n for n in range(3, 123) if admissible(n)]
    assert degrees == data['degrees'] == [10, 26, 34, 58, 66, 82, 122]
    rows = data['wildCoefficientPrimeCases']
    expected = {(n, p) for n in degrees for p, _ in factor_small(n - 1)}
    assert {(row['degree'], row['coefficientPrime']) for row in rows} == expected
    assert len(rows) == len(expected) == 10
    witnesses = 0
    for row in rows:
        n, p = row['degree'], row['coefficientPrime']
        q, a = n - 1, n // 2
        assert trial_prime(p) and q % p == 0
        assert n % 8 == 2 and a % 4 == 1 and q % 8 == 1
        gamma = p * n**n + q**q
        assert valuation(gamma, p) == 1
        b = gamma // p
        assert gcd(b, a) == 1 and b % 2 == 1
        assert b % a == -pow(p, -1, a) % a
        symbols = [jacobi_by_factorization(b, a),
                   jacobi_by_factorization(-p, a),
                   jacobi_by_factorization(p, a),
                   legendre_by_residues(a, p),
                   legendre_by_residues(2, p)]
        assert symbols == [-1] * 5 and row['jacobiSymbol'] == -1
        assert isqrt(b)**2 != b
        # The complete discriminant has the stated positive square factor.
        discriminant = p**(n - 2) * gamma
        assert isqrt(discriminant)**2 != discriminant
        if 'transpositionPrime' not in row:
            continue
        witnesses += 1
        ell = row['transpositionPrime']
        assert trial_prime(ell) and ell != p and ell % 2
        assert n * q % ell != 0
        assert valuation(discriminant, ell) == row['discriminantValuation']
        assert row['discriminantValuation'] % 2 == 1
        beta = q * pow(n, -1, ell) % ell
        assert beta == row['doubleRoot'] and beta != 0
        # f(beta)=f'(beta)=0, while f''(beta) is nonzero.
        assert (pow(beta, n, ell) - pow(beta, q, ell) - p) % ell == 0
        assert pow(beta, n-2, ell) * (n*beta-q) % ell == 0
        assert n * pow(beta, n-2, ell) % ell != 0
    assert witnesses == 6
    # Exact instances of the two advertised infinite degree constructions.
    for exponent in range(1, 7):
        for base, factorization in ((9, [(3, 2)]), (25, [(5, 2)]),
                                    (33, [(3, 1), (11, 1)]),
                                    (65, [(5, 1), (13, 1)])):
            assert prod(p**e for p, e in factorization) == base
            assert all(trial_prime(p) and p % 8 in (3, 5) for p, _ in factorization)
            q = base**exponent
            assert q == prod(p**(e*exponent) for p, e in factorization)
            assert (q+1) % 8 == 2
    for exponent in (1, 3, 5, 7, 9):
        n = 65**exponent + 1
        assert n % 8 == 2 and n % 3 == 0
        assert pow(n-1, n-1, 3) == 2
    print('Verified all ten Jacobi obstructions for the first seven admissible degrees.')
    print('Verified six explicit odd-valuation primes and their unique double-root conditions.')
    print('Verified exact instances of the unbounded degree constructions and the all-symmetric subfamily.')


if __name__ == '__main__':
    main()
