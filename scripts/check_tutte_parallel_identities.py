#!/usr/bin/env python3
"""Exact transcription checks for the uniform parallel-Tutte proof.

The all-rank argument is proved in the accompanying text. These checks verify
its algebra from direct rank sums and do not infer an infinite theorem by testing
finitely many matroids or circuit sizes. Requires SymPy.
"""
from itertools import combinations
from math import comb
import sympy as sp

q, w, t, y, x = sp.symbols('q w t y x')


def graphic_rank(vertices, edges):
    parent = list(range(vertices))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    rank = 0
    for a, b in edges:
        a, b = find(a), find(b)
        if a != b:
            parent[a] = b
            rank += 1
    return rank


def rank_polynomial(vertices, edges, weights):
    rank = graphic_rank(vertices, edges)
    answer = 0
    for mask in range(1 << len(edges)):
        selected = [j for j in range(len(edges)) if mask >> j & 1]
        r_a = graphic_rank(vertices, [edges[j] for j in selected])
        answer += q ** (rank - r_a) * sp.prod(weights[j] for j in selected)
    return sp.expand(answer)


def check_circuits():
    for c in range(3, 15):
        s = sum(t**j for j in range(c))
        n = (c - 1) * t**c - c * t**(c - 1) + 1
        assert sp.expand((t - 1)**2 * sp.diff(s, t) - n) == 0
        assert sp.expand(sp.diff(n, t) - c * (c - 1) * t**(c - 2) * (t - 1)) == 0
        # This identity reconstructs a critical point from its critical value.
        assert sp.expand(((c - 1) * t - c) * s + c - t * (t - 1) * sp.diff(s, t)) == 0
        assert sp.gcd(sp.diff(s, t), sp.diff(s, t, 2)) == 1
        assert sp.gcd(sp.diff(s, t), s) == 1
        assert sp.gcd(sp.diff(s, t), s - 1) == 1
        # Direct normalized rank sum for the circuit matroid U_{c-1,c}.
        direct = sum(comb(c, a) * q**(c - 1 - a) * w**a for a in range(c)) + w**c
        closed = sp.cancel(((q + w)**c + (q - 1) * w**c) / q)
        changed = sp.expand(w**(c - 1) * (s.subs(t, 1 + q/w) + w))
        assert sp.expand(direct - closed) == 0
        assert sp.expand(direct - changed) == 0
    f = q*q + 3*w*q + 3*w*w + w**3
    discriminant = sp.discriminant(f, q)
    assert sp.expand(discriminant + w*w*(3 + 4*w)) == 0
    w0, q0 = -sp.Rational(3, 4), sp.Rational(9, 8)
    assert f.subs({q:q0, w:w0}) == 0
    assert sp.diff(f, q).subs({q:q0, w:w0}) == 0
    assert sp.diff(f, q, 2).subs({q:q0, w:w0}) == 2
    assert sp.diff(f, w).subs({q:q0, w:w0}) == w0**2
    assert sp.diff(discriminant, w).subs(w,w0) != 0
    return 12


def check_graphs():
    examples = [
        (2, [(0,1)], [3]),
        (3, [(0,1),(1,2),(0,2)], [1,2,3]),
        (4, [(0,1),(1,2),(0,2),(2,3),(1,3),(0,3)], [1,2,1,2,1,1]),
    ]
    for vertices, edges, multiplicities in examples:
        expanded_edges = [edge for edge, k in zip(edges, multiplicities) for _ in range(k)]
        direct = rank_polynomial(vertices, expanded_edges, [y-1]*len(expanded_edges))
        grouped = rank_polynomial(vertices, edges, [y**k-1 for k in multiplicities])
        assert sp.expand(direct-grouped) == 0
        rank = graphic_rank(vertices, edges)
        tutte = sp.cancel(grouped.subs(q, (x-1)*(y-1))/(y-1)**rank)
        assert sp.denom(tutte) == 1
        assert sp.Poly(tutte,x).degree() == rank
        assert sp.Poly(tutte,x).LC() == 1
    edges = examples[-1][1]
    v = sp.symbols('v0:6')
    full = rank_polynomial(4, edges, v)
    circuit_and_coloop = full.subs({v[0]:w,v[1]:w,v[2]:w,v[3]:2,v[4]:0,v[5]:0})
    f = q*q + 3*w*q + 3*w*w + w**3
    assert sp.expand(circuit_and_coloop - f*(q+2)) == 0
    disc = sp.discriminant(circuit_and_coloop,q)
    assert disc.subs(w,-sp.Rational(3,4)) == 0
    assert sp.diff(disc,w).subs(w,-sp.Rational(3,4)) != 0
    # Rank-one and singleton-coloop formula.
    for total in range(1,9):
        p = q + y**total - 1
        tutte = sp.cancel(p.subs(q,(x-1)*(y-1))/(y-1))
        assert sp.expand(tutte - x - sum(y**j for j in range(1,total))) == 0
    return len(examples)


if __name__ == '__main__':
    circuits = check_circuits()
    graphs = check_graphs()
    print(f'PASS: {circuits} circuit sizes, exact simple branch, {graphs} independent parallel rank sums, circuit restriction, and rank-one endpoints.')
