#!/usr/bin/env python3
"""Exact consistency checks for the uniform Apéry binary-gap argument.

Standard library only. The written factorial identities and weighted
coefficient argument, not a finite sample, give the infinite scope.
"""

from fractions import Fraction
from math import comb, factorial, prod


def v2(a):
    if isinstance(a, Fraction):
        return v2(a.numerator) - v2(a.denominator) if a else 10**9
    return (abs(a) & -abs(a)).bit_length() - 1 if a else 10**9


def phi_for(n):
    if n == 4:
        return [2, 0, 1]
    if n == 8:
        return [2, 4, 4, 0, 1]
    d, m = n // 2, n // 16
    phi = [0] * (d + 1)
    for exponent, coefficient in {8: 1, 7: 4, 6: 32, 4: 12,
                                 2: 36, 1: 8, 0: 58}.items():
        phi[exponent * m] += coefficient
    for j in range(m.bit_length() - 1):
        phi[2 * m - 3 * 2**j] += 8
    return phi


def trim(a):
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def divide(a, phi):
    d = len(phi) - 1
    if len(a) <= d:
        return [0], a[:]
    r, q = a[:], [0] * (len(a) - d)
    support = [(i, c) for i, c in enumerate(phi) if c]
    for k in range(len(q) - 1, -1, -1):
        q[k] = r[k + d]
        if q[k]:
            for i, c in support:
                r[k + i] -= q[k] * c
    assert not any(r[d:])
    return trim(q), trim(r[:d])


def expansion(a, phi):
    result = []
    while a != [0]:
        a, remainder = divide(a, phi)
        result.append(remainder)
    return result


def reciprocal(n):
    return [comb(n, n-i)**2 * comb(2*n-i, n-i)**2 for i in range(n+1)]


def ratios(n, length):
    """Independent uncanceled factorial-ratio recurrence."""
    t = Fraction(1)
    result = []
    for i in range(length):
        result.append(t*t)
        if i >= n:
            t = Fraction(0)
        else:
            t *= Fraction((n-i)**2, (i+1)*(2*n-i))
    return result


def canceled_ratio(n, i):
    h = (i+1)//2
    top = prod(n-j for j in range(i)) * prod(n-j for j in range(h, i))
    bottom = 2**h * factorial(i) * prod(2*n-2*j-1 for j in range(i//2))
    return Fraction(top, bottom)**2


def weights(hs, d, constant_valuation):
    return [min((d*(v2(a)-constant_valuation)+i
                 for i, a in enumerate(h) if a), default=10**9)
            for h in hs]


def expected_weights(q):
    d = q//2
    if q == 4:
        return [5, 5, -4]
    if q == 8:
        return [15, 5, -8]
    return [9*d//2-3, 5*d//4, -2*d]


def main():
    counts = {}
    bounds = 0
    sums = 0
    for c in (3, 4):
        for e in range(2, 13):
            q, k = 2**e, e+c
            s = [0]
            for a in range(4*q-1):
                s.append(s[-1] + min(v2(q-a), k))
            for i in range(4*q):
                expected = (i-1+(q-i).bit_count() if i <= q
                            else i+k-2-(i-q-1).bit_count())
                assert s[i] == expected
                sums += 1
            for i in range(q+1, 4*q):
                h = (i+1)//2
                b = 4*s[i]-2*s[h]-2*h-2*(i-i.bit_count())
                if i <= 2*q:
                    target = (2*e+4*c-4-2*v2(h) if i % 2 == 0
                              else 2*e+4*c-2)
                else:
                    m = h-q
                    epsilon = int(m > q//2)
                    target = (2*e+2*c-8+4*epsilon-2*v2(m)
                              if i % 2 == 0 else 2*e+2*c-6+4*epsilon)
                assert b == target
                assert q*b + 2*i > (c+1)*q
                bounds += 1
    counts['uniform factorial identities, Q=4 through4096'] = sums
    counts['exact intermediate-coefficient bounds'] = bounds

    continuity = identities = 0
    for c in (3, 4):
        for e in range(2, 8):
            q = 2**e
            base = ratios(q, 4*q)
            for t in (0, 1, 2, 7, 12345):
                n = q + 2**c*q*t
                actual = ratios(n, 4*q)
                for i, (a, b) in enumerate(zip(actual, base)):
                    delta = a-b
                    assert not delta or q*v2(delta)+2*i >= (c+1)*q
                    continuity += 1
                for i in sorted(set((*range(16), q-1, q, q+1,
                                     2*q-1, 2*q, 3*q, 4*q-1))):
                    if i < 4*q:
                        assert canceled_ratio(n, i) == actual[i]
                        identities += 1
    counts['exact rational coefficient-continuity checks'] = continuity
    counts['independent canceled coefficient identities'] = identities

    local = 0
    cases = [(q, q*(1+16*t), 5) for q in (4, 8, 16, 32, 64)
             for t in (0, 1, 2)]
    cases += [(8, 8+64*t, 4) for t in range(8)]
    for q, n, precision in cases:
        p = reciprocal(n)
        d = q//2
        phi = phi_for(q)
        assert phi[-1] == 1 and v2(phi[0]) == 1
        assert all(d*v2(a)+i > d for i, a in enumerate(phi[1:-1], 1) if a)
        hs = expansion(p, phi)
        w = weights(hs, d, v2(p[0]))
        assert w[:3] == expected_weights(q), (q, n, w[:3])
        assert all(w[j]+d*j >= precision*d for j in range(3, len(w)))
        local += 1
    counts['complete exact transferred local certificates'] = local

    predecessor = 0
    for q, modulus in ((8, 64), (16, 256), (32, 512), (64, 1024)):
        for k in range(16):
            p = q+1+modulus*k
            for r in range(8):
                n = (p-1)*p**r
                assert n % modulus == q
                assert n % q == 0 and (n//2) % q != 0
                predecessor += 1
    counts['predecessor congruence and degree-obstruction checks'] = predecessor
    print('PASS: all Apéry binary-gap consistency checks')
    for label, count in counts.items():
        print(f'{count:7d}  {label}')


if __name__ == '__main__':
    main()
