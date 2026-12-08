#!/usr/bin/env python3
"""Exact finite bridges for Borisov's powerful offsets.

The proof in borisov-powerful-offsets.html supplies the infinite tails.
This script certifies only the explicitly finite cases left by that proof.
Every modular certificate uses exact Frobenius gcds, not a factorization
heuristic or a numerical Galois-group computation.
"""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from math import comb, gcd

import research_borisov_offsets_sixth as old


OFFSETS = (8, 9, 16, 25, 27, 36, 72, 100)
LOCAL_PRIME = {8: 2, 9: 3, 16: 2, 18: 3, 24: 3, 25: 5, 27: 3, 30: 5, 36: 2, 72: 3, 100: 2}
GROUP_OFFSETS = (8, 9, 12, 16, 18, 20, 24, 25, 27, 28, 30, 36, 72, 100)
GROUP_MODULUS = {8: 6, 9: 42, 12: 6, 16: 2, 18: 6, 20: 10, 24: 6,
                 25: 690, 27: 30, 28: 14, 30: 30, 36: 6, 72: 6, 100: 10}


def allowed(b, c):
    if gcd(b, c) != 1:
        return False
    if c == 8:
        return b % 3 != 0
    if c == 9:
        return b % 2 == 1 or b % 3 == 2
    if c == 25:
        return b % 2 == 1 or b % 5 in (2, 3)
    return True


def valuation(n, p):
    if n == 0:
        return 10**9
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def lower_polygon(coefficients, p):
    vertices = []
    for i, a in enumerate(coefficients):
        if not a:
            continue
        point = (i, valuation(a, p))
        while len(vertices) >= 2:
            u, v = vertices[-2:]
            if (v[0] - u[0]) * (point[1] - v[1]) > (v[1] - u[1]) * (point[0] - v[0]):
                break
            vertices.pop()
        vertices.append(point)
    return vertices


def hull_points(points):
    vertices = []
    for point in points:
        while len(vertices) >= 2:
            u, v = vertices[-2:]
            if (v[0] - u[0]) * (point[1] - v[1]) > (v[1] - u[1]) * (point[0] - v[0]):
                break
            vertices.pop()
        vertices.append(point)
    return vertices


def check_dyadic_unit_clusters():
    count = 0
    for c in (4, 8, 12, 16, 20, 24, 28, 36, 72, 100):
        e = valuation(c, 2)
        q = 2**e
        for b in range(1, 80, 2):
            if gcd(b, c) != 1:
                continue
            a = b + c
            at_one = [b * comb(a, j) - a * (comb(b, j) if j <= b else 0)
                      for j in range(q + 1)]
            assert at_one[0] == -c and at_one[1] == 0
            # M(1) adds the numerator's constant c. For j>=2 these
            # are its exact coefficients. The root identity (B7.4)
            # changes them only at valuation >=e, above every vertex.
            for t in [Fraction(0)] + [Fraction(1, 2**r) for r in range(1, e)]:
                points = [(0, e + t)]
                points += [(j - 1, min(valuation(at_one[j], 2), e)) for j in range(2, q + 1)]
                expected = [(0, e + t)] + [(2**j - 1, e - j) for j in range(1, e + 1)]
                assert hull_points(points) == expected, (b, c, t)
                count += 1
    assert 2 * Fraction(3, 2) == 3
    assert 4 * (Fraction(5, 4) + 2 * Fraction(1, 2)) == 9
    assert (9 - 5) // 2 == 2
    assert 4 * (Fraction(3, 4) + Fraction(3, 4) + Fraction(1, 2)) == 8
    print("Dyadic unit root-difference polygons:", count, flush=True)


