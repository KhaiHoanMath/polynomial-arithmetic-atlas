#!/usr/bin/env python3
"""Replay the two exceptional-limit Hahn specializations without factoring.

The two Frobenius congruences displayed in report section 24 are checked
by modular polynomial arithmetic. The rational polynomials are independently
reconstructed from the monic centered Hahn recurrence.
"""

from fractions import Fraction
from functools import reduce
from math import gcd, lcm

from flint import nmod_poly


def centered_residual(r, n, cutoff):
    prev = [Fraction(1)]
    curr = [Fraction(0), Fraction(1)]
    for j in range(1, n):
        lam = Fraction(j * (j + 2 * r),
                       4 * (2 * j + 2 * r - 1) * (2 * j + 2 * r + 1))
        lam *= (cutoff + r + 1) ** 2 - (j + r) ** 2
        nxt = [Fraction(0)] + curr
        for i, value in enumerate(prev):
            nxt[i] -= lam * value
        prev, curr = curr, nxt
    if n % 2:
        assert curr[0] == 0
        curr = curr[1:]
    denominator = lcm(*(c.denominator for c in curr))
    integral = [int(c * denominator) for c in curr]
    content = reduce(gcd, integral)
    return [c // content for c in integral]


def verify():
    rows = [
        (5, 9, 9, 53,
         [954061101, 0, -917243920, 0, 216626144, 0, -17516800, 0, 441600],
         [51, 0, 39, 0, 23, 0, 31, 0, 1]),
        (10, 4, 4, 17, [364, 0, -925, 0, 225], [6, 0, 11, 0, 1]),
    ]
    for r, n, cutoff, prime, expected, reduced in rows:
        assert centered_residual(r, n, cutoff) == expected
        f = nmod_poly(expected, prime)
        f /= f.leading_coefficient()
        assert [int(c) for c in f] == reduced
        x = nmod_poly([0, 1], prime)
        half = x
        for _ in range(f.degree() // 2):
            half = half.pow_mod(prime, f)
        assert half == -x
        assert f.gcd(half - x) == 1
        whole = half
        for _ in range(f.degree() // 2):
            whole = whole.pow_mod(prime, f)
        assert whole == x
    return {"hahn_exceptional_specializations": 2, "verified": True,
            "factorization_routine_used": False}


if __name__ == "__main__":
    import json
    print(json.dumps(verify()))
