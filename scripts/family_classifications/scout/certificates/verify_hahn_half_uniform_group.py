#!/usr/bin/env python3
"""Exact, standard-library replay of the uniform Hahn half-shape proof.

No supplied discriminant is accepted merely on a congruence test.  First the
tail recurrence is reconstructed symbolically over Z[n] after clearing its
denominators.  Next its discriminants are independently reconstructed by
64 exact Sylvester determinants.  The polynomial degree bound explained in
verify_tail makes these evaluations an identity proof.  Finally all four
square obstructions are checked coefficientwise, including rational content.
"""
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path
import json


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def add(a, b):
    c = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += x
    return trim(c)


def scale(a, s):
    return trim([s * x for x in a])


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


def power(a, n):
    c = [1]
    for _ in range(n):
        c = mul(c, a)
    return c


def value(a, x):
    y = 0
    for z in reversed(a):
        y = y * x + z
    return y


def substitute_affine(a, step, residue):
    c = [0] * len(a)
    for i, x in enumerate(a):
        for j in range(i + 1):
            c[j] += x * comb(i, j) * step**j * residue**(i - j)
    return trim(c)


def tail_coefficient(t, k):
    # H_k = X H_{k-1} + (num/den) H_{k-2}, after N=n-t-1.
    num = scale(mul(mul([k - t - 1, 1], [k - t + 2, 1]),
                    [k - 2*t + 2, 2]), k - 1)
    den = scale(mul([k - t, 1], [k - t + 1, 1]), 16)
    return num, den


def symbolic_tail(t):
    # A_k = D_k H_k, D_k = product_{j=2}^k den_j.
    old, current = [[1]], [[0], [1]]
    denominator, previous_den = [1], [1]
    for k in range(2, t + 1):
        num, den = tail_coefficient(t, k)
        following = [[0] for _ in range(k + 1)]
        for i, a in enumerate(current):
            following[i + 1] = add(following[i + 1], mul(den, a))
        for i, a in enumerate(old):
            following[i] = add(following[i], mul(mul(num, previous_den), a))
        old, current = current, following
        denominator = mul(denominator, den)
        previous_den = den
    return current, denominator


def numerical_tail(t, n):
    old, current = [Q(1)], [Q(0), Q(1)]
    for k in range(2, t + 1):
        # Independently evaluate the original lambda_j(T), not the certificate.
        j = n - t + k - 1
        T = Q(2*n - 2*t + 3, 2)**2
        lam = Q(j * (j + 3), 16 * (j + 1) * (j + 2)) * (
            T - Q(2*j + 3, 2)**2)
        c = [Q(0)] + current
        for i, z in enumerate(old):
            c[i] -= lam * z
        old, current = current, c
    assert all(current[i] == 0 for i in range(1, t + 1, 2))
    return current[::2]


