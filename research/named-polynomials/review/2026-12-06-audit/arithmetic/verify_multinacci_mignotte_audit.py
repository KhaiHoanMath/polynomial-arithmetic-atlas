"""Exact supporting checks for the multinacci/Mignotte proof audit.

The written proof establishes the all-degree assertions. This script checks
resultants, delicate 2-adic valuations, the first odd composite examples via
independent finite-field cycle certificates, and small exceptional groups.
"""

import json
from math import factorial, gcd
from pathlib import Path

import sympy as s
from flint import nmod_poly

x, a = s.symbols("x a")
OUT = Path(__file__).parent


def v2(n):
    n = abs(int(n))
    assert n != 0
    return (n & -n).bit_length() - 1


def check_discriminants():
    for d in range(2, 41):
        f = x**d - sum(x**j for j in range(d))
        numerator = 2**(d+1)*d**d - (d+1)**(d+1)
        assert numerator % (d-1)**2 == 0
        expected = (-1)**((d-1)*(d-2)//2) * (numerator // (d-1)**2)
        assert s.discriminant(f, x) == expected, d
        assert v2(expected) == (0 if d % 2 == 0 else d-1), d
    for d in (49, 63, 81, 125, 129, 243, 257, 511, 513, 1025):
        numerator = 2**(d+1)*d**d - (d+1)**(d+1)
        assert v2(numerator)-2*v2(d-1) == d-1, d
    print("Multinacci discriminant identities: degrees 2 through 40.")
    print("Additional exact dyadic checks: 49,63,81,125,129,243,257,511,513,1025.")

    for n in range(3, 13):
        f = x**n - 2*(a*x-1)**2
        expected = (-1)**((n-1)*(n-2)//2) * 2**(n-1) * (
            n**n - 8*a**n*(n-2)**(n-2))
        assert s.expand(s.discriminant(f, x)-expected) == 0, n
    print("Mignotte discriminant identity: symbolically in a, degrees 3 through 12.")


def check_odd_prime_repeated_roots():
    primes = (3, 5, 7, 11, 13, 17, 19, 23)
    total = 0
    for d in range(2, 42):
        for p in primes:
            f = nmod_poly([-1]*d+[1], p)
            repeated = f.gcd(f.derivative())
            assert repeated.degree() <= 1, (d, p, repeated)
            if repeated.degree() == 1:
                assert f.gcd(f.derivative()).gcd(f.derivative().derivative()).degree() == 0
            total += 1
    for n in range(3, 21):
        for value in range(-8, 9):
            required_coprime = n if n % 2 else n//2
            if gcd(value, required_coprime) != 1:
                continue
            coeffs = [-2, 4*value, -2*value*value] + [0]*(n-3) + [1]
            for p in primes:
                f = nmod_poly(coeffs, p)
                repeated = f.gcd(f.derivative())
                assert repeated.degree() <= 1, (n, value, p, repeated)
                if repeated.degree() == 1:
                    assert repeated.gcd(f.derivative().derivative()).degree() == 0
                total += 1
    print(f"Single-double-root criterion checked in {total} reductions at odd primes.")


def odd_composite_cycle_certificates():
    certificates = []
    for d in (9, 15, 25):
        targets = {(1, d-1): "two-transitivity", (2, d-2): "transposition"}
        found = {}
        for p in s.primerange(2, 5000):
            f = nmod_poly([-1]*d+[1], int(p))
            unit, factors = f.factor()
            if any(e != 1 for _, e in factors):
                continue
            degrees = tuple(sorted(q.degree() for q, _ in factors))
            if degrees in targets and degrees not in found:
                recovered = nmod_poly([int(unit)], int(p))
                for q, e in factors:
                    recovered *= q**e
                assert recovered == f
                found[degrees] = {
                    "degree": d, "prime": int(p), "factor_degrees": degrees,
                    "purpose": targets[degrees],
                    "factors": [[int(q[j]) for j in range(q.degree()+1)]
                                for q, _ in factors],
                }
                print(f"Multinacci degree {d}, prime {p}: factor degrees {degrees}.")
            if len(found) == 2:
                break
        assert len(found) == 2, d
        certificates.extend(found.values())
    (OUT/"multinacci-odd-composite-certificates.json").write_text(
        json.dumps(certificates, indent=2)+"\n")
    print("Together with irreducibility, each pair independently proves S_d.")


def small_mignotte_groups():
    for value, expected in ((0, 8), (1, 8), (2, 4), (3, 8), (26, 4)):
        group, _ = s.polys.numberfields.galois_group(x**4-2*(value*x-1)**2, x)
        assert group.order() == expected
        if expected == 4:
            assert group.is_cyclic
        print(f"Mignotte n=4, a={value}: exact group order {expected}.")
    for value, expected in ((0, 12), (1, 72), (3, 72)):
        group, _ = s.polys.numberfields.galois_group(x**6-2*(value*x-1)**2, x)
        assert group.order() == expected
        print(f"Mignotte n=6, a={value}: exact group order {expected}.")


def minkowski_threshold():
    # Use the elementary rational lower bound pi > 3.14.
    pi_lower = s.Rational(157, 50)
    assert (9*pi_lower/8)**2 > 2**3
    assert 16*pi_lower/25 > 2
    assert (pi_lower/4)**6 * s.Rational(12**12, factorial(12)) > 4**6
    print("Minkowski thresholds rd>2 in degree >=3 and rd>4 in degree >=12 verified.")


if __name__ == "__main__":
    check_discriminants()
    check_odd_prime_repeated_roots()
    odd_composite_cycle_certificates()
    small_mignotte_groups()
    minkowski_threshold()
    print("All multinacci/Mignotte supporting checks passed.")
