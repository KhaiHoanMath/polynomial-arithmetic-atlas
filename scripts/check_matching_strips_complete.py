#!/usr/bin/env python3
"""Exact finite certificates for the nine complete matching-polynomial strips.

Only the Python standard library is used.  The unbounded assertions are proved
in matching-strips-complete.html; this checks their entire finite bridge and
the exceptional polynomial identities, not a sample of numerical Galois groups.
"""
from itertools import combinations, permutations
from math import comb, factorial, isqrt, prod
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "content/named-updates/2026-12-10-continuation/matching-strips-certificates.json"


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def coefficients(n, r):
    return [(-1) ** (n + j) * comb(n, j) * factorial(n + r) // factorial(j + r)
            for j in range(n + 1)]


def evaluate(f, a, p=None):
    result = 0
    for c in reversed(f):
        result = result * a + c
        if p is not None:
            result %= p
    return result


def derivative(f):
    return [j * f[j] for j in range(1, len(f))]


def multiply(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i + j] += a * b
    return h


def determinant(a):
    a = [row[:] for row in a]
    n, sign, previous = len(a), 1, 1
    for k in range(n - 1):
        if not a[k][k]:
            j = next((j for j in range(k + 1, n) if a[j][k]), None)
            if j is None:
                return 0
            a[k], a[j] = a[j], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def discriminant(f):
    n = len(f) - 1
    g = derivative(f)
    rows = []
    for i in range(n - 1):
        rows.append([0] * i + list(reversed(f)) + [0] * (n - 2 - i))
    for i in range(n):
        rows.append([0] * i + list(reversed(g)) + [0] * (n - 1 - i))
    resultant = determinant(rows)
    assert resultant % f[-1] == 0
    return (-1) ** (n * (n - 1) // 2) * resultant // f[-1]


def norm(n, r):
    return factorial(n + r) // factorial(r)


def disc_product(n, r):
    return prod(j ** j * (j + r) ** (j - 1) for j in range(1, n + 1))


def simple_root_witness(f, N):
    for p in range(3, 100):
        if not prime(p) or N % p == 0:
            continue
        for a in range(1, p):
            if (evaluate(f, a, p) == 0 and evaluate(derivative(f), a, p)
                    and pow(a * pow(N, -1, p) % p, (p - 1) // 2, p) == p - 1):
                return {"kind": "simple_root", "prime": p, "root": a}
    raise AssertionError("No small witness")


def generate():
    rows = []
    for r in range(2, 11):
        for n in range(3, 50, 2):
            if (n, r) == (3, 2):
                continue
            p = next((p for p in range(2, n) if prime(p) and 2 * p > n + r), None)
            witness = ({"kind": "prime_interval", "prime": p} if p else
                       simple_root_witness(coefficients(n, r), norm(n, r)))
            rows.append({"n": n, "r": r, **witness})
    return {
        "description": "All odd degrees 3 through 49, parameters 2 through 10, except the proved (3,2) exception.",
        "infinite_cutoff": 50,
        "root_field_nonsquare_witnesses": rows,
        "exceptional_cubic": {"coefficients": [-504, 252, -30, 1], "norm": 504,
                              **simple_root_witness([-504, 252, -30, 1], 504)},
    }


def verify_simple(row, f, N):
    p, a = row["prime"], row["root"]
    assert prime(p) and p > 2 and 0 < a < p and N % p
    assert evaluate(f, a, p) == 0
    assert evaluate(derivative(f), a, p) != 0
    assert pow(a * pow(N, -1, p) % p, (p - 1) // 2, p) == p - 1


def permutation_group(generators, d):
    identity = tuple(range(d))
    seen, frontier = {identity}, [identity]
    while frontier:
        a = frontier.pop()
        for b in generators:
            c = tuple(a[b[i]] for i in range(d))
            if c not in seen:
                seen.add(c)
                frontier.append(c)
    return seen


def binary_rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            i = v.bit_length() - 1
            if i in basis:
                v ^= basis[i]
            else:
                basis[i] = v
                break
    return len(basis)


def verify(data):
    expected = {(n, r) for n in range(3, 50, 2) for r in range(2, 11)} - {(3, 2)}
    rows = data["root_field_nonsquare_witnesses"]
    assert len(rows) == len(expected) and {(a["n"], a["r"]) for a in rows} == expected
    counts = {"prime_interval": 0, "simple_root": 0}
    for row in rows:
        n, r, p = row["n"], row["r"], row["prime"]
        f, N = coefficients(n, r), norm(n, r)
        assert not square(N)
        if row["kind"] == "prime_interval":
            assert prime(p) and n + r < 2 * p and p < n
            j = n - p
            assert 1 <= j and j + r < p and N % p == 0 and N % (p * p)
            target = [0] * p + coefficients(j, r)
            assert len(target) == len(f) and all((a - b) % p == 0 for a, b in zip(f, target))
            assert norm(j, r) % p and disc_product(j, r) % p
        else:
            assert row["kind"] == "simple_root"
            verify_simple(row, f, N)
        counts[row["kind"]] += 1
    assert data["infinite_cutoff"] == 50
    # At n>=50 and 2<=r<=10, Nagura at x=(n+r)/2 applies and 6x/5<n.
    assert min((50 + r) for r in range(2, 11)) >= 50
    assert all(3 * (50 + r) < 5 * 50 for r in range(2, 11))

    for r in range(2, 11):
        for n in range(2, 9):
            assert discriminant(coefficients(n, r)) == disc_product(n, r)
        if r != 5:
            assert not square(norm(4, r) * disc_product(4, r))
        for n in range(2, 50):
            odd_product = prod(j * (j + r) for j in range(1, n + 1, 2))
            assert square(norm(n, r) * disc_product(n, r) * odd_product)
            if r % 2:
                assert square(odd_product) == (n in (r - 2, r - 1))
            else:
                k, s = r // 2, n if n % 2 else n - 1
                short = prod(range(1, 2 * k, 2)) * prod(s + 2 * j for j in range(1, k + 1))
                assert square(short * odd_product)

    # Exact exceptional cubic identities and squareclasses.
    f32 = coefficients(3, 2)
    assert f32 == [-60, 60, -15, 1]
    g = [2, 0, -15, 15]
    left = [0] * 7
    for j, a in enumerate(f32):
        left[2 * j] = a * 15 ** j
    assert left == [-15 * a for a in multiply(g, [a * (-1) ** j for j, a in enumerate(g)])]
    assert discriminant(g) == 2700 and discriminant(f32) == 10800
    assert square(discriminant(g) // 3) and square(discriminant(f32) // 3)
    assert not square(15) and not square(15 * 3)

    g45 = [-504, 252, -30, 1]
    assert multiply([-6, 1], g45) == coefficients(4, 5)
    assert all(evaluate(g45, a, 5) for a in range(5))
    assert discriminant(g45) == 435456 == 144 ** 2 * 21
    assert 504 == 6 ** 2 * 14 and not square(14 * 21)
    assert data["exceptional_cubic"]["coefficients"] == g45
    assert data["exceptional_cubic"]["norm"] == 504
    verify_simple(data["exceptional_cubic"], g45, 504)
    assert multiply([1, 6], [1, 30, 252, 504]) == [factorial(j) * comb(4, j) * comb(9, j) for j in range(5)]

    assert coefficients(6, 3) == [60480, -90720, 45360, -10080, 1080, -54, 1]
    assert norm(6, 3) == 24 ** 2 * 105
    D = disc_product(6, 3)
    assert D % 21 == 0 and square(D // 21) and not square(105 * 21)
    # The generators in BFFL Theorem 2.4 give the sharply 3-transitive degree-six group.
    P = permutation_group([(1, 0, 3, 2, 5, 4), (1, 2, 3, 5, 4, 0)], 6)
    assert len(P) == 120
    assert len({tuple(s[i] for i in (0, 1, 2)) for s in P}) == 120
    for weight in (1, 3, 5):
        v = (1 << weight) - 1
        orbit = [sum(((v >> i) & 1) << s[i] for i in range(6)) for s in P]
        assert binary_rank(orbit) == 6

    rank_two = {}
    for r in range(2, 11):
        a = r + 2
        f = coefficients(2, r)
        assert f == [a * (a - 1), -2 * a, 1]
        if square(a):
            u = isqrt(a)
            b, c = u * (u - 1), u * (u + 1)
            assert multiply([-b, 1], [-c, 1]) == f
            assert not square(b) and not square(c) and not square(b * c)
            rank_two[r] = "C2 x C2; two irreducible quadratics"
        elif square(a - 1):
            rank_two[r] = "C4; irreducible quartic"
        else:
            rank_two[r] = "D8; irreducible quartic"
    assert [r for r, g in rank_two.items() if g.startswith("C4;")] == [3, 8]
    assert [r for r, g in rank_two.items() if g.startswith("C2 x")] == [2, 7]
    print(json.dumps({"verified": True, "odd_degree_witnesses": len(rows), "witness_types": counts,
                      "exceptional_cubic_witness": {k: data["exceptional_cubic"][k] for k in ("prime", "root")},
                      "discriminants_checked_by_exact_resultants": 63,
                      "exceptional_projective_group_order": len(P), "rank_two": rank_two}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Recreate the finite witness file before checking it")
    args = parser.parse_args()
    if args.write:
        CERT.write_text(json.dumps(generate(), indent=2) + "\n")
    verify(json.loads(CERT.read_text()))
