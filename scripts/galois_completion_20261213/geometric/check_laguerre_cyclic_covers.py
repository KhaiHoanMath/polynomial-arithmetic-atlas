#!/usr/bin/env python3
"""Exact diagnostics for Laguerre two-branch cyclic parameter covers.

The written proof supplies the unbounded theorem. This program independently
checks its identities, finite character-support classification, exceptional
square classes, denominator normalization, and quaternionic permutation action.
"""

from fractions import Fraction
from itertools import combinations
from math import factorial, gcd, lcm
from pathlib import Path
import json

import sympy as S
from sympy.combinatorics import Permutation, PermutationGroup


Y, X, s, t, r = S.symbols("Y X s t r")
P = [S.expand((-1) ** n * factorial(n) * S.assoc_laguerre(n, s, Y)) for n in range(17)]


def discriminant_formula(n):
    return S.prod(j**j * (s + j) ** (j - 1) for j in range(2, n + 1))


def expected_index(n, d, b, pair):
    if b % 2 == 0:
        if n in (4, 5) and pair == frozenset((-2, -4)):
            return 2
        if n in (3, 4) and d % 2 == 0 and pair == frozenset((-1, -3)):
            return 2
        if n in (2, 3) and pair == frozenset((-2, None)):
            return 2
        if n == 2 and d % 2 == 0 and pair == frozenset((-1, None)):
            return 2
    if n == 2 and pair == frozenset((-1, -2)):
        return gcd(gcd(d, b), 4)
    return 1


def square_in_rational_function_field(value):
    num, den = S.fraction(S.cancel(value))
    cn, fn = S.factor_list(num, s)
    cd, fd = S.factor_list(den, s)
    return bool(S.sqrt(cn / cd).is_Rational) and all(e % 2 == 0 for _, e in fn + fd)


def act(d, swap, v1, v2, u=1):
    v = (v1, v2)
    return Permutation([(1 - k if swap else k) * d + (u * j + v[k]) % d for k in range(2) for j in range(d)])


counts = {
    "recurrence_identities": 0,
    "derivative_identities": 0,
    "local_fiber_identities": 0,
    "direct_discriminants": 0,
    "character_intersection_cases": 0,
    "exceptional_square_classes": 0,
    "finite_pair_group_actions": 0,
}

for n in range(1, 17):
    assert S.expand(Y * S.diff(P[n], Y) - n * P[n] - n * (n + s) * P[n - 1]) == 0
    counts["derivative_identities"] += 1
    if n >= 2:
        assert S.expand(P[n] - (Y - 2 * n - s + 1) * P[n - 1] + (n - 1) * (n + s - 1) * P[n - 2]) == 0
        counts["recurrence_identities"] += 1
    for j in range(1, n + 1):
        assert S.expand(P[n].subs(s, -j) - Y**j * P[n - j].subs(s, j)) == 0
        counts["local_fiber_identities"] += 1

for n in range(1, 9):
    assert S.expand(S.discriminant(P[n], Y) - discriminant_formula(n)) == 0
    counts["direct_discriminants"] += 1

for n in range(2, 15):
    pairs = [frozenset(pair) for pair in combinations(list(range(-n, 0)) + [None, 42], 2)]
    for d in range(1, 33):
        supported = []
        for a in range(d):
            for e in (0, 1):
                if a == 0 and e == 0:
                    continue
                support = {-j for j in range(1, n + 1) if (Fraction(a, d) + Fraction(e * (j - 1), 2)).denominator != 1}
                at_infinity = -Fraction(n * a, d) + Fraction(e * n * (n - 1), 4)
                if at_infinity.denominator != 1:
                    support.add(None)
                assert len(support) >= 2
                if len(support) == 2:
                    order = lcm(d // gcd(a, d), 2 if e else 1)
                    supported.append((frozenset(support), order))
        for b in range(1, 17):
            for pair in pairs:
                found = 1 + sum(support == pair and b % order == 0 for support, order in supported)
                assert found == expected_index(n, d, b, pair), (n, d, b, pair, found)
                counts["character_intersection_cases"] += 1

targets = [
    (2, False, s + 2),
    (3, False, 3 * (s + 2)),
    (4, False, 3 * (s + 2) * (s + 4)),
    (5, False, 15 * (s + 2) * (s + 4)),
    (2, True, s + 1),
    (3, True, 3 * (s + 1) * (s + 3)),
    (4, True, 3 * (s + 1) * (s + 3)),
]
for n, twisted, target in targets:
    value = discriminant_formula(n)
    if twisted:
        value *= S.prod(s + j for j in range(1, n + 1))
    assert square_in_rational_function_field(value / target)
    counts["exceptional_square_classes"] += 1

j, k, u = S.symbols("j k u")
alpha = (-j + k * u) / (1 - u)
assert S.cancel((alpha + j) * (alpha + k) - (k - j)**2 * u / (1 - u)**2) == 0
assert S.cancel((r**2 + r) * (r**2 - r) / r**4 - (r**2 - 1) / r**2) == 0

for d in range(2, 25, 2):
    for h in (2, 4):
        if d % h:
            continue
        generators = [act(d, False, 1, -1), act(d, False, h, 0), act(d, True, 0 if h == 2 else 2, 0)]
        group = PermutationGroup(generators)
        assert group.order() == 2 * d**2 // h
        assert group.is_transitive()
        for unit in range(1, d):
            if gcd(unit, d) == 1:
                generators.append(act(d, False, 0, 0, unit))
        arithmetic = PermutationGroup(generators)
        assert arithmetic.order() == 2 * d**2 * int(S.totient(d)) // h
        counts["finite_pair_group_actions"] += 1

rotation = act(4, False, 1, -1)
quaternion = act(4, True, 2, 0)
q8 = PermutationGroup([rotation, quaternion])
assert q8.order() == 8 and q8.is_transitive()
assert rotation.order() == quaternion.order() == 4
assert rotation**2 == quaternion**2
assert quaternion * rotation * quaternion**-1 == rotation**-1
orders = sorted(int(g.order()) for g in q8.generate_schreier_sims())
assert orders == [1, 2, 4, 4, 4, 4, 4, 4]
arithmetic = PermutationGroup([rotation, quaternion, act(4, False, 0, 0, 3)])
assert arithmetic.order() == 16
alpha = (-1 + 2 * t**4) / (1 - t**4)
octic = (1 - t**4)**2 * X**8 - 2 * (1 - t**4) * X**4 + t**4
assert S.cancel((1 - t**4)**2 * P[2].subs({Y: X**4, s: alpha}) - octic) == 0

report = {
    "status": "passed",
    "scope": "Finite diagnostics. The exhaustive theorem is proved in laguerre_cyclic_covers.md.",
    "counts": counts,
    "quaternion_example": {
        "geometric_order": int(q8.order()),
        "element_orders": orders,
        "arithmetic_order": int(arithmetic.order()),
        "constant_field": "Q(i)",
        "cleared_polynomial_identity": "verified",
    },
}
print(json.dumps(report, indent=2))
Path(__file__).with_name("laguerre_cyclic_checks.json").write_text(json.dumps(report, indent=2) + "\n")
