#!/usr/bin/env python3
"""Independent exact checks of the P_6 residual and cubic trace identity.

These are diagnostics of the manuscript's formulas. They do not replace the
written all-degree arguments. Only Python integer arithmetic is used.
Polynomials are coefficient lists in increasing degree order.
"""
from __future__ import annotations

from functools import cache
import json
from math import gcd


def trim(a: list[int]) -> list[int]:
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a: list[int], b: list[int]) -> list[int]:
    c = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        c[i] += value
    for i, value in enumerate(b):
        c[i] += value
    return trim(c)


def scale(a: list[int], n: int) -> list[int]:
    return trim([n * value for value in a])


def mul(a: list[int], b: list[int]) -> list[int]:
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


def power(a: list[int], n: int) -> list[int]:
    result = [1]
    for _ in range(n):
        result = mul(result, a)
    return result


def compose_power(a: list[int], n: int) -> list[int]:
    c = [0] * ((len(a) - 1) * n + 1)
    for i, value in enumerate(a):
        c[i * n] = value
    return trim(c)


def divmod_monic(a: list[int], b: list[int]) -> tuple[list[int], list[int]]:
    if not b or b[-1] != 1:
        raise ValueError("Division requires a monic divisor")
    remainder = list(a)
    quotient = [0] * max(1, len(a) - len(b) + 1)
    while remainder != [0] and len(remainder) >= len(b):
        shift = len(remainder) - len(b)
        value = remainder[-1]
        quotient[shift] = value
        for i, coefficient in enumerate(b):
            remainder[i + shift] -= value * coefficient
        trim(remainder)
    return trim(quotient), remainder


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


@cache
def cyclotomic(n: int) -> tuple[int, ...]:
    result = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n)[:-1]:
        result, remainder = divmod_monic(result, list(cyclotomic(d)))
        if remainder != [0]:
            raise ValueError(f"Cyclotomic division was not exact at n={n}, d={d}")
    return tuple(result)


def require_equal(actual: list[int], expected: list[int], label: str) -> None:
    if actual != expected:
        raise ValueError(f"Identity failed: {label}")


def main() -> None:
    residual = [-3, -2, 0, 1, 1]
    phi6 = [1, -1, 1]
    p6_minus_3 = [-3, 1, -1, -1, 0, 0, 1]
    require_equal(mul(phi6, residual), p6_minus_3, "P_6 - 3")

    # A reducible quartic over F_2 has a linear factor or the unique monic
    # irreducible quadratic. Integer division followed by reduction mod 2
    # checks all three possibilities exactly.
    for divisor in ([0, 1], [1, 1], [1, 1, 1]):
        _, remainder = divmod_monic(residual, list(divisor))
        if all(coefficient % 2 == 0 for coefficient in remainder):
            raise ValueError(f"Unexpected factor modulo 2: {divisor}")

    # Root orders prove this identity for every d. The following finite
    # range independently catches transcription errors in its divisor rule.
    for d in range(1, 61):
        product = [1]
        for t in divisors(d):
            if gcd(6, d // t) == 1:
                product = mul(product, list(cyclotomic(6 * t)))
        require_equal(product, compose_power(phi6, d), f"Phi_6(X^{d})")
        require_equal(mul(product, compose_power(residual, d)),
                      compose_power(p6_minus_3, d), f"full P_6(X^{d}) - 3")

    # In the cubic cube obstruction, t=3z, s=3z^2-1, v=-3z. The trace
    # condition is zero, while the pair-product sum exceeds -1 for z != 0.
    t = [0, 3]
    s = [-1, 0, 3]
    v = [0, -3]
    trace = add(add(power(t, 3), scale(mul(t, s), -3)), scale(v, 3))
    require_equal(trace, [0], "cubic trace")
    pairs = add(add(power(s, 3), scale(mul(mul(t, s), v), -3)), scale(power(v, 2), 3))
    require_equal(pairs, [-1, 0, 9, 0, 54, 0, 27], "cubic pair-product sum")
    print(json.dumps({
        "status": "all independent boundary identities passed",
        "p6_factorization": 1,
        "quartic_mod_2_irreducibility": 1,
        "cyclotomic_composition_identities": 60,
        "full_p6_composition_identities": 60,
        "cubic_symbolic_trace_identities": 2,
        "total": 124,
        "role": "diagnostics; the arbitrary-d statements have written proofs",
    }, indent=2))


if __name__ == "__main__":
    main()
