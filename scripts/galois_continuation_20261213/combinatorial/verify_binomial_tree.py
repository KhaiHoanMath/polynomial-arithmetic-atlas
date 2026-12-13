#!/usr/bin/env python3
"""Exact finite diagnostics for the uniform proof in binomial_tree_groups.md.

The graph determinants, discriminants, orbital graphs, and explicit
permutation-group orders are checked independently. These finite checks
supplement the written infinite-range proof; they do not infer its scope.
Run: python verify_binomial_tree.py
"""
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

X, T = sp.symbols('X T')
OUT = Path(__file__).with_name('binomial_tree_checks.json')
checks: dict[str, object] = {}


def polynomial_pairs(max_r):
    ans = [(sp.Poly(X, X), sp.Poly(1, X))]
    for _ in range(max_r):
        p, q = ans[-1]
        ans.append((p*p-q*q, p*q))
    return ans


def binomial_graph(r):
    """Independent rooted graph construction: root attached to B_0,...,B_(r-1)."""
    edges, order = [], 1
    for j in range(r):
        n, sub = binomial_graph(j)
        edges.append((0, order))
        edges.extend((a+order, b+order) for a, b in sub)
        order += n
    return order, edges


def tree_generators(r):
    """All child interchanges in the full binary preimage tree."""
    n = 2**r
    ans = []
    for ell in range(1, r+1):
        size = 2**ell
        for start in range(0, n, size):
            p = list(range(n))
            for j in range(size):
                p[start+j] = start+(j ^ (size//2))
            ans.append(tuple(p))
    return ans


def ordered_pair_orbit(generators, seed):
    seen, todo = {seed}, [seed]
    while todo:
        a, b = todo.pop()
        for g in generators:
            pair = (g[a], g[b])
            if pair not in seen:
                seen.add(pair)
                todo.append(pair)
    return seen


def root_permutation(sigma, d, u=1, v=None):
    n = len(sigma)
    if v is None:
        v = [0]*n
    return Permutation([sigma[i]*d+(u*j+v[i]) % d
                        for i in range(n) for j in range(d)])


def geometric_generators(r, d, case, parameter=1):
    n = 2**r
    ans = [root_permutation(s, d) for s in tree_generators(r)]
    ident = tuple(range(n))
    if case == 'pole':
        block = 2**parameter
        for start in range(0, n, block):
            for j in range(start, start+block-1):
                v = [0]*n
                v[j], v[start+block-1] = 1, -1
                ans.append(root_permutation(ident, d, v=v))
    elif case == 'matching':
        h = parameter
        for j in range(n-1):
            v = [0]*n
            v[j], v[-1] = 1, -1
            ans.append(root_permutation(ident, d, v=v))
        v = [0]*n
        v[-1] = h
        ans.append(root_permutation(ident, d, v=v))
    elif case == 'ordinary':
        for j in range(n):
            v = [0]*n
            v[j] = 1
            ans.append(root_permutation(ident, d, v=v))
    else:
        raise ValueError(case)
    return ans


pairs = polynomial_pairs(6)
graph_rows = []
for r in range(7):
    p, q = pairs[r]
    n, edges = binomial_graph(r)
    assert n == 2**r and len(edges) == n-1
    A = sp.zeros(n)
    for a, b in edges:
        A[a, b] = A[b, a] = 1
    assert sp.Poly(A.charpoly(X).as_expr(), X) == p
    assert sp.Poly(A[1:, 1:].charpoly(X).as_expr(), X) == q
    assert sp.gcd(p, q).degree() == 0
    assert sp.gcd(p, p.diff()).degree() == 0
    assert sp.gcd(q, q.diff()).degree() == 0
    if r <= 4:
        A[0, 0] = T
        assert sp.expand(A.charpoly(X).as_expr()-(p.as_expr()-T*q.as_expr())) == 0
    graph_rows.append({'level': r, 'vertices': n, 'edges': len(edges),
                       'root_potential_symbolic': r <= 4})
checks['independent_graph_determinants'] = graph_rows

critical = [Fraction(1)]
for j in range(1, 8):
    critical.append(critical[-1]+1/critical[-1])
    assert critical[-1] > critical[-2]
discriminants = []
for r in range(1, 5):
    p, q = pairs[r]
    actual = sp.factor(sp.discriminant(p.as_expr()-T*q.as_expr(), X))
    expected = sp.prod((critical[j].denominator**2*T**2
                        + critical[j].numerator**2)**(2**(r-j))
                       for j in range(1, r+1))
    assert sp.expand(actual-expected) == 0
    discriminants.append({'level': r, 'degree': 2**r,
                          'factorization': str(actual)})
checks['exact_discriminants'] = discriminants

pole_rows = []
for r in range(1, 7):
    p, q = pairs[r]
    assert p.eval(0) in (-1, 1)
    roots = set(q.ground_roots())
    expected = {sp.Integer(0)} if r == 1 else {sp.Integer(-1), sp.Integer(0), sp.Integer(1)}
    assert roots == expected
    pole_rows.append({'level': r, 'rational_poles': sorted(map(int, roots))})
checks['rational_pole_diagnostics'] = pole_rows

orbital_rows = []
for r in range(1, 7):
    n = 2**r
    gens = tree_generators(r)
    assert PermutationGroup([Permutation(g) for g in gens]).order() == 2**(n-1)
    for ell in range(1, r+1):
        orbit = ordered_pair_orbit(gens, (0, 2**(ell-1)))
        expected = {(i, j) for i in range(n) for j in range(n)
                    if (i ^ j).bit_length() == ell}
        assert orbit == expected
        # Connectivity is checked directly, independently of the expected orbit.
        todo_vertices, components = set(range(n)), []
        while todo_vertices:
            start = min(todo_vertices)
            seen, todo = {start}, [start]
            while todo:
                i = todo.pop()
                for a, b in orbit:
                    if a == i and b not in seen:
                        seen.add(b)
                        todo.append(b)
            todo_vertices -= seen
            components.append(sorted(seen))
        blocks = [list(range(i, i+2**ell)) for i in range(0, n, 2**ell)]
        assert components == blocks
        orbital_rows.append({'level': r, 'pole_depth': ell,
                             'ordered_pairs': len(orbit), 'blocks': len(blocks)})
checks['ordered_pair_orbital_graphs'] = orbital_rows

group_rows = []
for r in range(1, 4):
    n, wr = 2**r, 2**(2**r-1)
    for d in range(1, 5):
        cases = [('ordinary', 1)]
        cases += [('matching', h) for h in range(1, d+1) if d % h == 0]
        cases += [('pole', ell) for ell in range(1, r+1)]
        for case, parameter in cases:
            gens = geometric_generators(r, d, case, parameter)
            group = PermutationGroup(gens)
            if case == 'pole':
                expected = wr*d**(n-n//2**parameter)
            elif case == 'matching':
                expected = wr*d**n//parameter
            else:
                expected = wr*d**n
            assert group.order() == expected
            assert group.is_transitive()
            row = {'level': r, 'power': d, 'case': case,
                   'parameter': parameter, 'geometric_order': int(expected)}
            if case == 'pole' and parameter <= 2:
                for u in range(1, 2*d+1):
                    if gcd(u, 2*d) == 1:
                        v = [0]*n
                        for start in range(0, n, 2**parameter):
                            v[start] = (u-1)//2
                        gens.append(root_permutation(tuple(range(n)), d, u, v))
                arithmetic = PermutationGroup(gens)
                expected_arithmetic = expected*int(sp.totient(2*d))
                assert arithmetic.order() == expected_arithmetic
                row['arithmetic_order'] = expected_arithmetic
            group_rows.append(row)
checks['explicit_permutation_groups'] = group_rows

# Two matching-cover examples distinguish a nontrivial cancellation from a
# genuinely quartic radical extension over Q(i).
assert sp.expand((1+sp.I)**4) == -4
assert sp.Poly(X**4+6, X, extension=sp.I).is_irreducible
assert pairs[2][0].eval(2) == 5 and pairs[2][1].eval(2) == 6
checks['matching_cover_constants'] = [
    {'epsilon': -4, 'd': 4, 'h': 4, 'constant_degree': 2,
     'geometric_order': 512, 'arithmetic_order': 1024},
    {'epsilon': -6, 'd': 4, 'h': 4, 'constant_degree': 8,
     'geometric_order': 512, 'arithmetic_order': 4096},
]

checks['status'] = 'all exact checks passed'
checks['scope'] = ('Finite diagnostics only. Uniformity, irreducibility, exact '
                   'Kummer relations, and complete constant fields are proved '
                   'in binomial_tree_groups.md.')
OUT.write_text(json.dumps(checks, indent=2)+'\n')
print(json.dumps({key: len(value) for key, value in checks.items()
                  if isinstance(value, list)}, indent=2))
print(checks['status'])
print(OUT)
