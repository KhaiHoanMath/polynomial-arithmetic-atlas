#!/usr/bin/env python3
"""Exact finite certificates for the all-degree Pasternack theorems.

The infinite proofs are in the accompanying authored chapter.  This verifier
checks its identities at small degrees and exhausts the finite prime bridge.
Only the Python standard library is required.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import comb, gcd, isqrt


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += c
    return trim(out)


def scale(a, c):
    return trim([c * x for x in a])


def multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            out[i + j] += c * d
    return trim(out)


def evaluate(a, x):
    value = F(0)
    for c in reversed(a):
        value = value * x + c
    return value


def H(n, u):
    a, b = [F(1)], [F(0), F(1)]
    if n == 0:
        return a
    for j in range(1, n):
        c = F(j * j * (j * j - u * u), 4 * j * j - 1)
        a, b = b, add([F(0)] + b, scale(a, c))
    return b


def hypergeometric(n, u):
    out, term = [F(1)], [F(1)]
    for j in range(n):
        ratio = F((-n + j) * (n + 1 + j),
                  (j + 1) ** 2 * (u + 1 + j))
        term = scale(multiply(term, [F(u + 1 + 2 * j, 2), F(1, 2)]),
                     ratio)
        out = add(out, term)
    return scale(out, 1 / out[-1])


def check_identities():
    cases = 0
    for n in range(2, 19):
        eps = n % 2
        for u in range(n + 1, n + 5):
            h = H(n, u)
            assert all(h[j] == 0 for j in range(1 - eps, n, 2))
            assert h == hypergeometric(n, u)
            left = evaluate(h[eps:], u - 1)
            right = F(2 ** n, comb(2 * n, n))
            for j in range(1 + eps, n + 1):
                right *= u - j
            assert left == right
            # Ordinary Gram orthogonality, checked with exact rational sums.
            for d in range(n):
                assert sum(evaluate(h, u - 1 - 2 * k)
                           * (u - 1 - 2 * k) ** d for k in range(u)) == 0
            cases += 1
        grid = [F(1)]
        for j in range(n):
            grid = multiply(grid, [F(-(n - 1 - 2 * j)), F(1)])
        assert H(n, n) == grid
        # The constant term in even degree is a product of odd recurrence
        # coefficients.  Several rational parameters also check the sign.
        if n % 2 == 0:
            for u in (F(1, 2), F(3, 2), F(7, 3), F(19, 4)):
                expected = F(1)
                for j in range(1, n, 2):
                    expected *= F(j * j * (j * j - u * u), 4 * j * j - 1)
                assert H(n, u)[0] == expected
    q = H(6, 0)[::2]
    assert scale(q, F(77)) == [F(375), F(2303), F(1085), F(77)]
    d, c, b, a = [375, 2303, 1085, 77]
    disc = b*b*c*c - 4*a*c*c*c - 4*b*b*b*d - 27*a*a*d*d + 18*a*b*c*d
    assert disc == 2 ** 14 * 3 * 7 ** 2 * 764783
    assert disc % 3 == 0 and disc % 9 != 0
    print(f"PASS: {cases} exact normalization, line and orthogonality checks; "
          "grid identities and the cubic discriminant")


def sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p:limit+1:p] = b"\x00" * ((limit - p*p) // p + 1)
    return flags


EXCEPTIONS = [
    2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18,
    19, 20, 24, 25, 27, 28, 30, 57,
]
SMALL_CYCLES = {
    7: [2], 8: [3, 2], 10: [2], 11: [2], 12: [6, 4, 3],
    13: [5, 2], 14: [6, 3], 16: [7, 2], 17: [6, 3, 2],
    18: [7, 4, 3], 19: [8, 5], 20: [9, 2], 24: [10, 9, 3],
    25: [11, 2], 27: [12, 7], 28: [13, 2], 30: [12, 10, 7],
    57: [27, 3, 28],
}


def check_prime_bridge():
    bound = 2 ** 20
    primes = sieve(2 * bound)
    failures, count, max_k, max_n = [], 0, 0, 0
    digest = sha256()
    last_n = None
    for n in range(2, bound):
        m, eps = n // 2, n % 2
        P = n + 1 + eps
        if P >= bound:
            continue
        last_n = n
        primitive = odd = None
        for k in range(3, (m + 1) // 2):
            if not primes[P + 2 * k]:
                continue
            if primitive is None and gcd(k, m) == 1:
                primitive = k
            if odd is None and (m - k) % 2 == 0:
                odd = k
            if primitive is not None and odd is not None:
                break
        if primitive is None or odd is None:
            failures.append(n)
            continue
        for k in (primitive, odd):
            assert 3 <= k and 2 * k < m
            q = P + 2 * k
            assert primes[q] and n < q <= 2 * n
            assert (2 * n + 1 - q) // 2 == m - k
        assert gcd(primitive, m) == 1 and (m - odd) % 2 == 0
        count += 1
        if max(primitive, odd) > max_k:
            max_k, max_n = max(primitive, odd), n
        digest.update(f"{n}:{primitive},{odd}\n".encode("ascii"))
    assert last_n == bound - 2  # Include the final even degree.
    assert failures == EXCEPTIONS
    assert count == bound - 3 - len(EXCEPTIONS)
    assert sorted([2, 3, 4, 5, 6, 9] + list(SMALL_CYCLES)) == EXCEPTIONS
    for n, lengths in SMALL_CYCLES.items():
        m = n // 2
        for r in lengths:
            q = 2 * n + 1 - 2 * r
            assert primes[q] and n < q <= 2 * n
        for b in range(2, m):
            if m % b == 0:
                assert any(r > b and r % b for r in lengths), (n, b)
        assert 2 in lengths or any(primes[r] and 2 <= r <= m - 3
                                   for r in lengths)
        assert any(r % 2 == 0 for r in lengths)
    # The separate degree-four argument uses orders 3 and 4.
    assert primes[2 * 9 + 1 - 2 * 3] and primes[2 * 9 + 1 - 2 * 4]
    print(f"PASS: all {count:,} finite bridge successes; "
          f"{len(failures)} exceptions covered, last degree {last_n:,}")
    print(f"Maximum selected k: {max_k} at n={max_n}; "
          f"witness SHA-256: {digest.hexdigest()}")


if __name__ == "__main__":
    check_identities()
    check_prime_bridge()
