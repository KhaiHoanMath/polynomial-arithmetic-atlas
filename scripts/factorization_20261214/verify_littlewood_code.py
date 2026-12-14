#!/usr/bin/env python3
"""Independent finite checks of the Littlewood factor-reversal linear algebra.

These exact finite computations supplement, and do not replace, the
all-degree proof in the reader notes. No external packages are required.
"""
import itertools
import json
from fractions import Fraction


def deg(a):
    return a.bit_length() - 1


def mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out


def divmod2(a, b):
    q = 0
    while a and deg(a) >= deg(b):
        k = deg(a) - deg(b)
        q ^= 1 << k
        a ^= b << k
    return q, a


def gcd(a, b):
    while b:
        a, b = b, divmod2(a, b)[1]
    return a


def rev(a):
    n = deg(a)
    return sum(((a >> j) & 1) << (n - j) for j in range(n + 1))


def basis(vectors):
    pivots = {}
    for v in vectors:
        while v:
            k = deg(v)
            if k in pivots:
                v ^= pivots[k]
            else:
                pivots[k] = v
                break
    return list(pivots.values())


def orthogonal(rows, width):
    rows = list(rows)
    columns, rank = [], 0
    for col in range(width):
        candidate = next((j for j in range(rank, len(rows)) if (rows[j] >> col) & 1), None)
        if candidate is None:
            continue
        rows[rank], rows[candidate] = rows[candidate], rows[rank]
        for j in range(len(rows)):
            if j != rank and (rows[j] >> col) & 1:
                rows[j] ^= rows[rank]
        columns.append(col)
        rank += 1
    out = []
    for free in set(range(width)) - set(columns):
        v = 1 << free
        for j, pivot in enumerate(columns):
            if (rows[j] >> free) & 1:
                v |= 1 << pivot
        out.append(v)
    return out


def span(rows):
    values = [0]
    for row in basis(rows):
        values += [v ^ row for v in values]
    return values


def conv4(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] = (out[i + j] + u * v) % 4
    return out


def main():
    counts = dict(reduction_splits=0, nontrivial_zero_sets=0, projected_cosets=0,
                  exact_moment_checks=0, modulo_four_lifts=0, four_bit_hyperplanes=0)
    for n in range(2, 17):
        N, sigma = n + 1, (1 << (n + 1)) - 1
        for d in range(1, n):
            for a in range((1 << d) | 1, 1 << (d + 1), 2):
                b, remainder = divmod2(sigma, a)
                if remainder:
                    continue
                e = n - d
                counts['reduction_splits'] += 1
                bs, q = rev(b), mul(a, rev(b))
                E = [i for i in range(N) if not ((q >> i) & 1)]
                if not E:
                    continue
                counts['nontrivial_zero_sets'] += 1
                H = gcd(a, bs)
                h = deg(H)
                assert h >= 1
                assert divmod2(sigma, mul(H, rev(H)))[1] == 0
                cols = [bs << j for j in range(d)] + [a << (e - j) for j in range(e)]
                assert len(basis(cols)) == N - h
                assert all(divmod2(v, H)[1] == 0 for v in cols)
                project = lambda v: sum(((v >> i) & 1) << j for j, i in enumerate(E))
                V = basis([project(v) for v in cols])
                D = orthogonal(V, len(E))
                assert len(V) + len(D) == len(E)
                assert all((u & v).bit_count() % 2 == 0 for u in D for v in D)
                if len(E) <= 10:
                    code, unseen = span(V), set(range(1 << len(E)))
                    while unseen:
                        origin = min(unseen)
                        coset = [v ^ origin for v in code]
                        unseen.difference_update(coset)
                        counts['projected_cosets'] += 1
                        for t in [Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)]:
                            expectation = sum(t ** v.bit_count() for v in coset) / len(code)
                            assert expectation ** 2 <= ((1 + t * t) / 2) ** len(E)
                            counts['exact_moment_checks'] += 1
                if n <= 14:
                    a0 = [(a >> j) & 1 for j in range(d + 1)]
                    b0 = [(b >> j) & 1 for j in range(e + 1)]
                    observed, frequencies = set(), {}
                    for bits in range(1 << n):
                        A = [a0[j] + 2 * ((bits >> j) & 1) for j in range(d)] + [1]
                        B = [b0[j] + 2 * ((bits >> (d + j)) & 1) for j in range(e)] + [1]
                        Q = [(B[0] * v) % 4 for v in conv4(A, B[::-1])]
                        F = conv4(A, B)
                        assert Q[-1] == 1 and Q[0] == F[0]
                        z = sum((Q[i] // 2) << j for j, i in enumerate(E))
                        observed.add(z)
                        frequencies[z] = frequencies.get(z, 0) + 1
                        counts['modulo_four_lifts'] += 1
                    assert len(set(frequencies.values())) == 1
                    origin = next(iter(observed))
                    assert {v ^ origin for v in observed} == set(span(V))
    outputs = [(x ^ y, u ^ v, x ^ v, u ^ y)
               for x, u, y, v in itertools.product(range(2), repeat=4)]
    assert len(set(outputs)) == 8
    assert all(outputs.count(v) == 2 and sum(v) % 2 == 0 for v in set(outputs))
    for shift in itertools.product(range(2), repeat=4):
        for delta in [-1, 1]:
            sums = [sum(c * (1 - 2 * (v ^ s)) for c, v, s in zip([1, delta, -1, -delta], values, shift))
                    for values in outputs]
            assert max(sums.count(v) for v in set(sums)) <= 12
            counts['four_bit_hyperplanes'] += 1
    return {'status': 'passed', 'scope': 'All reduction splits 2<=n<=16; actual lifts through n=14; finite checks only', **counts}


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
