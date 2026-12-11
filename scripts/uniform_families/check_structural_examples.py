#!/usr/bin/env python3
"""Independent exact boundary examples for graph and matrix-pencil statements.

These are finite diagnostics, not the proofs of the general theorems. They
check the important loss of fixed factors under a rational substitution,
the new explanatory pencil example, and loops/parallel edges in the Ihara
normalization. No floating-point computation is used.
"""
import itertools
import json
import sympy as s

if not __debug__:
    raise RuntimeError('Run without Python -O.')

X, Y, T, u = s.symbols('X Y T u')
checks = []


def require(condition, name):
    if not condition:
        raise ValueError(name)
    checks.append(name)


def graph_matrix(vertices, edges):
    arcs = [(a, b) for a, b in edges for a, b in ((a, b), (b, a))]
    return s.Matrix(len(arcs), len(arcs),
                    lambda i, j: int(arcs[i][1] == arcs[j][0] and j != (i ^ 1)))


# A center potential on a star has many fixed zero roots. The substitution
# G=1/X removes all those fixed factors after the prescribed clearing.
for leaves in range(1, 9):
    A = s.zeros(leaves + 1)
    for j in range(1, leaves + 1):
        A[0, j] = A[j, 0] = 1
    p = A.charpoly(Y).as_expr()
    q = A[1:, 1:].charpoly(Y).as_expr()
    g = s.Poly(s.gcd(p, q), Y).monic().as_expr()
    require(s.expand(g - Y ** (leaves - 1)) == 0, f'star-{leaves}-fixed-gcd')
    moving = s.cancel((p - T * q) / g)
    require(s.expand(moving - (Y * Y - T * Y - leaves)) == 0, f'star-{leaves}-moving-factor')
    cleared = s.cancel(X ** (leaves + 1) * (p - T * q).subs(Y, 1 / X))
    require(s.expand(cleared - (1 - T * X - leaves * X ** 2)) == 0, f'star-{leaves}-rational-degree-drop')

L = s.Matrix([[2, 1], [1, 1]])
M = s.diag(0, 1)
theta = s.Rational(1, 3)
K = theta * L * M + (1 - theta) * M * L
require(L * M != M * L, 'positive-pencil-noncommutation')
require(L.det() == 1 and L[0, 0] > 0, 'positive-pencil-definite')
require(L.charpoly(Y).as_expr() == Y ** 2 - 3 * Y + 1, 'positive-pencil-leading-polynomial')
expected = Y ** 2 - (3 * T + 1) * Y + T ** 2 + T - s.Rational(2, 9)
require(s.expand((Y * s.eye(2) - T * L - K).det() - expected) == 0,
        'positive-pencil-explanatory-determinant')

# The polynomial theorem cannot be extended to arbitrary rational maps.
p = X ** 2 - 3 * X + 1
U, V = -(2 * X ** 2 + X - 2), 3 * p
A, C = X ** 2 + X - 4, 8 * X ** 2 - 7 * X + 1
factors = (3 * T * p + A, 3 * T * p + C)
require(s.cancel(V ** 2 * expected.subs(Y, U / V) - factors[0] * factors[1]) == 0,
        'positive-pencil-rational-counterexample')
for index, numerator in enumerate((U, A, C)):
    require(s.resultant(p, numerator, X) == -19,
            f'positive-pencil-rational-coprimality-{index}')
for index, factor in enumerate(factors):
    require(s.degree(factor, X) == 2 and s.degree(factor, T) == 1,
            f'positive-pencil-rational-factor-degrees-{index}')
    require(s.discriminant(factor, X) == 45 * T ** 2 + 18 * T + 17,
            f'positive-pencil-rational-factor-discriminant-{index}')
require(s.discriminant(45 * T ** 2 + 18 * T + 17, T) == -2736,
        'positive-pencil-rational-squarefree-discriminant')

# Positivity and the uniform weight range are substantive hypotheses.
M0 = s.Matrix([[0, 1], [1, 0]])
L0 = s.diag(s.sqrt(2), -s.sqrt(2))
require((L0 * M0 + M0 * L0) / 2 == s.zeros(2) and L0 * M0 != M0 * L0,
        'indefinite-pencil-counterexample')
lp, lm = (3 + s.sqrt(5)) / 2, (3 - s.sqrt(5)) / 2
L1 = s.diag(lp, lm)
theta1 = -lm / s.sqrt(5)
K1 = (theta1 * L1 * M0 + (1 - theta1) * M0 * L1).applyfunc(s.simplify)
require(K1 == s.Matrix([[0, 0], [3, 0]]), 'negative-weight-pencil-counterexample')
require(s.expand((Y * s.eye(2) - T * L1 - K1).det()) == Y ** 2 - 3 * T * Y + T ** 2,
        'negative-weight-pencil-factorization')

# A genus-one root curve with cyclic (not doubly transitive) monodromy
# still admits a reducible rational pullback.
genus_factors = (2 * X * T ** 2 - X ** 2 - 1, 2 * X * T ** 2 + X ** 2 + 1)
require(s.cancel((2 * X) ** 2 * (T ** 4 - Y ** 2 - 1).subs(Y, (X ** 2 - 1) / (2 * X))
                 - genus_factors[0] * genus_factors[1]) == 0, 'genus-one-rational-counterexample')
for index, factor in enumerate(genus_factors):
    require(s.discriminant(factor, X) == 4 * (T ** 4 - 1), f'genus-one-factor-discriminant-{index}')
require(s.gcd(T ** 4 - 1, s.diff(T ** 4 - 1, T)) == 1, 'genus-one-four-simple-branch-points')

# Every labelled simple graph through four vertices, plus multigraph and
# loop boundaries. Reversal is by arc index, even when endpoints coincide.
graphs = []
for n in range(1, 5):
    possible = list(itertools.combinations(range(n), 2))
    for bits in range(1 << len(possible)):
        graphs.append((n, [edge for j, edge in enumerate(possible) if bits >> j & 1]))
graphs.extend([(1, [(0, 0)]), (1, [(0, 0), (0, 0)]),
               (2, [(0, 1), (0, 1)]), (2, [(0, 0), (0, 1)]),
               (4, [(0, 0), (1, 2), (1, 2)])])
for index, (n, edges) in enumerate(graphs):
    B = graph_matrix(n, edges)
    H = B.charpoly(X).as_expr()
    I = s.expand((s.eye(len(B.tolist())) - u * B).det()) if edges else s.Integer(1)
    require(s.cancel(X ** (2 * len(edges)) * I.subs(u, 1 / X) - H) == 0,
            f'ihara-{index}-reciprocal-identity')
    # A component-count computation detects forests, including loop cycles.
    parent = list(range(n))
    def representative(a):
        while parent[a] != a:
            a = parent[a]
        return a
    cycles = 0
    for a, b in edges:
        ra, rb = representative(a), representative(b)
        if ra == rb:
            cycles += 1
        else:
            parent[ra] = rb
    if cycles:
        require(I.subs(u, 1) == 0 and s.diff(I, u).subs(u, 1) == 0,
                f'ihara-{index}-double-one-factor')
    else:
        require(I == 1, f'ihara-{index}-forest-unit')

print(json.dumps({'status': 'PASS', 'checks': len(checks), 'graphs': len(graphs),
                  'scope': 'Independent finite structural diagnostics; universal proofs remain in the chapters.'}))
