#!/usr/bin/env python3
"""Independent exact checks for the Ihara subdivision classification.

The proof is uniform. These checks compare:
  * graph-built nonbacktracking determinants with the binomial formulas;
  * congruence-orbit factor degrees with rational polynomial factorization;
  * the predicted full splitting degree with independent primitive elements.
No floating-point approximation or probabilistic Galois inference is used.
"""
from __future__ import annotations

from itertools import product
from math import gcd
import argparse
import json
from pathlib import Path
import sympy as S
from sympy.polys.numberfields import primitive_element

X = S.symbols("X")


def positive_squarefree(value: int) -> int:
    return int(S.prod(p for p, e in S.factorint(value).items() if e % 2))


def discriminant(value: int) -> int:
    s = positive_squarefree(value)
    if s == 1:
        return 1
    return s if s % 4 == 1 else 4 * s


def relations(A: int, B: int, n: int):
    """Return (e_A,e_B,D_e) for Theorem 2. Here n is always even."""
    assert n > 0 and n % 2 == 0 and min(A, B) >= 1
    fa, fb = S.factorint(A), S.factorint(B)
    primes = sorted(set(fa) | set(fb))
    out = []
    for ea, eb in product(range(n), repeat=2):
        vals = [ea * fa.get(p, 0) + eb * fb.get(p, 0) for p in primes]
        if any(w % (n // 2) for w in vals):
            continue
        q = int(S.prod(p ** (2 * w // n) for p, w in zip(primes, vals)))
        D = discriminant(q)
        if 2 * n % D == 0:
            out.append((ea, eb, D))
    return out


def arithmetic_group(A: int, B: int, n: int):
    R = relations(A, B, n)
    group = []
    for u in range(2 * n):
        if gcd(u, 2 * n) != 1:
            continue
        constraints = [(ea, eb, 0 if S.kronecker_symbol(D, u) == 1 else n // 2)
                       for ea, eb, D in R]
        for va, vb in product(range(n), repeat=2):
            if all((ea * va + eb * vb - rhs) % n == 0
                   for ea, eb, rhs in constraints):
                group.append((u, va, vb))
    assert len(group) * len(R) == int(S.totient(2 * n)) * n * n
    tau = (1 + n, n // 2, n // 2)
    kappa = 2 if tau in group else 1
    criterion = all(S.kronecker_symbol(D, 1 + n) == (-1) ** (ea + eb)
                    for ea, eb, D in R)
    assert (kappa == 2) == criterion
    return group, R, kappa


def orbit_degrees(group, n, block):
    def action(g, j):
        u, va, vb = g
        c = (u - 1) // 2
        shift = {"unit": 0, "A": va + c, "B": vb + c, "AB": va + vb}[block]
        return (u * j + shift) % n
    unseen = set(range(n))
    sizes = []
    while unseen:
        j = min(unseen)
        orb = {action(g, j) for g in group}
        assert j in orb and orb <= unseen
        unseen -= orb
        sizes.append(len(orb))
    return sorted(sizes)


def irreducible_degrees(f):
    _, factors = S.factor_list(f, X)
    assert all(m == 1 for _, m in factors), "A characteristic-zero binomial must be squarefree"
    return sorted(int(S.degree(g, X)) for g, _ in factors)


def nonbacktracking_polynomial(edges):
    arcs = []
    for a, b in edges:
        arcs.extend([(a, b), (b, a)])
    size = len(arcs)
    matrix = S.zeros(size)
    for i, (_, head) in enumerate(arcs):
        for j, (tail, _) in enumerate(arcs):
            if head == tail and j != (i ^ 1):
                matrix[i, j] = 1
    return matrix.charpoly(X).as_expr()


def subdivide(edges, length):
    vertex = 1 + max((max(e) for e in edges), default=-1)
    out = []
    for a, b in edges:
        path = [a]
        for _ in range(length - 1):
            path.append(vertex)
            vertex += 1
        path.append(b)
        out.extend(zip(path, path[1:]))
    return out


def polynomial_equal(actual, expected):
    assert S.Poly(actual - expected, X).is_zero


def graph_checks():
    count = 0
    for a, b, length in product(range(2, 5), range(2, 5), range(1, 4)):
        edges = [(i, a + j) for i in range(a) for j in range(b)]
        A, B, n = a - 1, b - 1, 2 * length
        expected = ((X**n - 1)**(A * B) * (X**n + A)**B
                    * (X**n + B)**A * (X**n - A * B))
        polynomial_equal(nonbacktracking_polynomial(subdivide(edges, length)), expected)
        count += 1
    for k, length in product(range(2, 7), range(1, 5)):
        edges = [(0, 1)] * k
        expected = (X**(2 * length) - (k - 1)**2) * (X**(2 * length) - 1)**(k - 1)
        polynomial_equal(nonbacktracking_polynomial(subdivide(edges, length)), expected)
        count += 1
    for r, length in product(range(1, 6), range(1, 5)):
        edges = [(0, 0)] * r
        expected = ((X**length - (2 * r - 1)) * (X**length - 1)**r
                    * (X**length + 1)**(r - 1))
        polynomial_equal(nonbacktracking_polynomial(subdivide(edges, length)), expected)
        count += 1
    # Two structurally different pendant attachments exercise the zero factor.
    core = subdivide([(0, 1)] * 3, 2)
    original = nonbacktracking_polynomial(core)
    for tree in [[(0, 20), (20, 21), (20, 22)], [(0, 20), (1, 21), (21, 22)]]:
        polynomial_equal(nonbacktracking_polynomial(core + tree), X**6 * original)
        count += 1
    return count


def orbit_checks():
    count = 0
    examples = []
    for A, B, n in product(range(1, 6), range(1, 6), [2, 4, 6, 8, 10, 12]):
        group, R, kappa = arithmetic_group(A, B, n)
        for block, poly in [("unit", X**n - 1), ("A", X**n + A),
                            ("B", X**n + B), ("AB", X**n - A * B)]:
            got = orbit_degrees(group, n, block)
            expected = irreducible_degrees(poly)
            assert got == expected, (A, B, n, block, got, expected)
            count += 1
        if (A, B, n) in [(1, 1, 6), (2, 3, 4), (2, 2, 4), (1, 3, 4), (4, 4, 8)]:
            examples.append(dict(A=A, B=B, n=n, relation_count=len(R),
                                 ambient_order=len(group), kernel=kappa,
                                 splitting_degree=len(group) // kappa))
    return count, examples


def splitting_degree_checks():
    cases = [(1, 1, 2), (2, 3, 2), (2, 2, 2), (1, 2, 4),
             (2, 2, 4), (1, 3, 4), (1, 1, 6), (2, 3, 4),
             (3, 12, 4), (2, 8, 4), (2, 3, 6), (1, 2, 8), (4, 9, 6),
             (4, 4, 8)]
    checked = []
    for A, B, n in cases:
        group, R, kappa = arithmetic_group(A, B, n)
        zeta = S.exp(2 * S.pi * S.I / n)
        xi = S.exp(S.pi * S.I / n)
        f, _ = primitive_element([zeta, xi * S.root(A, n), xi * S.root(B, n)], X)
        actual = int(S.degree(f, X))
        expected = len(group) // kappa
        assert actual == expected, (A, B, n, actual, expected)
        checked.append(dict(A=A, B=B, n=n, degree=actual))
    return checked


def single_radical_checks():
    """Check both label actions, including extracted powers and conductor cases."""
    count = 0
    for c, length in product(range(2, 13), range(1, 13)):
        fc = S.factorint(c)
        h = gcd(*[int(e) for e in fc.values()])
        b = int(S.prod(p ** (int(e) // h) for p, e in fc.items()))
        g = gcd(length, h)
        d, hp = length // g, h // g
        D = discriminant(b)
        epsilon = 2 if d % 2 == 0 and 2 * length % D == 0 else 1
        group = [(u, v) for u, v in product(range(2 * length), range(d))
                 if gcd(u, 2 * length) == 1
                 and (epsilon == 1 or (-1)**v == S.kronecker_symbol(D, u))]
        assert len(group) == int(S.totient(2 * length)) * d // epsilon
        for multiplier, poly in [(1, X**length-c), (2, X**(2*length)-c*c)]:
            modulus = multiplier * length
            unseen = set(range(modulus))
            sizes = []
            while unseen:
                j = min(unseen)
                orb = {(u*j + multiplier*g*hp*v) % modulus for u, v in group}
                assert j in orb and orb <= unseen
                unseen -= orb
                sizes.append(len(orb))
            assert sorted(sizes) == irreducible_degrees(poly), (c, length, multiplier)
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = {"graph_determinants": graph_checks()}
    print("Graph determinants checked:", report["graph_determinants"], flush=True)
    count, examples = orbit_checks()
    report["binomial_factorization_comparisons"] = count
    report["examples"] = examples
    print("Independent binomial factorizations checked:", count, flush=True)
    report["single_radical_factorization_comparisons"] = single_radical_checks()
    print("Theta/bouquet radical actions checked:",
          report["single_radical_factorization_comparisons"], flush=True)
    report["independent_splitting_fields"] = splitting_degree_checks()
    print("Independent splitting fields checked:", len(report["independent_splitting_fields"]), flush=True)
    report["status"] = "passed"
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