def check_fixed_root_blocks():
    def odd_blocks(c):
        return [d for d in range(3, c, 2) if (c-2) % d == 0]
    assert odd_blocks(18) == []
    assert odd_blocks(24) == [11]
    assert 11 % 3 != 1
    assert odd_blocks(30) == [7]
    assert 28 // 7 < 5 and (28 // 7) * (7 % 5) > 3
    assert odd_blocks(72) == [5, 7, 35]
    assert [d for d in odd_blocks(72) if d % 3 == 1] == [7]
    remaining = set(range(1, 9))
    lengths = []
    while remaining:
        x = min(remaining)
        orbit = []
        while x not in orbit:
            orbit.append(x)
            x = 2*x % 9
        remaining.difference_update(orbit)
        lengths.append(len(orbit))
    assert sorted(lengths) == [2, 6]
    assert (2*7-2)//4 == 3 and 3 not in {0,2,6,8}
    print("Fixed-root block exclusions and dyadic Frobenius orbits passed.", flush=True)


def check_local_inputs():
    old.check_tail_constant()
    assert max(OFFSETS) < 2**7 < 2**12
    # Every stated condition makes the residual binomial irreducible.
    # Here its degree is either one or two, so direct evaluation suffices.
    for c in OFFSETS:
        p = LOCAL_PRIME[c]
        e = valuation(c, p)
        for b in range(1, 12 * c):
            if not allowed(b, c):
                continue
            g = gcd(b, e)
            u = (c // p**e) * pow(b, -1, p) % p
            assert g == 1 or (g == 2 and all((z*z - u) % p for z in range(p)))
    # Check the displayed translated polygons, including low b. These
    # checks validate the identities used in the written uniform proof.
    for c in (8, 9, 16, 18, 24, 25, 27, 30):
        p = LOCAL_PRIME[c]
        e = valuation(c, p)
        for b in range(1, 80):
            if gcd(b, p) != 1:
                continue
            a = b + c
            coeff = [b * comb(a, j + 2) - a * (comb(b, j + 2) if j + 2 <= b else 0)
                     for j in range(a - 1)]
            expected = [(0, e - (p == 2))]
            expected += [(p**j - 2, e - j) for j in range(1 + (p == 2), e + 1)]
            expected += [(a - 2, 0)]
            assert lower_polygon(coeff, p) == expected, (b, c)


def finite_irreducibility(details=False, subset=None):
    records = []
    table = []
    categories = Counter()
    for c in OFFSETS:
        if subset and c not in subset:
            continue
        count = modular = local = 0
        largest_prime = 0
        for b in range(1, 12 * c):
            if not allowed(b, c):
                continue
            count += 1
            theorem = old.existing_theorem(b, c)
            if theorem:
                categories[theorem] += 1
                continue
            # The local degree-b factor is supplied by the new residual
            # binomial criterion, including its quadratic residue cases.
            choices = old.possible_degrees(b, c)
            if not choices:
                assert old.prime(b) and b > c
                local += 1
                categories["two_local_polygons"] += 1
                continue
            certificate = old.certify(b, c)
            records.append(certificate)
            modular += 1
            largest_prime = max(largest_prime, *(q for q, _ in certificate[3]))
            if details:
                print(json.dumps(certificate, separators=(",", ":")), flush=True)
        table.append((c, count, modular, largest_prime))
        print(f"c={c}: {count} finite indices; {modular} modular certificates; primes <= {largest_prime}", flush=True)
    digest = sha256(json.dumps(records, separators=(",", ":")).encode()).hexdigest()
    if subset is None:
        assert sum(row[1] for row in table) == 1490
        assert len(records) == 460
        assert digest == "9e28649683f3497eb3c2f37ebd1c3a74f75d93a53731544d84561ca8c2699aa5"
    elif tuple(subset) == (16, 27):
        assert len(records) == 106
        assert digest == "ff284368c2d033d64783d3cef0a6b339635572d9fcfdc633c0cc58fecd0db10b"
    print("Other finite cases:", dict(sorted(categories.items())), flush=True)
    print("Irreducibility certificates:", len(records), digest, flush=True)
    return table, records, digest


def degree_counts(coefficients, ell, bound):
    """Exact factor-degree multiplicities through bound at a good prime."""
    if old.USE_FLINT:
        f = old.nmod_poly([int(a % ell) for a in coefficients], ell)
        f *= pow(int(coefficients[-1] % ell), -1, ell)
        assert f.gcd(f.derivative()).degree() == 0
        x = old.nmod_poly([0, 1], ell)
        h = x
    else:
        _, f = old.gf_monic([a % ell for a in coefficients[::-1]], ell, old.ZZ)
        assert len(old.gf_gcd(f, old.gf_diff(f, ell, old.ZZ), ell, old.ZZ)) == 1
        h = [1, 0]
    counts = [0] * (bound + 1)
    for j in range(1, bound + 1):
        if old.USE_FLINT:
            h = h.pow_mod(ell, f)
            total = f.gcd(h - x).degree()
        else:
            h = old.gf_pow_mod(h, ell, f, ell, old.ZZ)
            total = len(old.gf_gcd(f, old.gf_sub(h, [1, 0], ell, old.ZZ), ell, old.ZZ)) - 1
        residual = total - sum(d * counts[d] for d in range(1, j) if j % d == 0)
        assert residual >= 0 and residual % j == 0
        counts[j] = residual // j
    return counts


def finite_groups(details=False):
    records = []
    for c in GROUP_OFFSETS:
        for b in range(1, c - 1):
            if gcd(b, GROUP_MODULUS[c]) != 1:
                continue
            assert allowed(b, c)
            n = b + c - 2
            candidates = [q for q in range(n // 2 + 1, n - 2) if old.prime(q)]
            if n == 7:
                candidates = [3]  # prime degree gives primitivity directly
            assert candidates
            coefficients = old.coefficient_list(b, c)
            for ell in old.PRIMES:
                if 2 * b * c * (b + c) % ell == 0:
                    continue
                counts = degree_counts(coefficients, ell, max(candidates))
                q = next((q for q in candidates if counts[q] == 1), None)
                if q is None:
                    continue
                # All remaining degrees total n-q < q, except n=7,q=3;
                # there the remaining total is four, with no second cubic.
                assert q > n // 2 or (n == 7 and q == 3)
                certificate = (b, c, ell, q, tuple(counts[1:]))
                records.append(certificate)
                if details:
                    print("GROUP", json.dumps(certificate, separators=(",", ":")), flush=True)
                break
            else:
                raise AssertionError(("No prime-cycle certificate", b, c))
    digest = sha256(json.dumps(records, separators=(",", ":")).encode()).hexdigest()
    assert len(records) == 137
    assert digest == "59cb0295ad610ebd70096430471153f84f0389e65181764da71aba34abe64b2f"
    print("Finite group certificates:", len(records), "largest prime", max(r[2] for r in records), digest, flush=True)
    return records, digest


def check_discriminants():
    # Exact squareclass reduction, independently checked against the full
    # integer discriminant formula over a broad representative range.
    from math import isqrt
    for c in GROUP_OFFSETS:
        for b in range(1, 400):
            if gcd(b, GROUP_MODULUS[c]) != 1:
                continue
            n = b + c - 2
            sign = (-1) ** (n // 2)
            factors = old.factorization(2)
            for value, exponent in ((b + c, b + c - 3), (b, b + c - 4), (c, b + c - 4)):
                for p, e in old.factorization(value).items():
                    factors[p] = factors.get(p, 0) + e * exponent
            square = sign == 1 and all(e % 2 == 0 for e in factors.values())
            a = b + c
            t = isqrt(a // 2)
            expected = (isqrt(b)**2 == b) if c == 18 else (c % 2 == 1 and a == 2*t*t and t % 2 == 1)
            assert square == expected, (b, c)


def run(details=False, subset=None):
    check_local_inputs()
    check_dyadic_unit_clusters()
    check_discriminants()
    check_fixed_root_blocks()
    table, records, digest = finite_irreducibility(details, subset)
    groups, group_digest = finite_groups(details)
    print("Borisov powerful-offset certificates passed.", flush=True)
    return table, records, digest, groups, group_digest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--pure-python", action="store_true")
    parser.add_argument("--core", action="store_true", help="independent shorter reproduction for the new complete offsets 16 and 27")
    args = parser.parse_args()
    if args.pure_python:
        old.USE_FLINT = False
    run(args.details, (16, 27) if args.core else None)
