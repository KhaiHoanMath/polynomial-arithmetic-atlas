#!/usr/bin/env python3
"""Exact finite certificates for A_(6*5^r) and the binary width-16 lemma.

Standard library only. Uniform scope follows from the written congruences,
weighted continuity, and the binary tail bound, not from bounded testing.
"""

from fractions import Fraction
from math import comb, factorial, prod


def v2(a):
    if isinstance(a, Fraction):
        return v2(a.numerator) - v2(a.denominator) if a else 10**9
    return (abs(a) & -abs(a)).bit_length() - 1 if a else 10**9


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def monic_division(a, b):
    assert b[-1] == 1
    if len(a) < len(b):
        return [0], a[:]
    r = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for k in range(len(q) - 1, -1, -1):
        q[k] = r[k + len(b) - 1]
        for j, coefficient in enumerate(b):
            r[k + j] -= q[k] * coefficient
    assert not any(r[len(b) - 1 :])
    return trim(q), trim(r[: len(b) - 1])


def phi_expansion(p, phi):
    out = []
    while len(p) > 1:
        p, remainder = monic_division(p, phi)
        out.append(remainder)
    if p != [0]:
        out.append(p)
    return out


def weight8(a):
    assert len(a) <= 8
    terms = [(8 * v2(c) + i, i) for i, c in enumerate(a) if c]
    if not terms:
        return 10**9, -1
    assert len({w for w, _ in terms}) == len(terms)
    return min(terms)


def coefficients(n):
    return [comb(n, j)**2 * comb(n+j, j)**2 for j in range(n+1)]


def shift_one_mod(a, modulus):
    out = [0]
    for coefficient in reversed(a):
        nxt = [0] * (len(out) + 1)
        for i, value in enumerate(out):
            nxt[i] = (nxt[i] + value) % modulus
            nxt[i+1] = (nxt[i+1] + value) % modulus
        nxt[0] = (nxt[0] + coefficient) % modulus
        out = trim(nxt)
    return out


def ratio(n, i):
    """Q3 with the even denominator factors canceled, also valid for i>n."""
    h = (i + 1) // 2
    g = i // 2
    numerator = prod(n-a for a in range(i)) * prod(n-a for a in range(h, i))
    denominator = 2**h * factorial(i) * prod(2*n-2*j-1 for j in range(g))
    return Fraction(numerator, denominator)**2


def certificate(t):
    # Coefficients are listed in ascending order.
    return {
        0: ([2, 0, 4, 0, 4, 0, 0, 4, 1], (7, -16, -42)),
        1: ([6, 0, 4, 0, 0, 4, 0, 0, 1], (3, -18, -42)),
        2: ([2, 8, 4, 0, 0, 0, 0, 0, 1], (9, -16, -42)),
        3: ([6, 0, 4, 0, 4, 4, 4, 0, 1], (3, -18, -42)),
        4: ([10, 0, 4, 0, 4, 0, 0, 4, 1], (7, -16, -42)),
        5: ([6, 0, 4, 0, 0, 4, 0, 0, 1], (3, -18, -42)),
        6: ([10, 0, 4, 0, 0, 0, 0, 0, 1], (10, -16, -42)),
        7: ([6, 0, 4, 0, 4, 4, 4, 0, 1], (3, -18, -42)),
    }[t % 8]


def main():
    counts = {}
    count = 0
    for a in range(41):
        for b in range(a + 1):
            assert (comb(5*a, 5*b) - comb(a, b)) % 125 == 0
            count += 1
    counts['modulo-125 binomial checks'] = count
    for n in (6, 30):
        assert sum(coefficients(n)) % 125 == 75
    counts['constant seeds'] = 2
    assert shift_one_mod(coefficients(6), 25) == [0, 15, 5, 10, 10, 15, 1]
    counts['exact shifted seed'] = 1

    for r in range(4):
        m = 5**r
        shifted = shift_one_mod(coefficients(6*m), 125)
        assert shifted[0] % 125 == 75
        assert all(c % 25 == 0 for c in shifted[1:m])
        assert shifted[m] % 25 == 15
        assert all(c % 5 == 0 for c in shifted[:-1])
        assert shifted[-1] % 5 == 1
    counts['five-adic polygons, degrees 6 through 750'] = 4

    bases = []
    for i in range(102):
        h = (i + 1) // 2
        a = sum(min(v2(22-j), 5) for j in range(i))
        a += sum(min(v2(22-j), 5) for j in range(h, i))
        b = 2*a - 2*h - 2*v2(factorial(i))
        bases.append(b)
        assert 8*b+i >= -26
    counts['weighted continuity inequalities'] = 102

    higher_checks = 0
    for t in range(16):
        n = 22+32*t
        phi, expected = certificate(t)
        assert phi[-1] == 1 and v2(phi[0]) == 1
        assert all(v2(c)+Fraction(i, 8) > 1
                   for i, c in enumerate(phi[:-1]) if c and i)
        p = coefficients(n)[::-1]
        normalization = 8*v2(p[0])
        assert normalization == 16*n.bit_count()
        expansion = phi_expansion(p, phi)
        weighted = [weight8(h) for h in expansion]
        weights = [v-normalization for v, _ in weighted]
        assert tuple(weights[:3]) == expected
        for j in range(3, len(weights)):
            assert weights[j]+8*j > -26
            higher_checks += 1
        w0, w1, w2 = weights[:3]
        if t % 8 == 6:
            assert w0+w2 == 2*w1
            assert (weighted[0][1]+weighted[2][1]-2*weighted[1][1]) % 8 == 0
            assert (w1-w2, w0-w2) == (26, 52)
        else:
            assert w0-w2 < 2*(w1-w2)
            assert (w0-w2) in (45, 49, 51)
    counts['complete residue-class division certificates'] = 16
    counts['strict higher-coefficient inequalities'] = higher_checks

    # Independent checks of the rational coefficient identity and continuity.
    checked = 0
    for t in (0, 1, 7, 15, 16, 31, 32, 127, 1024, 12345):
        n, n0 = 22+32*t, 22+32*(t % 16)
        for i in range(102):
            difference = ratio(n, i)-ratio(n0, i)
            assert not difference or 8*v2(difference)+i >= 14
            if n <= 54 and i <= n:
                expected = Fraction(comb(n, n-i)*comb(2*n-i, n-i), comb(2*n, n))**2
                assert ratio(n, i) == expected
            checked += 1
    counts['rational coefficient and continuity checks'] = checked
    print('PASS: all quinary Apéry completion certificates')
    for name, count in counts.items():
        print(f'{count:7d}  {name}')


if __name__ == '__main__':
    main()
