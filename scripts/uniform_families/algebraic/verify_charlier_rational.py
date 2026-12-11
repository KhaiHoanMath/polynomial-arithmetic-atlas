"""Exact, standard-library-only finite checks for rational Charlier/Laguerre.

The infinite statements follow from the written proofs.  This file independently
reconstructs the finite discriminant certificates and the subset-index tables.
"""
from itertools import combinations
from math import comb
from pathlib import Path
import json

P = 101


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b, p=P):
    c = [0] * max(len(a), len(b))
    for i, v in enumerate(a):
        c[i] = (c[i] + v) % p
    for i, v in enumerate(b):
        c[i] = (c[i] + v) % p
    return trim(c)


def scale(a, c, p=P):
    return trim([(v * c) % p for v in a])


def mul(a, b, p=P):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i + j] = (c[i + j] + u * v) % p
    return trim(c)


def divrem(a, b, p=P):
    a, b = trim(a), trim(b)
    assert b != [0]
    q = [0] * max(1, len(a) - len(b) + 1)
    while a != [0] and len(a) >= len(b):
        d = len(a) - len(b)
        c = a[-1] * pow(b[-1], -1, p) % p
        q[d] = c
        for j, v in enumerate(b):
            a[j + d] = (a[j + d] - c * v) % p
        a = trim(a)
    return trim(q), a


def xgcd(a, b, p=P):
    r0, r1 = a, b
    s0, s1 = [1], [0]
    t0, t1 = [0], [1]
    while r1 != [0]:
        q, r = divrem(r0, r1, p)
        r0, r1 = r1, r
        s0, s1 = s1, add(s0, scale(mul(q, s1, p), -1, p), p)
        t0, t1 = t1, add(t0, scale(mul(q, t1, p), -1, p), p)
    c = pow(r0[-1], -1, p)
    return scale(r0, c, p), scale(s0, c, p), scale(t0, c, p)


def determinant(matrix, p=P):
    a = [row[:] for row in matrix]
    n = len(a)
    result = 1
    for col in range(n):
        row = next((i for i in range(col, n) if a[i][col] % p), None)
        if row is None:
            return 0
        if row != col:
            a[row], a[col] = a[col], a[row]
            result = -result
        pivot = a[col][col] % p
        result = result * pivot % p
        inv = pow(pivot, -1, p)
        for i in range(col + 1, n):
            fac = a[i][col] * inv % p
            for j in range(col, n):
                a[i][j] = (a[i][j] - fac * a[col][j]) % p
    return result % p


def charlier(n, a, p=P):
    f = [0]
    fall = [1]
    for j in range(n + 1):
        f = add(f, scale(fall, comb(n, j) * pow(-a, n - j, p), p), p)
        fall = mul(fall, [-j % p, 1], p)
    assert len(f) == n + 1 and f[-1] == 1
    return f


def discriminant_value(n, a, p=P):
    f = charlier(n, a, p)
    derivative = [(j * f[j]) % p for j in range(1, len(f))]
    fd, dd = list(reversed(f)), list(reversed(derivative))
    size = 2 * n - 1
    matrix = []
    for shift in range(n - 1):
        matrix.append([0] * shift + fd + [0] * (size - shift - len(fd)))
    for shift in range(n):
        matrix.append([0] * shift + dd + [0] * (size - shift - len(dd)))
    return (-1 if n * (n - 1) // 2 % 2 else 1) * determinant(matrix, p) % p


def interpolate(values, p=P):
    out = [0]
    for i, value in enumerate(values):
        basis, denominator = [1], 1
        for j in range(len(values)):
            if j != i:
                basis = mul(basis, [-j % p, 1], p)
                denominator = denominator * (i - j) % p
        out = add(out, scale(basis, value * pow(denominator, -1, p), p), p)
    return out


def index_on_subsets(perm, k):
    n = len(perm)
    universe = list(combinations(range(n), k))
    seen, count = set(), 0
    for subset in universe:
        if subset in seen:
            continue
        count += 1
        current = subset
        while current not in seen:
            seen.add(current)
            current = tuple(sorted(perm[j] for j in current))
    assert len(seen) == len(universe)
    return len(universe) - count


def main():
    expected = {
        4: [43, 92, 49, 15, 32, 62, 75],
        5: [23, 92, 41, 7, 81, 5, 38, 15, 35, 87, 55],
        6: [21, 30, 12, 52, 9, 0, 42, 35, 18, 19, 7, 38, 97, 66, 25, 74],
    }
    discriminants = []
    for n, certificate in expected.items():
        degree = n * (n - 1) // 2
        values = [discriminant_value(n, a) for a in range(degree + 1)]
        actual = interpolate(values)
        assert actual == certificate
        assert len(actual) == degree + 1
        derivative = [j * actual[j] % P for j in range(1, len(actual))]
        gcd, u, v = xgcd(actual, derivative)
        assert gcd == [1]
        assert add(mul(u, actual), mul(v, derivative)) == [1]
        discriminants.append({'n': n, 'prime': P, 'coefficients_constant_first': actual,
                              'bezout_u': u, 'bezout_v': v})
    tables = []
    expected_genera = {
        (4, 1): (1, 1), (4, 2): (1, 2),
        (5, 1): (2, 2), (5, 2): (5, 8),
        (6, 1): (4, 4), (6, 2): (12, 19), (6, 3): (18, 31),
    }
    for n in range(4, 7):
        for k in range(1, n // 2 + 1):
            cycle_indices = []
            for t in range(2, n + 1):
                permutation = list(range(n))
                for i in range(t):
                    permutation[i] = (i + 1) % t
                cycle_indices.append(index_on_subsets(permutation, k))
            infinity = list(range(n))
            for i in range(0, n - 1, 2):
                infinity[i], infinity[i + 1] = i + 1, i
            infinity_index = index_on_subsets(infinity, k)
            N = comb(n, k)
            ramification_y = sum(cycle_indices) + infinity_index
            ramification_a = n * (n - 1) // 2 * comb(n - 2, k - 1) + infinity_index
            assert ramification_y % 2 == ramification_a % 2 == 0
            genera = (1 - N + ramification_y // 2, 1 - N + ramification_a // 2)
            assert genera == expected_genera[(n, k)] and min(genera) >= 1
            tables.append({'n': n, 'k': k, 'degree': N, 'single_cycle_indices': cycle_indices,
                           'infinity_index': infinity_index, 'genera_Y_A': genera})
    # The cubic in the exceptional Laguerre double cover has no repeated root.
    a, b, c, d = 3, 12, 15, 2
    cubic_discriminant = b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d
    assert cubic_discriminant == -3456
    assert 27 * d - 18 * c + 12 * b - 8 * a == -96  # 27 P(-2/3)
    result = {'status': 'PASS', 'discriminants': discriminants, 'subset_tables': tables,
              'cubic_obstruction_discriminant': cubic_discriminant,
              'finite_discriminant_count': len(discriminants), 'subset_table_rows': len(tables),
              'method': 'Modular Sylvester determinants, interpolation, Bezout identities, permutation orbit enumeration'}
    path = Path(__file__).with_name('charlier_rational_verification.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'status': 'PASS', 'discriminants': 3, 'subset_table_rows': 7,
                      'exact_cubic_obstruction': True}))


if __name__ == '__main__':
    main()
