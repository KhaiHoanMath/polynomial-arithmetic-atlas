"""Exact discriminant checks for the prime-step and dyadic formulas.

This is a diagnostic verification of the displayed formulas, not a substitute
for their all-index proofs. Requires python-flint. All arithmetic is exact.
"""
from math import factorial
from flint import fmpz_poly

if not __debug__:
    raise RuntimeError('Run this verifier without Python optimization (-O).')


def valuation(a, p):
    assert a
    a = abs(a)
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def digit_sum(a, p):
    s = 0
    while a:
        a, r = divmod(a, p)
        s += r
    return s


def discriminant(a):
    f = fmpz_poly(a)
    m = f.degree()
    return (-1) ** (m * (m - 1) // 2) * int(f.resultant(f.derivative()))


def check_prime_steps():
    checked = 0
    for p in (2, 3, 5, 7, 11):
        for r in range(p):
            for m in range(1, 26):
                a = factorial(p * m + r)
                d = discriminant([a // factorial(p * j + r)
                                  for j in range(m + 1)])
                v = valuation(d, p)
                assert v == m * ((p * m - digit_sum(m, p)) // (p - 1) - 1), (p, r, m)
                if p != 2:
                    b = (-1) ** (m * (m + 1) // 2) * (a // (p * factorial(r))) ** m
                    w = valuation(b, p)
                    assert (v - w) % 2 == 0
                    unit_ratio = ((d // p ** v) * pow(b // p ** w, -1, p)) % p
                    assert pow(unit_ratio, (p - 1) // 2, p) == 1, (p, r, m)
                checked += 1
    print(f"Prime-step valuation and odd-prime square-class checks: {checked} exact cases.")


def check_dyadic():
    checked = 0
    for m in range(1, 101):
        for delta in (0, 1):
            a = factorial(2 * m + delta)
            d = discriminant([a // factorial(2 * j + delta)
                              for j in range(m + 1)])
            v = valuation(d, 2)
            assert v == m * (2 * m - 1 - m.bit_count()), (m, delta)
            if m % 4 == 0:
                expected = 1
            elif m % 4 == 2:
                expected = 3
            else:
                expected = (-1) ** ((m - 1) // 2) * 3 ** delta * (a // 2)
            w = valuation(expected, 2)
            assert (v - w) % 2 == 0, (m, delta)
            assert (d // 2 ** v - expected // 2 ** w) % 8 == 0, (m, delta)
            checked += 1
    print(f"Dyadic valuation and complete square-class checks: {checked} exact cases.")


if __name__ == "__main__":
    check_prime_steps()
    check_dyadic()
