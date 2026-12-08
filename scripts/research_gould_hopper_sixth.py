#!/usr/bin/env python3
"""Exact certificates for every Gould--Hopper band 9 <= floor(n/d) <= 64.

The unbounded part uses Dusart, Proposition 5.4, together with the elementary
interval argument in the proof note. This program verifies its finite prime
bridge and ALL remaining parameter pairs, not a sample of them.

Stored finite-field factors are independently certified by Rabin's criterion;
this verifier does not call a polynomial factorization or Galois-group routine.
All polynomial operations are exact. Dependency: python-flint==0.9.0.
"""
from argparse import ArgumentParser
from bisect import bisect_right
from functools import reduce
from hashlib import sha256
from math import factorial, gcd, isqrt
from pathlib import Path
import json

from flint import fmpz_poly, nmod_poly


def sieve(bound):
    flags = bytearray(b"\1") * (bound + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p*p:bound+1:p] = b"\0" * ((bound-p*p)//p + 1)
    return [p for p in range(2, bound+1) if flags[p]]


PRIMES = sieve(90_000)
PRIME_SET = set(PRIMES)


def next_prime(x):
    return PRIMES[bisect_right(PRIMES, x)]


def valuation(a, p):
    assert a != 0
    a = abs(a)
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def factorial_valuation(a, p):
    v = 0
    while a:
        a //= p
        v += a
    return v


def coefficients(n, d):
    m = n // d
    numerator = factorial(n)
    return [numerator // (factorial(j) * factorial(n-d*j))
            for j in range(m, -1, -1)]


def prime_divisors(n):
    result = []
    for p in PRIMES:
        if p*p > n:
            break
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        result.append(n)
    return result


def rabin_irreducible(f, p):
    """Rabin: X^(p^degree)=X and the necessary proper-divisor gcds."""
    degree = f.degree()
    assert degree >= 1 and int(f[degree]) == 1
    x = nmod_poly([0, 1], p)
    if degree == 1:
        return
    checks = {degree // ell for ell in prime_divisors(degree)}
    frobenius = x
    for j in range(1, degree + 1):
        frobenius = pow(frobenius, p, f)
        if j in checks:
            assert (frobenius-x).gcd(f).degree() == 0
    assert frobenius == x


def factor_certificate(aa, certificate):
    p = certificate["p"]
    assert p in PRIME_SET
    f = nmod_poly([a % p for a in aa], p)
    factors = []
    product = nmod_poly([1], p)
    for coefficients_mod_p in certificate["factors"]:
        assert len(coefficients_mod_p) >= 2
        assert coefficients_mod_p[-1] == 1
        assert all(isinstance(a, int) and 0 <= a < p
                   for a in coefficients_mod_p)
        factor = nmod_poly(coefficients_mod_p, p)
        rabin_irreducible(factor, p)
        factors.append(factor)
        product *= factor
    assert product == f
    assert f.gcd(f.derivative()).degree() == 0
    return [factor.degree() for factor in factors]


def three_prime_witness(n, d, jordan_primes):
    m, r = divmod(n, d)
    p, q = next_prime(n-2*d), next_prime(n-d)
    if p > n-d or q > n:
        return False
    for h in jordan_primes[m]:
        # For integral primes, p > n/2 is equivalent to p > floor(n/2).
        s = next_prime(max(n//2, (h-1)*d+r))
        if s <= h*d+r:
            return True
    return False


def check_prime_bridge():
    # Dusart covers x >= 89693. Here e < 3 implies e^4 < 81 < 89693,
    # hence log(89693)^3 > 64 without relying on floating-point logs.
    assert 3**4 < 89_693
    assert 1_361 in PRIME_SET and 64*1_361 <= 65*1_341
    count = 0
    for a, b in zip(PRIMES, PRIMES[1:]):
        if 1_361 <= a <= 89_693:
            assert 64*b <= 65*a, (a, b)
            count += 1
    assert next_prime(89_693) < 90_000
    print(f"PASS: {count} successive prime intervals, yielding a prime "
          "in (x,65x/64] for every real x >= 1341", flush=True)


def check_exceptions(ledger):
    jordan_primes = {
        m: [h for h in PRIMES if m < 2*h and h <= m-3]
        for m in range(9, 65)
    }
    assert all(jordan_primes.values())
    expected = {(case["n"], case["d"]) for case in ledger}
    assert len(expected) == len(ledger) == 1_328
    actual = set()
    pairs = 0
    for m in range(9, 65):
        for d in range(2, 298):
            for r in range(d):
                n = m*d+r
                if not three_prime_witness(n, d, jordan_primes):
                    actual.add((n, d))
                pairs += 1
    assert pairs == 2_478_112
    assert actual == expected, (actual-expected, expected-actual)
    print(f"PASS: all {pairs:,} pairs with 9 <= floor(n/d) <= 64 and "
          f"2 <= d <= 297; exactly {len(actual):,} need separate certificates",
          flush=True)


def check_ledger(ledger):
    number_factors = number_factorizations = 0
    gcd_one = 0
    for index, case in enumerate(ledger, 1):
        n, d = case["n"], case["d"]
        m, r = divmod(n, d)
        assert 9 <= m <= 64 and 2 <= d <= 297
        aa = coefficients(n, d)
        assert aa[-1] == 1 and aa[0] != 0
        irred = jordan = odd_cyclotomic_split = False
        q = case.get("eisenstein")
        if q is not None:
            assert q in PRIME_SET and n-d < q <= n
            assert [valuation(a, q) for a in aa] == [1]*m+[0]
            irred = True
        clusters = list(case["clusters"])
        jordan_cluster = case.get("jordan_cluster")
        if jordan_cluster is not None and jordan_cluster not in clusters:
            clusters.append(jordan_cluster)
        assert clusters
        widths = []
        for p, k in clusters:
            assert p in PRIME_SET and 2*p > n and p > max(m, d)
            assert p <= n and 1 <= k < m
            assert [valuation(a, p) for a in aa] == [1]*k+[0]*(m+1-k)
            complement = nmod_poly([a % p for a in aa[k:]], p)
            assert int(complement[0]) != 0
            assert complement.gcd(complement.derivative()).degree() == 0
            widths.append(k)
            if k in PRIME_SET and m < 2*k and k <= m-3:
                jordan = True
        for certificate in case["modular"]:
            p = certificate["p"]
            assert p > n
            degrees = factor_certificate(aa, certificate)
            assert sum(degrees) == m
            irred |= len(degrees) == 1
            jordan |= any(h in PRIME_SET and m < 2*h and h <= m-3
                          for h in degrees)
            odd_cyclotomic_split |= (
                (m-len(degrees)) % 2 == 1 and p % d == 1 % d)
            number_factorizations += 1
            number_factors += len(degrees)
        assert irred and jordan and odd_cyclotomic_split, (n, d)
        common = reduce(gcd, [m, d, *widths])
        if common == 1:
            gcd_one += 1
        else:
            assert (n, d, common) == (40, 4, 2)
            f = fmpz_poly(aa)
            # Disc(f)=(-1)^(m(m-1)/2) Res(f,f') for a monic f.
            discriminant = (-1)**(m*(m-1)//2) * int(f.resultant(f.derivative()))
            assert valuation(aa[0], 5) == 7
            assert valuation(discriminant, 5) == 66
        if index % 250 == 0:
            print(f"Verified {index}/{len(ledger)} exceptional pairs", flush=True)
    assert gcd_one == 1_327
    print(f"PASS: {number_factorizations:,} factorizations; "
          f"{number_factors:,} factors independently certified by Rabin", flush=True)
    print("PASS: symmetric folded groups and cyclotomic disjointness in all "
          "1,328 cases; full radical independence in 1,327 by cluster gcds "
          "and in (n,d)=(40,4) by the exact 5-adic squareclass check", flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--certificates", type=Path,
                        default=Path(__file__).resolve().parents[1] / "content/named-updates/2026-12-08-sixth/gould-hopper-certificates.json")
    args = parser.parse_args()
    raw = args.certificates.read_bytes()
    ledger = json.loads(raw)
    check_prime_bridge()
    check_exceptions(ledger)
    check_ledger(ledger)
    print("Certificate SHA-256:", sha256(raw).hexdigest())


if __name__ == "__main__":
    main()
