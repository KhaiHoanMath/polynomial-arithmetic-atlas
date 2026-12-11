#!/usr/bin/env python3
"""Exact cubic repair for the exceptional Laguerre-to-Meixner limit.

Uses the cleared finite hypergeometric expression, independently of the
Meixner recurrence used to discover the specialization. Standard library only.
"""

from fractions import Fraction
from functools import reduce
from math import comb, gcd, lcm


def rising(x, n):
    result = Fraction(1)
    for j in range(n):
        result *= x + j
    return result


def verify():
    beta = Fraction(23, 2)
    c = Fraction(3)
    n = 3
    total = [Fraction(0)] * (n + 1)
    falling = [Fraction(1)]
    for j in range(n + 1):
        coefficient = (-1) ** (n - j) * comb(n, j)
        coefficient *= rising(beta + j, n - j) * c ** (n - j)
        for i, a in enumerate(falling):
            total[i] += coefficient * a
        if j < n:
            nxt = [Fraction(0)] + falling
            for i, a in enumerate(falling):
                nxt[i] -= j * (1 - c) * a
            falling = nxt
    denominator = lcm(*(a.denominator for a in total))
    integral = [int(a * denominator) for a in total]
    content = reduce(gcd, integral)
    integral = [a // content for a in integral]
    assert integral == [-419175, 34570, -924, 8]
    prime = 7
    inverse = pow(integral[-1], -1, prime)
    reduced = [(a * inverse) % prime for a in integral]
    assert reduced == [6, 4, 0, 1]
    values = [sum(a * x ** i for i, a in enumerate(reduced)) % prime
              for x in range(prime)]
    assert values == [6, 4, 1, 3, 2, 4, 1]
    assert all(values)
    return {"meixner_cubic_specialization": 1, "verified": True,
            "factorization_routine_used": False}


if __name__ == "__main__":
    import json
    print(json.dumps(verify()))
