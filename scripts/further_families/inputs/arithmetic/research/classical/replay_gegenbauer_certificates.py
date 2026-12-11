"""Replay the finite Gegenbauer certificates; no factorization routine is used.

Input polynomials are reconstructed by the three-term Gegenbauer recurrence,
independently of the factorial formula used by the certificate generator.
Every finite-field factor is checked with Rabin's irreducibility criterion.
Only exact integer arithmetic and finite-field polynomial arithmetic are used.
"""
from __future__ import annotations

import argparse
import json
from functools import reduce
from math import comb, gcd, isqrt
from pathlib import Path

from flint import nmod_poly

if not __debug__:
    raise RuntimeError("Certificate verification requires assertions; run Python without -O.")


def is_prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


def prime_divisors(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def recurrence_coefficients(r, n):
    """Return n! C_n^(r+1/2), then make its parity quotient primitive."""
    prev = [1]
    if n == 0:
        return prev
    current = [0, 2 * r + 1]
    for k in range(2, n + 1):
        nxt = [0] + [(2 * k + 2 * r - 1) * a for a in current]
        for j, a in enumerate(prev):
            nxt[j] -= (k - 1) * (k + 2 * r - 1) * a
        prev, current = current, nxt
    current = current[n % 2:]
    content = reduce(gcd, current)
    return [a // content for a in current]


def vp(a, p):
    result = 0
    while a % p == 0:
        result += 1
        a //= p
    return result


def check_criterion(r, row, primes):
    m, delta = row["m"], row["delta"]
    assert m >= max(2 * r, 4)
    n = 2 * m + delta
    numerator = denominator = 1
    for j in range(1, r + 1):
        numerator *= n + j
    for j in range(r + 1, 2 * r + 1):
        denominator *= n + j
    U = V = Z = 1
    for p in primes:
        if p > m:
            break
        exponent = vp(numerator, p) - vp(denominator, p)
        if exponent > 0:
            U *= p ** exponent
        else:
            V *= p ** (-exponent)
        power = 1
        while power * p <= 2 * n + 2 * r + 1:
            power *= p
        Z *= power
    assert (U, V, Z) == tuple(int(row[key]) for key in ("U", "V", "Z"))
    assert 16 ** m * V ** 2 > 64 * m * comb(m + r, r) ** 2 * Z ** 2 * U ** 2


def rabin_irreducible(f, p):
    """Check x^(p^d)=x mod f and gcd(f,x^(p^(d/q))-x)=1 for q|d."""
    d = f.degree()
    assert d >= 1 and int(f[d]) == 1
    x = nmod_poly([0, 1], p) % f
    targets = {d // q for q in prime_divisors(d)}
    frobenius = x
    for i in range(1, d + 1):
        frobenius = frobenius.pow_mod(p, f)
        if i in targets:
            assert f.gcd(frobenius - x).degree() == 0
    assert frobenius == x


def check_modular(r, row):
    m, delta = row["m"], row["delta"]
    coeff = recurrence_coefficients(r, 2 * m + delta)
    assert coeff == list(map(int, row["coefficients"]))
    assert len(coeff) - 1 == 2 * m
    check_explicit_modular(coeff, row)


def check_explicit_modular(coeff, row):
    degree = len(coeff) - 1
    candidates = set(range(1, degree // 2 + 1))
    for step in row["steps"]:
        p = step["prime"]
        assert is_prime(p) and coeff[-1] % p
        f = nmod_poly(coeff, p)
        assert f.gcd(f.derivative()).degree() == 0
        factors = [nmod_poly(c, p) for c in step["factors"]]
        assert [g.degree() for g in factors] == step["factor_degrees"]
        product = nmod_poly([step["leading_coefficient"]], p)
        subsets = {0}
        for g in factors:
            rabin_irreducible(g, p)
            product *= g
            subsets |= {s + g.degree() for s in subsets}
        assert product == f
        candidates &= subsets
        assert sorted(candidates) == step["remaining_degrees"]
    assert not candidates and row["certified"] is True


def check_reducible(r, row):
    m, delta = row["m"], row["delta"]
    coeff = recurrence_coefficients(r, 2 * m + delta)
    assert coeff == list(map(int, row["coefficients"]))
    product = [row.get("integer_content", 1)]
    certificates = row.get("factor_certificates", [{"linear": True}] * len(row["integer_factors"]))
    assert len(certificates) == len(row["integer_factors"])
    for factor, certificate in zip(row["integer_factors"], certificates):
        assert len(factor) >= 2 and factor[-1]
        assert reduce(gcd, factor) == 1
        if len(factor) == 2:
            assert certificate.get("linear") is True
        else:
            check_explicit_modular(factor, certificate)
        nxt = [0] * (len(product) + len(factor) - 1)
        for i, a in enumerate(product):
            for j, b in enumerate(factor):
                nxt[i + j] += a * b
        product = nxt
    assert product == coeff


def replay(path):
    report = json.loads(Path(path).read_text())
    r, cutoff = report["r"], report["tail_from_m"]
    assert 0 <= r <= 13 and cutoff == 1000
    assert report["m_range"] == [1, cutoff - 1] and report["delta_range"] == [0, 1]
    primes = [p for p in range(2, cutoff) if is_prime(p)]
    seen = set()
    for row in report["criterion_cases"]:
        key = (row["m"], row["delta"])
        assert key not in seen
        seen.add(key)
        check_criterion(r, row, primes)
    for row in report["modular_cases"]:
        key = (row["m"], row["delta"])
        assert key not in seen
        seen.add(key)
        check_modular(r, row)
    for row in report["reducible_cases"]:
        key = (row["m"], row["delta"])
        assert key not in seen
        seen.add(key)
        check_reducible(r, row)
    assert seen == {(m, delta) for m in range(1, cutoff) for delta in (0, 1)}
    print(json.dumps({"file": str(path), "r": r, "all_checks_pass": True,
        "finite_cases": len(seen), "irreducible_cases": len(seen) - len(report["reducible_cases"]),
        "reducible_cases": [(row["m"], row["delta"]) for row in report["reducible_cases"]]}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificates", nargs="+")
    args = parser.parse_args()
    for path in args.certificates:
        replay(path)
