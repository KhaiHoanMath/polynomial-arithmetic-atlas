"""Verify the finite claims in the special-polynomial supplement. Run 'python verify_special.py --help'."""

import argparse
import csv
import json
from bisect import bisect_right
from functools import lru_cache
from pathlib import Path

import sympy as sp
from flint import fmpz_poly, nmod_poly

import atlas4_fastmod
import atlas4_gegen2
import atlas4_gutcert
import atlas4_meixcert
import atlas4_meixfast
import atlas4_pivcert
import atlas4_yvcert
from atlas4_yv_probe import polys

HERE = Path(__file__).resolve().parent
# The search factorizations can be checked either by degree-by-degree Frobenius gcd
# or, more quickly for the long tables, by irreducibility tests on every factor
# followed by their exact product. Neither accepts a cycle-type label on trust.
atlas4_gutcert.ddf = atlas4_fastmod.exact_degrees
atlas4_meixfast.ddf = atlas4_fastmod.exact_degrees


def check_arithmetic():
    primes = atlas4_meixcert.primes_up_to(220000)
    pools = {
        (q, r): [p for p in primes if p % q == r]
        for q, r in ((4, 1), (4, 3), (3, 1), (3, 2))
    }
    exceptions4, exceptions3 = [], []
    for n in range(3, 106706):
        options = pools[(4, (2 * n - 1) % 4)]
        if options[bisect_right(options, n)] >= 2 * n:
            exceptions4.append(n)
        residue = 2 if (2 * n + 1) % 3 == 1 else 1
        options = pools[(3, residue)]
        p = options[bisect_right(options, n + 2)]
        if p >= 2 * n:
            exceptions3.append(n)
        else:
            assert ((2 * n + 1 - p) // 2) % 3
    assert exceptions4 == [5] and exceptions3 == [3, 5]
    print("Verified both arithmetic-progression sieves through 106705.")

    from fractions import Fraction
    from math import factorial

    missing = []
    for n in range(5, 76, 4):
        if any(
            n < 3 * p and 2 * p <= n and p * p > n and p > 2 for p in primes if p <= n
        ):
            continue
        missing.append(n)
        B = Fraction(factorial(n)) * sum(Fraction(1, j) for j in range(1, n + 1, 2))
        p, e = (3, 7) if n == 21 else (2, 3 if n == 5 else 7)
        assert (
            B.denominator == 1
            and B.numerator % p**e == 0
            and B.numerator % p ** (e + 1)
        )
    assert missing == [5, 9, 21]
    print("Verified the three small Meixner discriminant exceptions.")
    X = sp.symbols("X")
    polys_by_partition = {
        (6, 1, 1, 1): X**3 * (X**2 - 3) * (X**4 - 6 * X**2 - 45),
        (4, 1, 1, 1, 1, 1): X**3 * (X**2 + 3) * (X**4 + 6 * X**2 - 45),
        (5, 1, 1, 1, 1): X * (X**4 - 6 * X**2 - 9) * (X**4 + 6 * X**2 - 9),
        (7, 3, 1): X * (X**2 - 3) * (X**8 - 16 * X**6 + 42 * X**4 - 63),
    }
    for partition, expected in polys_by_partition.items():
        degrees = [v + j for j, v in enumerate(reversed(partition))]
        W = sp.Poly(sp.wronskian([sp.hermite_prob(d, X) for d in degrees], X), X)
        assert W.monic() == sp.Poly(expected, X).monic()
    q = fmpz_poly([-63, 0, 42, -16, 1])
    assert [atlas4_meixcert.ddf(q, p) for p in [5, 13, 23]] == [[4], [1, 3], [1, 1, 2]]
    assert q.discriminant() == -(2**14) * (3**5) * (7**2)
    print("Verified four Wronskians and the degree-eight signed group inputs.")


def check_elliptic():
    X = nmod_poly([0, 1], 2)
    T = X**4 + X

    @lru_cache(maxsize=None)
    def psi(m):
        if m == 0:
            return nmod_poly([], 2)
        if m in (1, 2):
            return nmod_poly([1], 2)
        if m == 3:
            return T
        if m % 2 == 0:
            return psi(m // 2) ** 4
        j = m // 2
        return psi(j + 2) * psi(j) ** 3 + psi(j - 1) * psi(j + 1) ** 3

    for n, Q, R in polys(32):
        D = n * (n + 1) // 2
        coeff = []
        for i, c in enumerate(Q):
            if c:
                assert (D - i) % 3 == 0
                div = 4 ** ((D - i) // 3)
                assert c % div == 0
                coeff.append(int(c // div) % 2)
            else:
                coeff.append(0)
        U = nmod_poly(coeff, 2)
        assert U.compose(T) == psi(2 * n + 1)
    print("Checked the division-polynomial identity independently through n=32.")


def check_meixner():
    short = HERE / "atlas4_meix300.csv"
    atlas4_meixcert.verify(short)
    short_rows = list(csv.DictReader(short.open()))
    for beta in (1, 2):
        long = HERE / f"atlas4_meix1000b{beta}.json"
        atlas4_meixfast.verify(long)
        covered = {
            (int(r["n"]), int(r["degree"]))
            for r in short_rows
            if int(r["beta"]) == beta
        }
        covered.update(
            (r["n"], r["d"]) for r in json.loads(long.read_text()) if r["beta"] == beta
        )
        expected = {
            (n, f.degree())
            for n, f in atlas4_meixcert.residuals(beta, 1000)
            if f.degree() >= 2
        }
        assert expected == covered
    print("Verified contiguous Meixner coverage through 1000 for both parameters.")


def check_gutkin():
    path = HERE / "atlas4_gut1000.json"
    assert [r["n"] for r in json.loads(path.read_text())] == list(range(4, 1001))
    atlas4_gutcert.verify(path)


def check_gegenbauer():
    path = HERE / "atlas4_gegen998.json"
    assert [r["n"] for r in json.loads(path.read_text())] == list(range(4, 1001))
    atlas4_gegen2.verify(path)


def check_yv():
    path = HERE / "atlas4_yv100.json"
    assert [r["n"] for r in json.loads(path.read_text())] == list(range(3, 101))
    atlas4_yvcert.verify(path)


def check_piv():
    path = HERE / "atlas4_pivgroup12.json"
    rows = json.loads(path.read_text())
    expected = {("Hermite", m, n) for m in range(1, 13) for n in range(1, 13)}
    expected |= {("Okamoto", m, n) for m in range(13) for n in range(13)}
    assert {(r["fam"], r["m"], r["n"]) for r in rows} == expected and len(rows) == len(
        expected
    )
    atlas4_pivcert.verify(path)


JOBS = {
    "small": check_arithmetic,
    "elliptic": check_elliptic,
    "meixner": check_meixner,
    "gutkin": check_gutkin,
    "gegenbauer": check_gegenbauer,
    "yv": check_yv,
    "painleve4": check_piv,
}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "sections",
        nargs="*",
        help="Choose from " + ", ".join(JOBS) + " (default: all).",
    )
    args = p.parse_args()
    for section in args.sections or JOBS:
        if section not in JOBS:
            p.error("unknown section " + section)
        JOBS[section]()
