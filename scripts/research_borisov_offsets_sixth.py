#!/usr/bin/env python3
"""Finite bridges for complete Borisov irreducibility at small fixed offsets.

Borisov's published Theorem 3.11 supplies the infinite tails.  This verifier
uses exact, deterministic finite-field gcds to exclude every possible degree
of a rational factor in the remaining cases.  It does not infer irreducibility
from floating-point roots, probabilistic primality, or a bounded pattern.
"""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, isqrt

from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_diff, gf_gcd, gf_monic, gf_pow_mod, gf_sub

try:
    from flint import nmod_poly
except ImportError:
    nmod_poly = None

USE_FLINT = nmod_poly is not None


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def factorization(n):
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        factors[n] = 1
    return factors


def squarefree(n):
    return all(e == 1 for e in factorization(n).values())


OFFSETS = tuple(c for c in range(2, 32)
                if c == 4 or 1 in factorization(c).values())
PRIMES = tuple(q for q in range(3, 1000, 2) if prime(q))


def coefficient_list(b, c):
    """Ascending coefficients of (b X^(b+c) - (b+c) X^b + c)/(X-1)^2."""
    return [c * (j + 1) if j < b else b * (b + c - 1 - j)
            for j in range(b + c - 1)]


def existing_theorem(b, c):
    a = b + c
    if min(b, c) in (2, 3, 4):
        return "complete_offsets_2_3_4"
    if prime(a) or (a % 2 == 0 and prime(a // 2)):
        return "Borisov_3_2"
    if a % 2 == 0 and (prime(b) or prime(c)):
        return "Borisov_3_5"
    if min(b, c) > 1 and squarefree(b) and squarefree(c):
        return "Borisov_3_6"
    if min(b, c) == 1 and squarefree(a):
        return "Borisov_3_7"
    if ((prime(b) and b > c and 1 in factorization(c).values())
            or (prime(c) and c > b and 1 in factorization(b).values())):
        return "two_local_polygons"
    return None


def possible_degrees(b, c):
    n = b + c - 2
    # A prime dividing c exactly once forces a local factor of degree b.
    # A proper rational complement has degree <= c-2; if b <= c-2,
    # the smaller of two rational factors has that degree bound anyway.
    choices = set(range(1, min(c - 2, n // 2) + 1))
    if prime(c):
        choices &= {min(b, c - 2)}
    if prime(b):
        choices &= {min(c, b - 2)}
    return choices


def small_factor_degrees(coefficients, q, bound, choices):
    """Count all irreducible factors of degrees <= bound by Frobenius gcds.

    For squarefree f, deg gcd(f, X^(q^d)-X) = sum_(j|d) j*N_j.
    The returned bitset records degrees of products of the small factors.
    An early return is valid when this prime already permits every choice.
    """
    if USE_FLINT:
        assert coefficients[-1] % q
        f = nmod_poly([int(a % q) for a in coefficients], q)
        f *= pow(int(coefficients[-1] % q), -1, q)
        assert f.gcd(f.derivative()).degree() == 0
        x = nmod_poly([0, 1], q)
        h = x
    else:
        descending = [int(a % q) for a in coefficients[::-1]]
        assert descending[0]
        _, f = gf_monic(descending, q, ZZ)
        assert len(gf_gcd(f, gf_diff(f, q, ZZ), q, ZZ)) == 1
        h = [1, 0]
    counts = [0] * (bound + 1)
    mask = (1 << (bound + 1)) - 1
    bits = 1
    wanted = sum(1 << d for d in choices)
    for d in range(1, bound + 1):
        if USE_FLINT:
            h = h.pow_mod(q, f)
            fixed_degree = f.gcd(h - x).degree()
        else:
            h = gf_pow_mod(h, q, f, q, ZZ)
            fixed_degree = len(gf_gcd(f, gf_sub(h, [1, 0], q, ZZ), q, ZZ)) - 1
        residual = fixed_degree - sum(j * counts[j] for j in range(1, d) if d % j == 0)
        assert residual >= 0 and residual % d == 0
        counts[d] = residual // d
        for _ in range(min(counts[d], bound // d)):
            bits = (bits | (bits << d)) & mask
        if bits & wanted == wanted:
            return bits, tuple(counts[1:d + 1]), False
    return bits, tuple(counts[1:]), True


def certify(b, c):
    choices = possible_degrees(b, c)
    assert choices
    initial = tuple(sorted(choices))
    coefficients = coefficient_list(b, c)
    witnesses = []
    for q in PRIMES:
        # The signed discriminant formula makes these reductions squarefree;
        # the gcd above checks this independently.
        if 2 * b * c * (b + c) % q == 0:
            continue
        bits, counts, complete = small_factor_degrees(coefficients, q, max(choices), choices)
        remaining = {d for d in choices if bits & (1 << d)}
        if remaining != choices:
            assert complete
            witnesses.append((q, counts))
            choices = remaining
        if not choices:
            return (b, c, initial, tuple(witnesses))
    raise AssertionError(("No complete degree exclusion", b, c, sorted(choices)))


def check_tail_constant():
    # The plastic constant beta is greater than 33/25, and beta^12 > 25.
    # Convexity of beta^t-1-2t therefore gives Borisov's positive kappa < 12.
    assert Fraction(33, 25) ** 3 - Fraction(33, 25) - 1 < 0
    assert 33 ** 12 > 25 ** 13
    # The paper uses log_2(b), not (log b)^2; log_2(c)<5 for c<=31.
    assert 31 < 2 ** 5 and 5 < 12


def run(details=False):
    check_tail_constant()
    records = []
    categories = Counter()
    table = []
    for c in OFFSETS:
        if c in (2, 3, 4):
            continue
        count = modular = 0
        largest_prime = 0
        for b in range(1, 12 * c):
            if gcd(b, c) != 1:
                continue
            count += 1
            theorem = existing_theorem(b, c)
            if theorem:
                categories[theorem] += 1
                continue
            record = certify(b, c)
            records.append(record)
            modular += 1
            largest_prime = max(largest_prime, *(q for q, _ in record[3]))
            if details:
                print(json.dumps(record, separators=(",", ":")), flush=True)
        table.append((c, count, modular, largest_prime))
        print(f"c={c}: {count} finite indices, {modular} modular bridges; witness primes <= {largest_prime}", flush=True)
    encoded = json.dumps(records, separators=(",", ":")).encode()
    print("Published or separately proved finite cases:", dict(sorted(categories.items())))
    print(f"Borisov small-offset certificates passed: {len(records)} modular bridges; offsets {OFFSETS}.")
    digest = sha256(encoded).hexdigest()
    assert len(records) == 415
    assert digest == "2f149c2f0dd5168aeda0052e83ae8c5a7497ccbb59881db186b3ca898c639cde"
    print("Ordered bridge SHA-256:", digest)
    return table, records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true", help="print each exact finite bridge")
    parser.add_argument("--pure-python", action="store_true",
                        help="independently reproduce the same certificate with SymPy finite-field arithmetic")
    args = parser.parse_args()
    if args.pure_python:
        USE_FLINT = False
    run(args.details)
