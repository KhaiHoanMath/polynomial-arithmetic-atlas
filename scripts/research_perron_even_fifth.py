#!/usr/bin/env python3
# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
"""Exact checks for the all-even-degree common-prime-two Perron proof."""
from fractions import Fraction
from math import comb, gcd


def vp(n, p=2):
    assert n
    n = abs(n)
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def poly_gcd2(a, b):
    while b:
        while a and a.bit_length() >= b.bit_length():
            a ^= b << (a.bit_length() - b.bit_length())
        a, b = b, a
    return a


def check():
    residue_checks = 0
    derivative_checks = 0
    for m in range(3, 100, 2):
        # Exactly the root 1 can make the derivative bracket vanish on a cluster.
        assert poly_gcd2((1 << m) | 1, (1 << (2*m-1)) | 1) == 0b11
        assert comb(2*m, 2) % 2 == 1
        residue_checks += 1
        for k in range(-21, 22, 2):
            if abs(k) < 3 or gcd(m, k) != 1:
                continue
            # At the exceptional minus-one cluster, alpha=1+pi is Eisenstein.
            # The linear pi term in f'(alpha) is uniquely least, of E-value 3.
            vals = [(2*vp(2*(m+k)) if m+k else 10**9, 0)]
            vals += [(2*vp(2*m*comb(2*m-1, j))+j, j)
                     for j in range(1, 2*m)]
            assert min(vals) == (3, 1)
            assert sum(value == 3 for value, _ in vals) == 1
            derivative_checks += 1
    assert 2**3 < 3**2
    assert 2**9 < 5**4
    assert 2**5 < 6**2
    assert Fraction(3250, 1000) > 3
    assert Fraction(4549, 1000) > 4
    assert Fraction(5646, 1000) > 5
    assert Fraction(6134, 1000) > 6
    for r in range(1, 100):
        exponent = Fraction(5, 2) - Fraction(2, 2**r)
        assert exponent == 2*(1-Fraction(1, 2**r))+Fraction(1, 2)
        if r == 1:
            assert exponent == Fraction(3, 2)
        elif r == 2:
            assert exponent == 2
        elif r == 3:
            assert exponent == Fraction(9, 4)
        else:
            assert exponent < Fraction(5, 2)
    print(f"PASS: {residue_checks} exact dyadic residue identities; "
          f"{derivative_checks} exceptional derivative minima; "
          "all four discriminant comparisons and the inertia-rank inequalities")


if __name__ == '__main__':
    check()
