"""Finite part of the quadratic Gould–Hopper extension.

The integer calculation uses no numerical approximations or external libraries.
"""
from math import comb, gcd, isqrt


def dickson(n, z):
    u, v = 2, z
    for _ in range(n):
        u, v = v, z*v-u
    return u


def main():
    # primorial[t] is the product of primes at most t.
    primorial = [1, 1]
    for t in range(2, 1200):
        prime = all(t % j for j in range(2, isqrt(t) + 1))
        primorial.append(primorial[-1] * (t if prime else 1))
    small = {}
    square_cases = []
    count = 0
    for d in range(2, 400):
        for r in range(d):
            P = primorial[2*d+r] // primorial[d+r]
            assert P > 1
            # T = A^2/N = 2*x!*r!/(d+r)!^2.
            U, V = 2 * comb(2*d+r, d), comb(d+r, d)
            g = gcd(U, V)
            U, V = U // g, V // g
            assert U % P == 0 and gcd(U // P, P) == gcd(V, P) == 1
            if P**3 < 64*U:
                small[d, r] = U, V
            if isqrt((U-4*V)*V)**2 == (U-4*V)*V:
                square_cases.append((d,r))
            count += 1
    assert square_cases == [(3,0)]
    assert count == 79799
    assert set(small) == {(2, 0), (2, 1), (3, 0), (3, 2), (4, 1), (4, 2),
                          (4, 3), (5, 0), (5, 2), (13, 10)}
    assert {v for u, v in small.values() if v > 1} == {3, 5, 7, 11*19*23}
    totals = {u for u, v in small.values() if v == 1}
    assert totals == {12, 40, 28, 504}
    assert dickson(7, 3)+2 == 845 and dickson(5, 4)+2 == 726
    assert dickson(3, 9)+2 == 704
    assert totals.isdisjoint(dickson(p, z)+2 for p in (3, 5) for z in range(3, 9))
    print(f"Quadratic Gould-Hopper: {count} parameters, {len(small)} short-product cases, square cases {square_cases}, all passed.")


if __name__ == "__main__":
    main()
