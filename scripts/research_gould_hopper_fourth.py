#!/usr/bin/env python3
"""Exact witnesses for the Gould--Hopper three-prime criterion.

The universal statements follow from the proof and the cited prime-interval
theorem. These checks validate the finite bridge and representative coefficient
calculations, including examples far outside the previous logarithmic region.
No numerical threshold for Baker--Harman--Pintz is asserted.
"""
from bisect import bisect_right
from math import factorial, isqrt


def sieve(bound):
    flags = bytearray(b"\x01") * (bound + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p*p:bound+1:p] = b"\x00" * ((bound-p*p)//p+1)
    return [p for p in range(2, bound+1) if flags[p]]


def factorial_valuation(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def integer_valuation(n, p):
    assert n > 0
    total = 0
    while n % p == 0:
        n //= p
        total += 1
    return total


def coefficient_profile(n, d, p):
    m = n // d
    return [factorial_valuation(n, p)
            - factorial_valuation(j, p)
            - factorial_valuation(n-d*j, p) for j in range(m, -1, -1)]


def newton_vertices(heights):
    vertices = []
    for point in enumerate(heights):
        while len(vertices) >= 2:
            a, b = vertices[-2:]
            if ((b[1]-a[1]) * (point[0]-b[0])
                    < (point[1]-b[1]) * (b[0]-a[0])):
                break
            vertices.pop()
        vertices.append(point)
    return vertices


PRIMES = sieve(1_000_100)
PRIME_SET = set(PRIMES)


def first_prime_after(n):
    return PRIMES[bisect_right(PRIMES, n)]


def witness(n, d):
    m, r = divmod(n, d)
    p, q = first_prime_after(n-2*d), first_prime_after(n-d)
    if p > n-d or q > n:
        return None
    for h in PRIMES[bisect_right(PRIMES, m//2):bisect_right(PRIMES, m-3)]:
        lower = max(n//2, (h-1)*d+r)
        s = first_prime_after(lower)
        if s <= h*d+r:
            return h, p, q, s
    return None


def check_witness(n, d, values, actual_coefficients=False):
    m, r = divmod(n, d)
    h, p, q, s = values
    assert m >= 8 and all(t in PRIME_SET for t in values)
    assert m < 2*h and h <= m-3
    assert n-2*d < p <= n-d < q <= n
    assert 2*s > n and (h-1)*d+r < s <= h*d+r
    assert all(t > max(m, d) and t*t > n for t in (p, q, s))
    expected = {p: [1]*(m-1)+[0, 0], q: [1]*m+[0],
                s: [1]*h+[0]*(m+1-h)}
    for place, profile in expected.items():
        assert coefficient_profile(n, d, place) == profile
        width = m-1 if place == p else m if place == q else h
        vertices = [(0, 1), (width, 0)]
        if width < m:
            vertices.append((m, 0))
        assert newton_vertices(profile) == vertices
    if actual_coefficients:
        coefficients = [factorial(n)//(factorial(j)*factorial(n-d*j))
                        for j in range(m, -1, -1)]
        for place, profile in expected.items():
            assert [integer_valuation(a, place) for a in coefficients] == profile


def main():
    bridge = [(8, 9, 5), (10, 13, 7), (14, 21, 11), (22, 25, 13),
              (26, 33, 17), (34, 37, 19), (38, 45, 23), (46, 50, 29)]
    checked_m = []
    for low, high, h in bridge:
        assert h in PRIME_SET
        for m in range(low, high+1):
            assert m < 2*h and h <= m-3
            checked_m.append(m)
    assert checked_m == list(range(8, 51))
    print("PASS: all 43 folded degrees in the finite Nagura bridge")

    pairs = exact_pairs = 0
    for m in range(8, 51):
        for d in range(2, 31):
            for r in sorted({0, d//2, d-1}):
                n = m*d+r
                values = witness(n, d)
                if values is not None:
                    actual = n <= 250
                    check_witness(n, d, values, actual)
                    pairs += 1
                    exact_pairs += actual
    print(f"PASS: {pairs} prime-witness pairs, including {exact_pairs} "
          "direct factorial-coefficient comparisons")

    examples = [(1000, 10, (53, 983, 991, 521)),
                (100000, 40, (1259, 99923, 99961, 50321)),
                (1000000, 100, (5003, 999809, 999907, 500209)),
                (1000003, 100, (5003, 999809, 999907, 500209))]
    for n, d, values in examples:
        check_witness(n, d, values)
    print("PASS: all four displayed large-degree certificates")


if __name__ == "__main__":
    main()
