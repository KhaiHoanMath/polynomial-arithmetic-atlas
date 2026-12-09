#!/usr/bin/env python3
"""Exact checks for the hook-Schur witness construction.

Direct hook-tableau enumeration is independent of the flow criterion.  Small
partitions test support, the exact cut formula, every straightening invariant,
and positivity of both factors of the returned witness.  The checks validate
the exposition and examples; they do not replace the proof for arbitrary size.
Only the Python standard library is needed.
"""

# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.

from collections import Counter, deque
from functools import lru_cache
from itertools import product


def partitions(total, largest=None):
    if total == 0:
        yield ()
        return
    for first in range(min(total, total if largest is None else largest), 0, -1):
        for rest in partitions(total - first, first):
            yield (first,) + rest


def compositions(total, length):
    if length == 0:
        if total == 0:
            yield ()
        return
    for first in range(total + 1):
        for rest in compositions(total - first, length - 1):
            yield (first,) + rest


def conjugate(shape):
    return tuple(sum(row >= j for row in shape) for j in range(1, max(shape, default=0) + 1))


@lru_cache(maxsize=None)
def tableaux(outer, inner, k, ell):
    """Enumerate hook tableaux of a (possibly skew) shape, with multiplicities.

    The alphabet is x_1 < ... < x_k < y_1 < ... < y_ell.  Rows and
    columns weakly increase; x entries cannot repeat in a column and y
    entries cannot repeat in a row.  With ell=0 these are ordinary SSYT.
    No dominance or mixed-inequality test is used here.
    """
    cells = [
        (i, j)
        for i, width in enumerate(outer)
        for j in range(inner[i] if i < len(inner) else 0, width)
    ]
    filled = {}
    content = [0] * (k + ell)
    answer = Counter()

    def visit(position):
        if position == len(cells):
            answer[tuple(content)] += 1
            return
        i, j = cells[position]
        left = filled.get((i, j - 1), -1)
        above = filled.get((i - 1, j), -1)
        for entry in range(max(0, left, above), k + ell):
            if entry == left and entry >= k:
                continue
            if entry == above and entry < k:
                continue
            filled[i, j] = entry
            content[entry] += 1
            visit(position + 1)
            content[entry] -= 1
        filled.pop((i, j), None)

    visit(0)
    return answer


def parameters(shape, a, b):
    a, b = tuple(sorted(a, reverse=True)), tuple(sorted(b, reverse=True))
    m = max(len(a), len(shape))
    lam = shape + (0,) * (m - len(shape))
    ap = tuple(sum(a[:p]) for p in range(len(a) + 1))
    bq = tuple(sum(b[:q]) for q in range(len(b) + 1))
    upper = tuple(sum(lam[:p]) - ap[p] for p in range(len(a) + 1))
    return lam, a, b, ap, bq, upper


def mixed_holds(shape, a, b):
    lam, a, b, ap, bq, _ = parameters(shape, a, b)
    return sum(a) + sum(b) == sum(lam) and all(
        ap[p] + bq[q] <= sum(lam[:p]) + sum(min(row, q) for row in lam[p:])
        for p in range(len(a) + 1)
        for q in range(len(b) + 1)
    )


class Network:
    """Integral Edmonds-Karp flow, using exact integer residual capacities."""

    def __init__(self):
        self.adjacency = {}
        self.residual = {}
        self.arcs = {}

    def add(self, start, end, capacity):
        assert capacity >= 0
        assert (start, end) not in self.residual
        self.adjacency.setdefault(start, []).append(end)
        self.adjacency.setdefault(end, []).append(start)
        self.residual[start, end] = capacity
        self.residual[end, start] = 0
        self.arcs[start, end] = capacity

    def cut_capacity(self, source_side):
        return sum(
            capacity for (start, end), capacity in self.arcs.items()
            if start in source_side and end not in source_side
        )

    def maximum_flow(self, source, sink):
        value = 0
        while True:
            parent = {source: None}
            queue = deque([source])
            while queue and sink not in parent:
                start = queue.popleft()
                for end in self.adjacency.get(start, []):
                    if end not in parent and self.residual[start, end] > 0:
                        parent[end] = start
                        queue.append(end)
            if sink not in parent:
                assert self.cut_capacity(set(parent)) == value
                return value
            path = []
            end = sink
            while end != source:
                start = parent[end]
                path.append((start, end))
                end = start
            amount = min(self.residual[edge] for edge in path)
            for start, end in path:
                self.residual[start, end] -= amount
                self.residual[end, start] += amount
            value += amount


