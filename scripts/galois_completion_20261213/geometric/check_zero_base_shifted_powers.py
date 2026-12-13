#!/usr/bin/env python3
"""Exact diagnostics for the all-shift, two-power zero-base theorem.

These finite checks do not replace the written proof. They check recurrence
and derivative identities, the rational exceptional-shift table, arithmetic
permutation actions including their twists, boundary factorization, and a few
independent rational-specialization Galois groups.
"""

from __future__ import annotations

import json
from math import factorial, gcd, lcm
from pathlib import Path

import sympy as s
from sympy.combinatorics import Permutation, PermutationGroup


Y, X, T, t = s.symbols("Y X T t")
R = [s.Poly(1, Y), s.Poly(Y, Y)]
for n in range(1, 80):
    R.append(s.Poly(Y * R[-1].as_expr() - R[-2].as_expr(), Y))


def classify(n: int, B: int, d: int, b: int) -> tuple[int, int, str]:
    pn, qn = R[n].eval(B), R[n - 1].eval(B)
    if qn == 0:
        return d, int((-1) ** n * pn), "denominator"
    if pn == 0:
        return gcd(d, b), int((-1) ** (n + 1) * qn), "numerator"
    return 1, 1, "generic"


def action(n: int, d: int, pi: tuple[int, ...], v: list[int], a: int):
    return Permutation(
        [pi[i] * d + (a * j + v[i]) % d for i in range(n) for j in range(d)]
    )


def arithmetic_group(n: int, d: int, h: int, eps: int):
    ell = d if eps == 1 else lcm(d, 2 * h)
    ident = tuple(range(n))
    generators = []
    # Adjacent block transpositions generate S_n.
    for i in range(n - 1):
        pi = list(ident)
        pi[i], pi[i + 1] = pi[i + 1], pi[i]
        generators.append(action(n, d, tuple(pi), [0] * n, 1))
    # Differences and h e_1 generate precisely the rotation-sum kernel.
    for i in range(1, n):
        v = [0] * n
        v[0], v[i] = 1, -1
        generators.append(action(n, d, ident, v, 1))
    v = [0] * n
    v[0] = h
    generators.append(action(n, d, ident, v, 1))
    # Use every cyclotomic unit as a lift; the exact sum is forced.
    for a in range(1, ell + 1):
        if gcd(a, ell) != 1:
            continue
        v = [0] * n
        v[0] = 0 if eps == 1 else ((a - 1) // 2) % h
        generators.append(action(n, d, ident, v, a))
    return PermutationGroup(generators), ell


counts = {
    "derivative_identities": 0,
    "riccati_identities": 0,
    "squarefree_branch_discriminants": 0,
    "exceptional_shift_table": 0,
    "arithmetic_permutation_groups": 0,
    "binomial_factorizations": 0,
}

for n in range(1, 31):
    pn, qn = R[n].as_expr(), R[n - 1].as_expr()
    assert s.expand((4 - Y**2) * s.diff(pn, Y) + n * Y * pn - 2 * (n + 1) * qn) == 0
    counts["derivative_identities"] += 1
    riccati = (4 - Y**2) * (s.diff(pn, Y) * qn - pn * s.diff(qn, Y))
    riccati -= 2 * n * pn**2 - (2 * n + 1) * Y * pn * qn + 2 * (n + 1) * qn**2
    assert s.expand(riccati) == 0
    counts["riccati_identities"] += 1

for n in range(2, 13):
    disc = s.Poly(s.discriminant(R[n].as_expr() - T * R[n - 1].as_expr(), Y), T)
    assert disc.degree() == 2 * n - 2
    assert disc.eval(0) != 0
    assert s.gcd(disc, disc.diff()).degree() == 0
    counts["squarefree_branch_discriminants"] += 1

for n in range(1, 81):
    for B in (-1, 0, 1):
        h, eps, case = classify(n, B, 12, 18)
        if B == 0:
            expected = (12, (-1) ** (n // 2), "denominator") if n % 2 == 0 else (6, (-1) ** ((n - 1) // 2), "numerator")
        elif n % 3 == 1:
            expected = (1, 1, "generic")
        elif n % 3 == 0:
            expected = (12, 1 if B == 1 else (-1) ** (n // 3), "denominator")
        else:
            expected = (6, -1 if B == 1 else (-1) ** ((n - 2) // 3), "numerator")
        assert (h, eps, case) == expected
        counts["exceptional_shift_table"] += 1

for n in range(1, 5):
    for d in range(1, 9):
        for h in s.divisors(d):
            for eps in (1, -1):
                group, ell = arithmetic_group(n, d, h, eps)
                assert group.order() == factorial(n) * d**n * int(s.totient(ell)) // h
                if n >= 2:
                    assert group.is_transitive()
                counts["arithmetic_permutation_groups"] += 1

for d in range(1, 17):
    for b in range(1, 17):
        h = gcd(d, b)
        d0, b0 = d // h, b // h
        factors = []
        for e in s.divisors(h):
            degree = int(s.totient(e))
            phi = s.Poly(s.cyclotomic_poly(e, Y), Y)
            factor = sum(coef * X ** (d0 * j[0]) * t ** (b0 * (degree - j[0])) for j, coef in phi.terms())
            assert s.Poly(factor, X).degree() == d0 * degree
            factors.append(factor)
        assert s.expand(s.prod(factors) - (X**d - t**b)) == 0
        counts["binomial_factorizations"] += 1

specializations = []
for n, d, b, B, t0, expected in [
    (2, 2, 1, 0, 2, 8),
    (2, 2, 2, -1, 2, 4),
    (2, 2, 2, 1, 2, 8),
    (2, 3, 1, 0, 2, 12),
    (3, 2, 2, 0, 1, 24),  # A genuine specialization drop: seed discriminant 49.
    (3, 2, 2, 0, 2, 48),
    (3, 1, 2, 0, 2, 6),
]:
    f = s.Poly(R[n].as_expr().subs(Y, B + X**d) - t0**b * R[n - 1].as_expr().subs(Y, B + X**d), X)
    group, _ = s.polys.numberfields.galois_group(f)
    assert group.order() == expected, (f, group.order(), expected)
    specializations.append({
        "n": n, "d": d, "b": b, "B": B, "t": t0,
        "polynomial": str(f.as_expr()), "group_order": int(group.order()),
    })

report = {
    "status": "passed",
    "scope": "Finite exact diagnostics; the unbounded theorem is proved in zero_base_shifted_powers.md.",
    "counts": counts,
    "independent_specializations": specializations,
}
print(json.dumps(report, indent=2))
Path(__file__).with_name("zero_base_checks.json").write_text(json.dumps(report, indent=2) + "\n")
