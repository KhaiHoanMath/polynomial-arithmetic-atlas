#!/usr/bin/env python3
"""Exact checks and an integer-only implementation of the windmill group test.

With no arguments, run the checks. With n p, print the group on n roots.
The input primality check uses trial division and is intended for moderate p.
Use windmill_group(n,p) directly for an independently certified large prime p.
No external modules or files are needed.
"""

from math import comb, isqrt
import sys


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def square(a):
    return a >= 0 and isqrt(a) ** 2 == a


def discriminant(n, p):
    """Discriminant of the monic trinomial Y^n - Y^(n-1) - p."""
    m = n - 1
    return (-1) ** (m * (n + 2) // 2) * p ** (n - 2) * (p * n**n + m**m)


def windmill_group(n, p):
    """Theorem for n >= 2 and p an odd prime, assumed to be certified."""
    if n < 2 or p < 3 or p % 2 == 0:
        raise ValueError("requires n >= 2 and an odd prime p")
    m = n - 1
    if n % 8 == 2 and m % p != 0:
        alternating = square(p * n**n + m**m)
    elif n % 8 == 1 and m % p == 0:
        alternating = square(n**n + m**m // p)
    else:
        alternating = False
    return f"{'A' if alternating else 'S'}_{n}"


def determinant(a):
    """Fraction-free elimination on an integer square matrix."""
    a = [row[:] for row in a]
    size = len(a)
    scale, sign = 1, 1
    for i in range(size - 1):
        if a[i][i] == 0:
            r = next((r for r in range(i + 1, size) if a[r][i]), None)
            if r is None:
                return 0
            a[i], a[r] = a[r], a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i + 1, size):
            for k in range(i + 1, size):
                num = pivot * a[j][k] - a[j][i] * a[i][k]
                q, rest = divmod(num, scale)
                assert rest == 0
                a[j][k] = q
        scale = pivot
    return sign * a[-1][-1]


def sylvester_disc(f):
    """Exact discriminant for coefficients f in descending order."""
    n = len(f) - 1
    g = [(n - i) * f[i] for i in range(n)]
    syl = [[0] * i + f + [0] * (n - 2 - i) for i in range(n - 1)]
    syl += [[0] * i + g + [0] * (n - 1 - i) for i in range(n)]
    d, rem = divmod((-1) ** (n * (n - 1) // 2) * determinant(syl), f[0])
    assert rem == 0
    return d


def verify():
    if not __debug__:
        raise RuntimeError("run without -O, since the checks use assertions")
    p10 = 2499980317
    assert isqrt(p10) == 49999 and is_prime(p10)
    assert p10 * 10**10 + 9**9 == 4999980317**2
    assert windmill_group(10, p10) == "A_10"
    # Divisors of the two possible coefficients in degrees five and seven.
    for n, factors in [(5, [3, 7]), (7, [47, 5])]:
        for s, d in zip((-1, 1), factors):
            candidate = n**n + s * 2 * (n - 1) ** ((n - 1) // 2)
            assert 1 < d < candidate and candidate % d == 0
    p9 = 9**9 + 2 * 8**4
    assert is_prime(p9) and square(9**9 * p9 + 8**8)
    assert windmill_group(9, p9) == "S_9"
    # Algebraic checks by direct resultants. D is the trinomial discriminant.
    # The original polynomial has discriminant p^((n-1)(n-2)) D.
    for n in range(2, 16):
        for p in (3, 5, 7, 11, 13, 23, p9, p10):
            f = [1, -1] + [0] * (n - 2) + [-p]
            h = [comb(n, i) * p**i + (i == 1) for i in range(n, -1, -1)]
            D = discriminant(n, p)
            assert sylvester_disc(f) == D
            assert sylvester_disc(h) == p ** ((n - 1) * (n - 2)) * D
    # Small odd predecessors, including the coprime-factor exceptions.
    odd_primes = [p for p in range(3, 257, 2) if is_prime(p)]
    mixed = []
    for m in range(3, 35, 2):
        support = [p for p in odd_primes if m % p == 0]
        if len(support) > 1:
            mixed.append(m)
            assert all((m - p) % 8 != 0 for p in support)
        for p in support:
            assert not square((m + 1) ** (m + 1) + m**m // p)
    assert mixed == [15, 21, 33]
    for n in range(2, 258):
        for p in odd_primes + [p9, p10]:
            D = discriminant(n, p)
            assert (windmill_group(n, p)[0] == "A") == square(D)
    print("Windmill exact checks passed.")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        verify()
    elif len(sys.argv) == 3:
        n, p = map(int, sys.argv[1:])
        if n < 2 or p < 3 or not is_prime(p):
            raise SystemExit("requires n >= 2 and an odd prime p")
        print(windmill_group(n, p))
    else:
        raise SystemExit("usage: python3 check_windmill.py [n p]")
