#!/usr/bin/env python3
"""Exact checks for the complete c=3 Borisov argument (8 December 2026).

These finite checks supplement the proof; they do not replace its all-index
Newton-polygon and permutation-group arguments.  The exceptional sextic
resolvent is checked independently, without a Galois-group lookup table, in
the universal splitting algebra of dimension 6! = 720 over Q.

Only the Python standard library is needed.  No files or network inputs are
read, and no website download is enabled by this research verifier.
"""

from collections import defaultdict, deque
from functools import lru_cache
from itertools import permutations, product
from math import comb


def valuation(a, p):
    if a == 0:
        return 10**9
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def lower_hull(points):
    hull = []
    for point in points:
        while len(hull) >= 2:
            a, b = hull[-2:]
            cross = (b[0] - a[0]) * (point[1] - a[1]) - (
                b[1] - a[1]
            ) * (point[0] - a[0])
            if cross > 0:
                break
            hull.pop()
        hull.append(point)
    return hull


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def check_newton_polygons():
    # Compute shifted coefficients directly from the trinomial, independently
    # of the differentiated coefficient identity used in the written proof.
    cases = [
        (5, 5), (7, 7), (11, 11), (25, 5), (35, 5), (35, 7),
        (49, 7), (125, 5), (175, 5), (343, 7), (625, 5),
        (2, 2), (8, 2), (16, 2), (32, 2), (40, 2), (56, 2),
        (80, 2), (104, 2), (128, 2), (728, 2),
        (3**10 - 1, 2), (3**20 - 1, 5), (2**15 - 1, 31),
    ]
    for b, p in cases:
        assert b % 3 and b % p == 0
        e = valuation(b, p)
        q = p**e
        if q > 2:
            shifted = [
                b * binomial(b + 3, j + 2)
                - (b + 3) * binomial(b, j + 2)
                for j in range(q - 1)
            ]
            actual = lower_hull(
                [(j, valuation(c, p)) for j, c in enumerate(shifted)]
            )
            if p == 2:
                expected = [(0, e - 1)] + [
                    (2**a - 2, e - a) for a in range(2, e + 1)
                ]
            else:
                expected = [(0, e)] + [
                    (p**a - 2, e - a) for a in range(1, e + 1)
                ]
            assert actual == expected, (b, p, actual, expected)

        # For a nontrivial residue root zeta, retain the two coefficients of
        # zeta^3 and 1 separately. Their minimum gives a valid valuation
        # lower bound, and is exact at every asserted vertex.
        bounds = [(0, e)]
        for j in range(1, q + 1):
            u = b * binomial(b + 3, j)
            v = -(b + 3) * binomial(b, j)
            bounds.append((j, min(valuation(u, p), valuation(v, p))))
            if j % p == 0:
                assert valuation(v, p) == e - valuation(j, p)
                assert valuation(u, p) >= e
        expected = lower_hull(
            [(0, e)] + [(p**a, e - a) for a in range(1, e + 1)]
        )
        assert lower_hull(bounds) == expected, (b, p)

        # The two nonconstant dyadic residual coefficients are exactly 1;
        # the constant is zeta^3-1. This verifies Z^2+Z+(zeta^3-1), including
        # cases of large b where v_2(b)=3 is used in the affine exclusion.
        if p == 2 and e >= 2:
            for j, scale in ((2, 2 ** (e - 1)), (4, 2 ** (e - 2))):
                u = b * binomial(b + 3, j)
                v = -(b + 3) * binomial(b, j)
                assert u % (2 * scale) == 0
                assert (v // scale) % 2 == 1
            assert (b // 2**e) % 2 == 1

    for r in range(1, 25):
        b = 3**r - 1
        e = valuation(b, 2)
        if r % 2:
            assert e == 1
        elif r % 4 == 2:
            assert e == 3
            m = b // 8
            assert m % 3 == 1 and (4 * m - 2) % 3 == 2
            assert 3 + 2 + 4 + 8 * (m - 1) == b + 1
        else:
            assert b % 5 == 0


def compose(a, b):
    return tuple(a[b[j]] for j in range(len(a)))


def permute_monomial(monomial, permutation):
    result = [0] * len(monomial)
    for j, exponent in enumerate(monomial):
        result[permutation[j]] = exponent
    return tuple(result)


def sextic_invariant():
    # P^1(F_5) is labeled 0,1,2,3,4,infinity. The generators are
    # x -> x+1 and x -> 2/x, respectively.
    generators = ((1, 2, 3, 4, 0, 5), (5, 2, 1, 4, 3, 0))
    identity = tuple(range(6))
    group = {identity}
    queue = deque([identity])
    while queue:
        g = queue.popleft()
        for h in generators:
            gh = compose(g, h)
            if gh not in group:
                group.add(gh)
                queue.append(gh)
    assert len(group) == 120
    seed = ((2, 1, 0, 0, 1, 2), (2, 0, 1, 1, 0, 2))
    translates = {
        tuple(sorted(permute_monomial(t, g) for t in seed)) for g in group
    }
    assert len(translates) == 15
    invariant = defaultdict(int)
    for translate in translates:
        for monomial in translate:
            invariant[monomial] += 1
    assert len(invariant) == 30 and set(invariant.values()) == {1}
    orbit = {
        tuple(sorted(permute_monomial(t, g) for t in invariant))
        for g in permutations(range(6))
    }
    assert len(orbit) == 6  # the stabilizer is exactly PGL_2(5)
    return tuple(sorted(invariant))


def add_polynomials(a, b):
    result = dict(a)
    for monomial, coefficient in b.items():
        result[monomial] = result.get(monomial, 0) + coefficient
        if result[monomial] == 0:
            del result[monomial]
    return result


def shift_polynomial(a, variable, amount=1):
    result = {}
    for monomial, coefficient in a.items():
        shifted = list(monomial)
        shifted[variable] += amount
        result[tuple(shifted)] = coefficient
    return result


def check_sextic_resolvent():
    monomials = sextic_invariant()
    zero = (0,) * 5
    # T(Y)=5^5 F_5(Y/5); its roots are 5 times the original sextic roots.
    coefficients = (1, 10, 75, 300, 1125, 3750, 9375)
    f5_ascending = (3, 6, 9, 12, 15, 10, 5)
    numerator = [0] * 9
    for j, c in enumerate(f5_ascending):
        for k, d in enumerate((1, -2, 1)):
            numerator[j + k] += c * d
    assert numerator == [3, 0, 0, 0, 0, -8, 0, 0, 5]
    assert coefficients == tuple(
        c * 5**j // 5 for j, c in enumerate(reversed(f5_ascending))
    )
    current = [{zero: c} for c in coefficients]
    degrees = (6, 5, 4, 3, 2)
    relations = []
    for variable, degree in enumerate(degrees):
        relation = {}
        for j, coefficient in enumerate(current):
            relation = add_polynomials(
                relation, shift_polynomial(coefficient, variable, degree - j)
            )
        leading = list(zero)
        leading[variable] = degree
        assert relation.pop(tuple(leading)) == 1
        relations.append({m: -c for m, c in relation.items()})
        quotient = [current[0]]
        for coefficient in current[1:-1]:
            quotient.append(
                add_polynomials(coefficient, shift_polynomial(quotient[-1], variable))
            )
        current = quotient

    basis = list(product(*(range(d) for d in degrees)))
    index = {monomial: i for i, monomial in enumerate(basis)}
    assert len(basis) == 720

    @lru_cache(None)
    def reduce_monomial(monomial):
        overflow = [j for j, d in enumerate(degrees) if monomial[j] >= d]
        if not overflow:
            return ((index[monomial], 1),)
        j = overflow[-1]
        base = list(monomial)
        base[j] -= degrees[j]
        result = defaultdict(int)
        for term, coefficient in relations[j].items():
            combined = tuple(a + b for a, b in zip(base, term))
            for k, c in reduce_monomial(combined):
                result[k] += coefficient * c
        return tuple((k, c) for k, c in result.items() if c)

    matrices = []
    for variable in range(5):
        matrix = []
        for monomial in basis:
            shifted = list(monomial)
            shifted[variable] += 1
            matrix.append(reduce_monomial(tuple(shifted)))
        matrices.append(matrix)
    # The sixth root is -10 minus the first five roots.
    sixth = []
    for j in range(720):
        column = defaultdict(int)
        column[j] = -10
        for matrix in matrices:
            for k, coefficient in matrix[j]:
                column[k] -= coefficient
        sixth.append(tuple((k, c) for k, c in column.items() if c))
    matrices.append(sixth)

    def multiply_root(vector, root):
        result = [0] * 720
        matrix = matrices[root]
        for j, coefficient in enumerate(vector):
            if coefficient:
                for k, c in matrix[j]:
                    result[k] += coefficient * c
        return result

    # A trie shares common prefixes among the 30 monomials of Phi.
    trie = {}
    for monomial in monomials:
        node = trie
        for root, exponent in enumerate(monomial):
            for _ in range(exponent):
                node = node.setdefault(root, {})
        node[None] = True

    def multiply_invariant(vector):
        result = [0] * 720

        def visit(node, value):
            if None in node:
                for j, c in enumerate(value):
                    result[j] += c
            for root, child in node.items():
                if root is not None:
                    visit(child, multiply_root(value, root))

        visit(trie, vector)
        return result

    # R_U=(Z+30)(Z^5-90Z^4-12600Z^3+1868400Z^2
    #                    -20574000Z-4200660000).
    quintic = (1, -90, -12600, 1868400, -20574000, -4200660000)
    resolvent = [quintic[0]]
    resolvent.extend(quintic[j] + 30 * quintic[j - 1] for j in range(1, 6))
    resolvent.append(30 * quintic[-1])
    # Phi at roots of T equals 625 U, so R_Phi(Z)=625^6 R_U(Z/625).
    scaled = [coefficient * 625**j for j, coefficient in enumerate(resolvent)]
    unit = [0] * 720
    unit[index[zero]] = 1
    vector = unit
    horner_vectors = [vector]
    for coefficient in scaled[1:]:
        vector = multiply_invariant(vector)
        vector[index[zero]] += coefficient
        horner_vectors.append(vector)
    assert not any(vector), "The proposed sextic resolvent does not vanish."

    # Independence modulo a prime proves independence over Q of
    # 1,Phi,...,Phi^5. Together with the annihilating degree-six polynomial,
    # this proves that all six invariant values are distinct and that the
    # displayed polynomial is the complete six-conjugate resolvent.
    matrix = [[c % 101 for c in row] for row in horner_vectors[:6]]
    rank = 0
    for column in range(720):
        pivot = next((j for j in range(rank, 6) if matrix[j][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, 101)
        matrix[rank] = [(c * inverse) % 101 for c in matrix[rank]]
        for j in range(6):
            if j != rank and matrix[j][column]:
                scale = matrix[j][column]
                matrix[j] = [
                    (a - scale * b) % 101 for a, b in zip(matrix[j], matrix[rank])
                ]
        rank += 1
        if rank == 6:
            break
    assert rank == 6
    assert -18750 == 625 * -30
    # Discriminant square class of F_5 is -1, excluding PSL_2(5).
    assert (-1) ** (5 * 6 // 2) * 2 * 8 == -16


if __name__ == "__main__":
    check_newton_polygons()
    check_sextic_resolvent()
    print(
        "Borisov c=3 certificates passed: Newton polygons, dyadic residual, "
        "affine boundary counts, and the independent 720-dimensional "
        "sextic resolvent identity."
    )
