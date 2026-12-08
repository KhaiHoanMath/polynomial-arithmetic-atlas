#!/usr/bin/env python3
"""Independent exact checks for the uniform local density-one argument.

The unbounded counting theorem is proved in the Schur proof chapter, section schur-density-one.
This script checks its algebra and exact finite CRT proportions; it does
not infer a density theorem from numerical examples.
"""

from fractions import Fraction
from math import gcd, isqrt, lcm, prod

from research_schur_prime_classes_sixth import discriminant, falling


def primes(limit):
    return [
        n for n in range(2, limit + 1)
        if all(n % d for d in range(2, isqrt(n) + 1))
    ]


def predicted(n, ell):
    assert n > ell + 1 and n % 2 and gcd(n, ell - 1) == 1
    if n % ell == 1:
        eta = 1
        a = (n - 1) // ell + 1
    elif n % ell == ell - 1:
        eta = -1
        a = 1 - (n + 1) // ell
    else:
        raise ValueError("Only the two stated orientations are used.")
    a %= ell
    critical = 1 if a in (0, 1) else (1 - pow(a, n, ell)) % ell
    value = (-1) ** ((n - 1) // 2) * eta * critical % ell
    assert value != 0
    return value


def success(n, ell):
    if n % ell not in (1, ell - 1):
        return False
    return pow(predicted(n, ell), (ell - 1) // 2, ell) == ell - 1


def rho(ell):
    return Fraction(1, ell if ell % 4 == 1 else ell - 1)


def main():
    direct = 0
    for ell in primes(47)[1:]:
        for n in primes(401):
            if n <= ell + 1 or n % ell not in (1, ell - 1):
                continue
            f = falling(n, ell)
            f[0] = (f[0] - 1) % ell
            actual = discriminant(f, ell)
            assert actual == predicted(n, ell), (n, ell, actual)
            direct += 1
    conditional = 0
    for ell in primes(73)[1:]:
        base = lcm(4, ell - 1)
        for b in range(1, base):
            if gcd(b, base) != 1:
                continue
            # A complete set of lifts, all above ell+1. This tests the
            # count after every eligible smaller-prime coordinate is fixed.
            lifts = [
                b + base * (ell * ell + j) for j in range(ell * ell)
                if (b + base * j) % ell
            ]
            assert len(lifts) == ell * (ell - 1)
            hits = sum(success(n, ell) for n in lifts)
            assert Fraction(hits, len(lifts)) == rho(ell), (ell, b, hits)
            conditional += 1
    auxiliaries = (3, 5, 7)
    modulus = lcm(4, *(ell * ell for ell in auxiliaries),
                  *(ell - 1 for ell in auxiliaries))
    units = [
        n for n in range(modulus + 1, 2 * modulus)
        if gcd(n, modulus) == 1
    ]
    failures = sum(
        not any(success(n, ell) for ell in auxiliaries) for n in units
    )
    assert Fraction(failures, len(units)) == prod(
        1 - rho(ell) for ell in auxiliaries
    )
    assert (modulus, failures, len(units)) == (44100, 3360, 10080)
    print(f"PASS: {direct} exact discriminants against the uniform formula; "
          f"{conditional} exhaustive conditional CRT counts; "
          f"{failures}/{len(units)} joint failures modulo {modulus}.")


if __name__ == "__main__":
    main()