def determinant(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    n = len(a)
    ans = Q(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            a[pivot], a[j] = a[j], a[pivot]
            ans = -ans
        d = a[j][j]
        ans *= d
        for i in range(j + 1, n):
            if a[i][j]:
                r = a[i][j] / d
                for k in range(j + 1, n):
                    a[i][k] -= r * a[j][k]
                a[i][j] = Q(0)
    return ans


def discriminant(f):
    k = len(f) - 1
    assert f[-1] == 1
    g = [i * f[i] for i in range(1, k + 1)]
    ff, gg = list(reversed(f)), list(reversed(g))
    size = 2*k - 1
    rows = []
    for i in range(k - 1):
        rows.append([Q(0)]*i + ff + [Q(0)]*(size - i - len(ff)))
    for i in range(k):
        rows.append([Q(0)]*i + gg + [Q(0)]*(size - i - len(gg)))
    return (-1)**(k*(k - 1)//2) * determinant(rows)


def verify_tail(c):
    t = c['tail']
    k = t // 2
    fn = c['F_numerator_coefficients_ascending_w']
    fd = c['F_denominator_coefficients_ascending_n']
    dn = c['discriminant_numerator_coefficients_ascending_n']
    dd = c['discriminant_denominator_coefficients_ascending_n']
    assert t in (4, 6, 8, 10) and len(fn) == k + 1
    actual, common = symbolic_tail(t)
    for j, a in enumerate(actual):
        expected = fn[j//2] if j % 2 == 0 else [0]
        assert mul(a, fd) == mul(expected, common), (t, 'recurrence', j)
    assert trim(fn[k]) == trim(fd)  # The folded polynomial is monic.
    assert len(fd) == 2 and fd[0] == fd[1] != 0
    # For coefficient of w^(k-i), numerator degree <= i+1, denominator
    # const*(n+1).  A monic degree-k discriminant has weighted degree k(k-1)
    # (coefficient i has weight i) and ordinary degree <= 2k-2.  Therefore
    # (n+1)^(2k-2)*disc has degree <= k(k-1)+(2k-2)=k^2+k-2.
    for i in range(1, k + 1):
        assert len(trim(fn[k-i])) - 1 <= i + 1
    degree_bound = k*k + k - 2
    assert len(trim(dn)) - 1 <= degree_bound
    assert dd == scale(power([1, 1], 2*k - 2), dd[0])
    assert isqrt(dd[0])**2 == dd[0]
    for n in range(t + 1, t + degree_bound + 2):
        f = numerical_tail(t, n)
        assert all(f[i] == Q(value(fn[i], n), value(fd, n))
                   for i in range(k + 1))
        assert discriminant(f) == Q(value(dn, n), value(dd, n)), (t, n)
    # A rational-square multiplier does not change the square class.
    a = c['square_multiplier_power_of_two']
    b = c['square_multiplier_power_of_n_plus_one']
    assert a % 2 == b % 2 == 0 and b == 2*k - 2
    p = c['progression']
    transformed = substitute_affine(dn, p['step'], p['residue'])
    scaled = [Q(x * 2**a, dd[0]) for x in transformed]
    assert all(x.denominator == 1 for x in scaled)
    modulus, residue = c['modulus'], c['constant_residue']
    assert int(scaled[0]) % modulus == residue
    assert all(int(x) % modulus == 0 for x in scaled[1:])
    assert residue not in {x*x % modulus for x in range(modulus)}
    # Also replay all four more informative full-numerator congruences.
    divisor, expected = {
        4: (2, [1, 2]),
        6: (2**6, [5]),
        8: (2**7, [5, 2, 4]),
        10: (2**14, [3]),
    }[t]
    assert all(x % divisor == 0 for x in transformed)
    reduced = trim([(x // divisor) % 8 for x in transformed])
    assert reduced == expected, (t, reduced, expected)
    return {'tail': t, 'folded_degree': k,
            'symbolic_recurrence_identity': True,
            'discriminant_degree_bound': degree_bound,
            'exact_sylvester_evaluations': degree_bound + 1,
            'coefficientwise_nonsquare_certificate': True}


def is_square(n):
    return n >= 0 and isqrt(n)**2 == n


def alternating_limit(n):
    r = n % 4
    if r == 0:
        return (n+3) % 3 == 0 and is_square((n+3)//3)
    if r == 1:
        return ((n+2) % 3 == 0 and is_square((n+2)//3)
                and (n+1) % 2 == 0 and is_square((n+1)//2))
    if r == 2:
        return is_square(n+2) and (n+1) % 3 == 0 and is_square((n+1)//3)
    return (n+3) % 6 == 0 and is_square((n+3)//6)


def main():
    here = Path(__file__).resolve().parent
    certificate = json.loads((here / 'hahn_half_uniform_tail_certificates.json').read_text())
    assert [x['tail'] for x in certificate['tails']] == [4, 6, 8, 10]
    results = [verify_tail(c) for c in certificate['tails']]
    assert sum(r['exact_sylvester_evaluations'] for r in results) == 64
    # Exact odd-square residue implications used to select the four tails.
    for a in range(1, 32, 2):
        assert (2*a*a - 1) % 16 == 1
        assert (3*a*a - 1) % 8 == 2
        assert (6*a*a - 3) % 16 == 3
    # n=2,3 have pair degree one.  For all n>=4 in the four progressions,
    # the least possible n is respectively 4,17,10,19, at least its tail.
    assert all(not alternating_limit(n) for n in range(4, 10))
    for residue, modulus, tail in [(0,4,4),(1,16,6),(2,8,8),(3,16,10)]:
        first = next(n for n in range(4, 4+modulus) if n % modulus == residue)
        assert first >= tail
    result = {'passed': True, 'method': 'exact rational recurrence and Sylvester determinants',
              'external_dependencies': [], 'tails': results,
              'discriminant_identity_evaluations': 64,
              'square_class_progressions': 4,
              'small_degree_boundaries_checked': True}
    output = here / 'hahn_half_uniform_group_verification.json'
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
