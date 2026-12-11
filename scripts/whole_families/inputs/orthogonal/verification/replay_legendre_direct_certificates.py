"""Replay the complete finite part of the direct Legendre proof.

No polynomial factoring routine is invoked. Input polynomials are reconstructed
from the integer recurrence for T_n=2^n*n!*P_n, independently of the factorial
formula used for certificate discovery. The common modular kernel checks every
factor using Rabin's criterion and proves the degree-subset obstruction.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path

from replay_radau_certificates import check_modular, is_prime

if not __debug__:
    raise RuntimeError("Certificate verification requires assertions; run Python without -O.")


def legendre_residuals(nmax):
    """Yield primitive P_n(X)/X^delta using T_(n+1)=2(2n+1)XT_n-4n^2T_(n-1)."""
    previous, current = [1], [0, 2]
    yield 0, [1]
    for n in range(1, nmax + 1):
        delta = n % 2
        assert len(current) == n + 1 and current[-1] > 0
        assert all(c == 0 for j, c in enumerate(current) if j % 2 != delta)
        residual = current[delta:]
        content = reduce(gcd, residual)
        coeff = [c // content for c in residual]
        assert coeff[0] != 0 and reduce(gcd, coeff) == 1
        yield n, coeff
        following = [0] + [2 * (2 * n + 1) * c for c in current]
        for j, c in enumerate(previous):
            following[j] -= 4 * n * n * c
        previous, current = current, following


def check_criterion(row):
    n = row["n"]
    assert n % 2 == 0 or not is_prime(n)
    m, delta = divmod(n, 2)
    S, M = 2 * n + 1, m + 2
    Z = 1
    for p in range(2, M + 1):
        if not is_prime(p):
            continue
        power = p
        while power * p <= S:
            power *= p
        Z *= power
    assert all(row[key] == value for key, value in (("m", m), ("delta", delta), ("S", S), ("M", M)))
    assert int(row["Z"]) == Z
    assert m >= 10 and 16 ** m > 64 * m * Z ** 2


def check_tail():
    # Exact lower sums for exp certify log 2<7/10 and log 3<11/10.
    def exp_lower(q):
        total = term = Fraction(1)
        for j in range(1, 31):
            term *= q / j
            total += term
        return total
    assert exp_lower(Fraction(7, 10)) > 2
    assert exp_lower(Fraction(11, 10)) > 3
    assert 23 ** 2 > 4 * 128 + 3
    upper = 25 * Fraction(11, 10) + Fraction(13, 2) * Fraction(7, 10)
    assert upper == Fraction(641, 20) < Fraction(256, 7)
    # The analytic proof uses log(4/3)>2/7 and monotonicity after division by m.


def replay(path):
    report = json.loads(Path(path).read_text())
    assert report["finite_range_n"] == [2, 255]
    assert report["tail_from_m"] == 128 and report["tail_from_n"] == 256
    check_tail()
    seen = set()
    for row in report["criterion_cases"]:
        n = row["n"]
        assert 2 <= n <= 255 and n not in seen
        check_criterion(row)
        seen.add(n)
    eisenstein = {row["n"]: row for row in report["eisenstein_cases"]}
    modular = {row["n"]: row for row in report["modular_cases"]}
    assert len(eisenstein) == len(report["eisenstein_cases"])
    assert len(modular) == len(report["modular_cases"])
    for n, coeff in legendre_residuals(255):
        if n in eisenstein:
            row = eisenstein[n]
            p = row["prime"]
            assert 2 <= n <= 255 and n not in seen and n % 2 == 1
            assert p == n and is_prime(p) and row["degree"] == len(coeff) - 1 == n - 1
            assert coeff[-1] % p != 0
            assert all(c % p == 0 for c in coeff[:-1])
            assert coeff[0] % (p * p) != 0
            seen.add(n)
        if n in modular:
            row = modular[n]
            degree = n - (n % 2)
            assert 2 <= n <= 255 and n not in seen and row["degree"] == degree == len(coeff) - 1
            # The common checker names the polynomial degree "n" internally.
            check_modular(coeff, {**row, "n": degree})
            seen.add(n)
    assert seen == set(range(2, 256))
    assert not (set(eisenstein) - seen) and not (set(modular) - seen)
    summary = {
        "finite_indices": len(seen),
        "criterion_cases": len(report["criterion_cases"]),
        "eisenstein_cases": len(eisenstein),
        "modular_cases": len(modular),
        "retained_reductions": sum(len(row["steps"]) for row in modular.values()),
        "largest_prime": max(step["prime"] for row in modular.values() for step in row["steps"]),
        "largest_modular_index": max(modular),
    }
    assert summary == report["summary"]
    assert (summary["criterion_cases"], summary["eisenstein_cases"], summary["modular_cases"]) == (160, 53, 41)
    print(json.dumps({"file": str(path), "all_checks_pass": True, **summary}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate")
    args = parser.parse_args()
    replay(args.certificate)