def flow_matrix(shape, a, b):
    """Check the exact cut formula and return a full-flow matrix, if any."""
    lam, a, b, ap, bq, upper = parameters(shape, a, b)
    assert sum(a) + sum(b) == sum(lam)
    assert min(upper) >= 0
    k, ell, m = len(a), len(b), len(lam)
    source, sink = ("s", 0), ("t", 0)
    labels = [("y", j) for j in range(ell)]
    rows = [("r", i) for i in range(m)]
    prefix = [("v", i) for i in range(k)]
    network = Network()
    for j, label in enumerate(labels):
        network.add(source, label, b[j])
        for row in rows:
            network.add(label, row, 1)
    for i, row in enumerate(rows):
        network.add(row, prefix[i] if i < k else sink, lam[i])
    for i, node in enumerate(prefix):
        network.add(node, prefix[i + 1] if i + 1 < k else sink, upper[i + 1])

    candidate_cuts = []
    for p in range(k + 1):
        for q in range(ell + 1):
            expected = sum(b) - bq[q] + upper[p] + sum(min(row, q) for row in lam[p:])
            source_side = {source, *labels[:q], *prefix[:p], *rows[:p]}
            source_side.update(rows[i] for i in range(p, m) if lam[i] <= q)
            assert network.cut_capacity(source_side) == expected
            candidate_cuts.append(expected)
    value = network.maximum_flow(source, sink)
    assert value == min(candidate_cuts)
    assert (value == sum(b)) == mixed_holds(shape, a, b)
    if value != sum(b):
        return None
    return [
        [1 - network.residual[labels[j], rows[i]] for j in range(ell)]
        for i in range(m)
    ]


def check_matrix(matrix, lam, a, b, upper):
    k, ell = len(a), len(b)
    assert len(matrix) == len(lam)
    assert all(len(row) == ell and all(value in (0, 1) for value in row) for row in matrix)
    assert tuple(sum(row[j] for row in matrix) for j in range(ell)) == b
    d = tuple(sum(row) for row in matrix)
    assert all(d[i] <= lam[i] for i in range(len(lam)))
    assert all(sum(d[:p]) <= upper[p] for p in range(k + 1))
    assert d[k:] == lam[k:]
    assert sum(lam) - sum(d) == sum(a)
    return d


def straighten(shape, a, b, initial):
    lam, a, b, _, _, upper = parameters(shape, a, b)
    matrix = [list(row) for row in initial]
    d = check_matrix(matrix, lam, a, b, upper)
    initial_potential = sum((i + 1) * d[i] for i in range(len(a)))
    moves = 0
    while True:
        complement = tuple(lam[i] - d[i] for i in range(len(lam)))
        ascent = next((i for i in range(len(lam) - 1) if complement[i] < complement[i + 1]), None)
        if ascent is None:
            return tuple(part for part in complement if part), matrix, moves
        i = ascent
        assert i + 1 < len(a)
        assert d[i] > d[i + 1]
        j = next(j for j in range(len(b)) if matrix[i][j] == 1 and matrix[i + 1][j] == 0)
        matrix[i][j], matrix[i + 1][j] = 0, 1
        new_d = check_matrix(matrix, lam, a, b, upper)
        for p in range(len(lam) + 1):
            assert sum(new_d[:p]) == sum(d[:p]) - (p == i + 1)
        moves += 1
        potential = sum((row + 1) * new_d[row] for row in range(len(a)))
        assert potential == initial_potential + moves
        assert potential <= len(a) * sum(b)
        d = new_d


def check_witness(shape, a, b, mu):
    assert tuple(sorted(mu, reverse=True)) == mu
    assert len(mu) <= len(a)
    assert all(mu[i] <= shape[i] for i in range(len(mu)))
    assert tableaux(mu, (), len(a), 0)[tuple(a)] > 0
    assert tableaux(conjugate(shape), conjugate(mu), len(b), 0)[tuple(b)] > 0


