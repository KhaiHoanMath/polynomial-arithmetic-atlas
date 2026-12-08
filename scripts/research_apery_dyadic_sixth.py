#!/usr/bin/env python3
"""Exact finite inputs and consistency checks for the dyadic Apéry proof.

Standard library only. Infinite scope follows from the written identities.
"""

from math import comb


def trim(a):
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def add(a, b, scale=1):
    c = a[:] + [0] * max(0, len(b) - len(a))
    for i, value in enumerate(b):
        c[i] += scale * value
    return trim(c)


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i + j] += x * y
    return trim(c)


def monic_division(a, b):
    assert b[-1] == 1
    if len(a) < len(b):
        return [0], a[:]
    r = a[:]
    q = [0] * (len(a) - len(b) + 1)
    support = [(j, c) for j, c in enumerate(b) if c]
    for k in range(len(q) - 1, -1, -1):
        q[k] = r[k + len(b) - 1]
        if q[k]:
            for j, c in support:
                r[k + j] -= q[k] * c
    assert not any(r[len(b) - 1 :])
    return trim(q), trim(r[: len(b) - 1])


def valuation2(a):
    assert a
    a = abs(a)
    return (a & -a).bit_length() - 1


def weight_numerator(a, degree):
    terms = [(degree * valuation2(c) + i, i) for i, c in enumerate(a) if c]
    assert all(i < degree for _, i in terms)
    assert len({w for w, _ in terms}) == len(terms)
    return min(terms)


def reciprocal(n):
    return [comb(n, n - i) ** 2 * comb(2 * n - i, n - i) ** 2
            for i in range(n + 1)]


def phi_for(n):
    small = {2: [2, 1], 4: [2, 0, 1], 8: [2, 4, 4, 0, 1]}
    if n in small:
        return small[n]
    d = n // 2
    m = d // 8
    assert n >= 16 and m & (m - 1) == 0
    phi = [0] * (d + 1)
    for exponent, coefficient in {8: 1, 7: 4, 6: 32, 4: 12,
                                 2: 36, 1: 8, 0: 58}.items():
        phi[exponent * m] += coefficient
    j = 0
    while 3 * 2 ** j < 2 * m:
        phi[2 * m - 3 * 2 ** j] += 8
        j += 1
    return phi


def main():
    counts = {}

    # The only fixed polynomial division identity used by the proof.
    s = [0] * 17
    for i, c in {16: 1, 14: 64, 12: 16, 10: 64, 8: 36,
                 6: 64, 4: 16, 2: 64, 0: 36}.items():
        s[i] = c
    phi0 = [58, 8, 36, 0, 12, 0, 32, 4, 1]
    c = [0, 16, 56, 32, 120, 64, 16, 120]
    b = [0, 64, 0, 0, 0, 64, 64]
    error = add(add(add(s, mul(phi0, phi0), -1), mul(c, phi0), -1), b, -1)
    assert all(x % 128 == 0 for x in error)
    counts["fixed degree-16 identity"] = 1

    # Verify the telescoping identity with exact integer polynomials mod 2.
    for k in range(12):
        m = 2 ** k
        r = [0] * (2 * m)
        for j in range(k):
            r[2 * m - 3 * 2 ** j] = 1
        lhs = add(mul(r, r), [0] * (2 * m) + r)
        rhs = [0] * (4 * m - 2)
        rhs[4 * m - 3] += 1
        rhs[m] += 1
        delta = add(lhs, rhs, -1)
        assert all(x % 2 == 0 for x in delta)
    counts["telescoping identities"] = 12

    # Reconstruct all coefficients independently from factorial binomials.
    coefficient_checks = 0
    for e in range(1, 11):
        n = 2 ** e
        p = reciprocal(n)
        assert p[-1] == 1 and valuation2(p[0]) == 2
        for i in range(1, n):
            assert valuation2(p[i]) == 2 * (e - valuation2(i))
        if n >= 8:
            template = [0] * (n + 1)
            if n == 8:
                template = [36, 64, 16, 64, 36, 64, 16, 64, 1]
            else:
                for i, value in enumerate(s):
                    if value:
                        template[i * (n // 16)] = value
            assert all((x - y) % 128 == 0 for x, y in zip(p, template))
            coefficient_checks += n + 1
        phi = phi_for(n)
        assert phi[-1] == 1 and valuation2(phi[0]) == 1
        assert all(x % 2 == 0 for x in phi[:-1])
        q, b_actual = monic_division(p, phi)
        a_actual = add(q, phi, -1)
        assert add(add(mul(phi, phi), mul(a_actual, phi)), b_actual) == p
        d = n // 2
        wa, ia = weight_numerator(a_actual, d)
        wb, ib = weight_numerator(b_actual, d)
        assert wb < 2 * wa and wb % 2 == 1
        if n >= 16:
            assert wa == 13 * d // 4 and ia == d // 4
            assert wb == 13 * d // 2 - 3 and ib == d // 2 - 3
        else:
            assert (wa, wb) == {2: (5, 5), 4: (9, 9), 8: (13, 23)}[n]
    counts["modulo-128 coefficient checks"] = coefficient_checks
    counts["exact valuation certificates, degrees 2 through 1024"] = 10
    print("PASS: all dyadic Apéry irreducibility checks")
    for name, value in counts.items():
        print(f"{value:7d}  {name}")


if __name__ == "__main__":
    main()
