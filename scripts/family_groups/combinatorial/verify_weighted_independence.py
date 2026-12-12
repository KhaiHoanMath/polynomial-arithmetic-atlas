"""Finite diagnostics for the complete weighted-independence theorem.

The proof is in weighted_independence_complete.md. These checks are not used
to infer generic Galois groups from bounded computations. They test the new
arithmetic permutation formula and its norm-sign boundary cases.
"""

from itertools import permutations, product
from math import factorial, gcd, lcm
from pathlib import Path
import json
import random

import sympy as sp
from sympy.polys.numberfields import galois_group

OUTPUT = Path(__file__).with_name("weighted_independence_verification.json")
T = sp.Symbol("T")
RNG = random.Random(20261212)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def arithmetic_permutations(g, h, n):
    m = g if n % 2 == 0 else lcm(g, 2 * h)
    units = [u for u in range(m) if gcd(u, m) == 1]
    if m == 1:
        units = [0]
    actions = []
    for u, sigma, b in product(
        units, permutations(range(n)), product(range(g), repeat=n)
    ):
        c = 0 if n % 2 == 0 else (u - 1) // 2
        if (sum(b) - c) % h:
            continue
        actions.append(
            tuple(
                sigma[i] * g + (b[i] + u * j) % g
                for i in range(n)
                for j in range(g)
            )
        )
    return m, actions


permutation_checks = []
for g in range(1, 7):
    for h in range(1, g + 1):
        if g % h:
            continue
        for n in range(1, 4):
            m, actions = arithmetic_permutations(g, h, n)
            expected = g**n * factorial(n) // h * int(sp.totient(m))
            action_set = set(actions)
            assert len(actions) == expected
            assert len(action_set) == expected, (g, h, n, "nonfaithful")
            identity = tuple(range(g * n))
            assert identity in action_set
            for _ in range(min(100, expected**2)):
                p, q = RNG.choice(actions), RNG.choice(actions)
                assert compose(p, q) in action_set, (g, h, n, "not closed")
            permutation_checks.append(
                {"g": g, "h": h, "n": n, "m": m, "order": expected}
            )


def independence_polynomial(vertex_count, edges, weights, powers, activities):
    result = 0
    independent_sets = []
    for mask in range(1 << vertex_count):
        if any(mask >> u & 1 and mask >> v & 1 for u, v in edges):
            continue
        vertices = [v for v in range(vertex_count) if mask >> v & 1]
        degree = sum(weights[v] for v in vertices)
        coefficient = sp.prod(activities[v] ** powers[v] for v in vertices)
        result += coefficient * T**degree
        independent_sets.append((vertices, degree))
    D = max(degree for _, degree in independent_sets)
    maximizing = [vertices for vertices, degree in independent_sets if degree == D]
    g = 0
    for weight in weights:
        g = gcd(g, weight)
    n = D // g
    h = 1
    if len(maximizing) == 1:
        h = g
        for v in maximizing[0]:
            h = gcd(h, powers[v])
    m = g if n % 2 == 0 else lcm(g, 2 * h)
    return sp.Poly(result, T), (g, h, n, m)


cases = [
    ("path3_unique_even_norm", 3, [(0, 1), (1, 2)],
     [2, 2, 2], [2, 1, 2], [2, 3, 5]),
    ("path3_full_wreath", 3, [(0, 1), (1, 2)],
     [2, 2, 2], [1, 1, 1], [2, 3, 5]),
    ("path3_extra_i", 3, [(0, 1), (1, 2)],
     [2, 2, 4], [2, 1, 2], [2, 3, 5]),
    ("path3_coprime_weights", 3, [(0, 1), (1, 2)],
     [1, 1, 2], [3, 4, 2], [2, 3, 5]),
    ("star_tied_maximum", 3, [(0, 1), (0, 2)],
     [3, 1, 2], [2, 2, 2], [2, 3, 5]),
    ("triangle_extra_i", 3, [(0, 1), (0, 2), (1, 2)],
     [2, 4, 6], [2, 2, 2], [2, 3, 5]),
    ("triangle_unique_even_norm", 3, [(0, 1), (0, 2), (1, 2)],
     [2, 2, 4], [2, 2, 2], [2, 3, 5]),
    ("cycle4_multiple_maxima", 4, [(0, 1), (1, 2), (2, 3), (3, 0)],
     [2, 2, 2, 2], [2, 2, 2, 2], [2, 3, 5, 7]),
    ("edge_folded_degree_one", 2, [(0, 1)],
     [4, 4], [2, 2], [1, 1]),
    ("singleton_twisted_norm", 1, [],
     [4], [2], [3]),
    ("singleton_constant_extension", 1, [],
     [4], [4], [3]),
]

specializations = []
for name, count, edges, weights, powers, activities in cases:
    f, (g, h, n, m) = independence_polynomial(
        count, edges, weights, powers, activities
    )
    expected_geometric = g**n * factorial(n) // h
    expected_arithmetic = expected_geometric * int(sp.totient(m))
    group, contained_in_alternating = galois_group(f)
    observed = int(group.order())
    assert observed == expected_arithmetic, (name, f, observed, expected_arithmetic)
    specializations.append(
        {
            "name": name,
            "polynomial": str(f.as_expr()),
            "weights": weights,
            "activity_powers": powers,
            "activities": activities,
            "generic_parameters": {"g": g, "h": h, "n": n, "m": m},
            "predicted_generic_geometric_order": expected_geometric,
            "predicted_generic_arithmetic_order": expected_arithmetic,
            "observed_specialized_arithmetic_order": observed,
        }
    )

result = {
    "purpose": "Finite diagnostics only; the uniform proof is independent.",
    "permutation_formula_cases": len(permutation_checks),
    "permutation_checks": permutation_checks,
    "rational_specialization_cases": len(specializations),
    "specializations": specializations,
}
OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
print(
    f"Passed {len(permutation_checks)} permutation-formula cases and "
    f"{len(specializations)} rational specializations."
)
print(OUTPUT)