def check_small_support():
    shapes = vectors = networks = witnesses = moves = 0
    for total in range(6):
        for shape in partitions(total):
            for k in range(3):
                for ell in range(3):
                    shapes += 1
                    support = tableaux(shape, (), k, ell)
                    predicted = set()
                    for content in compositions(total, k + ell):
                        vectors += 1
                        a, b = content[:k], content[k:]
                        feasible = mixed_holds(shape, a, b)
                        assert feasible == (support[content] > 0), (shape, a, b)
                        if feasible:
                            predicted.add(content)
                        _, _, _, _, _, upper = parameters(shape, a, b)
                        if min(upper) < 0:
                            assert not feasible
                            continue
                        networks += 1
                        matrix = flow_matrix(shape, a, b)
                        if matrix is not None:
                            mu, _, count = straighten(shape, a, b, matrix)
                            check_witness(shape, a, b, mu)
                            witnesses += 1
                            moves += count
                    assert set(support) == predicted
    return shapes, vectors, networks, witnesses, moves


def check_examples():
    # The exposition deliberately starts from a non-partition complement.
    shape, a, b = (2, 2, 2), (1, 1, 1), (2, 1)
    mu, matrix, moves = straighten(shape, a, b, [[0, 0], [1, 1], [1, 0]])
    assert (mu, matrix, moves) == ((2, 1), [[0, 0], [1, 0], [1, 1]], 1)
    check_witness(shape, a, b, mu)
    assert tableaux(shape, (), len(a), len(b))[a + b] > 0

    # These pass all separate row and column inequalities, but fail mixed ones.
    for shape, a, b in [((2, 2), (2,), (2,)), ((3, 3), (3, 0), (2, 1))]:
        lam, _, _, ap, bq, _ = parameters(shape, a, b)
        assert all(ap[p] <= sum(lam[:p]) for p in range(len(a) + 1))
        assert all(bq[q] <= sum(min(row, q) for row in lam) for q in range(len(b) + 1))
        assert not mixed_holds(shape, a, b)
        assert flow_matrix(shape, a, b) is None
        assert tableaux(shape, (), len(a), len(b))[a + b] == 0

    # Pure alphabets, the empty shape, padded zero contents, and unsorted input.
    for shape, a, b in [
        ((2, 1), (2, 1), ()),
        ((2, 1), (), (2, 1)),
        ((), (), ()),
        ((), (0, 0), (0,)),
        ((3, 2, 1), (0, 2, 1), (1, 2)),
    ]:
        assert mixed_holds(shape, a, b)
        initial = flow_matrix(shape, a, b)
        assert initial is not None
        mu, _, _ = straighten(shape, a, b, initial)
        check_witness(shape, a, b, mu)
        assert tableaux(shape, (), len(a), len(b))[a + b] > 0
    assert not mixed_holds((1,), (), ())  # The total-degree condition matters.


def check_noncanonical_matrices():
    """Check straightening beyond the matrices selected by this max-flow order."""
    matrices = moves = longest = 0
    for shape, a, b in [
        ((2, 2, 2), (1, 1, 1), (2, 1)),
        ((3, 3, 3, 3), (2, 2, 2, 2), (2, 2)),
    ]:
        lam, a, b, _, _, upper = parameters(shape, a, b)
        m, ell = len(lam), len(b)
        for entries in product((0, 1), repeat=m * ell):
            matrix = [list(entries[i * ell:(i + 1) * ell]) for i in range(m)]
            d = [sum(row) for row in matrix]
            if tuple(sum(row[j] for row in matrix) for j in range(ell)) != b:
                continue
            if any(d[i] > lam[i] for i in range(m)):
                continue
            if any(sum(d[:p]) > upper[p] for p in range(len(a) + 1)):
                continue
            if tuple(d[len(a):]) != lam[len(a):]:
                continue
            mu, _, count = straighten(shape, a, b, matrix)
            check_witness(shape, a, b, mu)
            matrices += 1
            moves += count
            longest = max(longest, count)
    assert longest >= 2  # Exercise successive repairs at different prefixes.
    return matrices, moves


if __name__ == "__main__":
    check_examples()
    shapes, vectors, networks, witnesses, moves = check_small_support()
    matrices, extra_moves = check_noncanonical_matrices()
    print(
        "Hook-Schur construction verified: "
        f"{shapes} shape/alphabet cases, {vectors} content vectors, "
        f"{networks} exact flow/cut comparisons, {witnesses} tableau witnesses "
        f"and {matrices} additional feasible binary matrices with "
        f"{moves + extra_moves} checked straightening moves; "
        "displayed and boundary examples passed."
    )
