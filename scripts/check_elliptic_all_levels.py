#!/usr/bin/env python3
"""Verify the exact finite inputs for the complete elliptic polynomial families.

This verifier uses only the Python standard library.  Polynomial coefficients
are in ascending order, with exact rational arithmetic.  The all-integer and
all-level theorem is proved in elliptic-all-levels.html; these checks do not
infer an unbounded assertion from a finite collection of examples.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = ROOT / "content/named-updates/2026-12-10-important/elliptic-all-levels-certificates.json"
COUNTS = Counter()


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def add(*polynomials):
    result = [0] * max(map(len, polynomials))
    for a in polynomials:
        for i, value in enumerate(a):
            result[i] += value
    return trim(result)


def scale(a, scalar):
    return trim([scalar * value for value in a])


def mul(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return trim(result)


def power(a, n):
    result = [1]
    while n:
        if n & 1:
            result = mul(result, a)
        a = mul(a, a)
        n //= 2
    return result


def evaluate(a, x):
    result = 0
    for coefficient in reversed(a):
        result = result * x + coefficient
    return result


def compose(a, b):
    result = [0]
    for coefficient in reversed(a):
        result = add(mul(result, b), [coefficient])
    return result


def prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def valuation(n, p):
    assert n != 0 and prime(p)
    value = 0
    while n % p == 0:
        n //= p
        value += 1
    return value


def invariants(a):
    """Universal Weierstrass formulas, here over the polynomial ring Q[t]."""
    a1, a2, a3, a4, a6 = a
    b2 = add(power(a1, 2), scale(a2, 4))
    b4 = add(mul(a1, a3), scale(a4, 2))
    b6 = add(power(a3, 2), scale(a6, 4))
    b8 = add(mul(power(a1, 2), a6), scale(mul(a2, a6), 4),
             scale(mul(mul(a1, a3), a4), -1), mul(a2, power(a3, 2)),
             scale(power(a4, 2), -1))
    c4 = add(power(b2, 2), scale(b4, -24))
    c6 = add(scale(power(b2, 3), -1), scale(mul(b2, b4), 36), scale(b6, -216))
    delta = add(scale(mul(power(b2, 2), b8), -1), scale(power(b4, 3), -8),
                scale(power(b6, 2), -27), scale(mul(mul(b2, b4), b6), 9))
    assert add(power(c4, 3), scale(power(c6, 2), -1)) == scale(delta, 1728)
    assert scale(b8, 4) == add(mul(b2, b6), scale(power(b4, 2), -1))
    return dict(b2=b2, b4=b4, b6=b6, b8=b8, c4=c4, c6=c6, delta=delta)


def check_division_polynomials(row, inv):
    b2, b4, b6, b8 = (inv[k] for k in ("b2", "b4", "b6", "b8"))
    psi3 = [b8, scale(b6, 3), scale(b4, 3), b2, [3]]
    psi2_squared = [b6, scale(b4, 2), b2, [4]]
    assert psi3 == row["psi3"], row["id"]
    assert psi2_squared == row["psi2_squared"], row["id"]
    # Monic quartic resolvent: Y^3-bY^2+(ac-4d)Y+4bd-a^2d-c^2.
    a, b, c, d = scale(b2, Fraction(1, 3)), b4, b6, scale(b8, Fraction(1, 3))
    resolvent = [add(scale(mul(b, d), 4), scale(mul(power(a, 2), d), -1),
                     scale(power(c, 2), -1)),
                 add(mul(a, c), scale(d, -4)), scale(b, -1), [1]]
    expected = [scale(add(inv["delta"], scale(power(b4, 3), -1)), Fraction(1, 27)),
                scale(power(b4, 2), Fraction(1, 3)), scale(b4, -1), [1]]
    assert resolvent == expected, row["id"]
    COUNTS["division_polynomial_and_resolvent_checks"] += 1


def point_count(a, p):
    assert prime(p)
    a1, a2, a3, a4, a6 = a
    by_x = [sum((y*y + a1*x*y + a3*y - x*x*x - a2*x*x - a4*x - a6) % p == 0
                for y in range(p)) for x in range(p)]
    return 1 + sum(by_x), by_x


def check_count_rows(row, a_polynomials, inv, parity_coverage=False):
    for witness in row["point_counts"]:
        p = witness["prime"]
        assert prime(p)
        modulus = witness.get("parameter_modulus", 1)
        residue = witness.get("parameter_residue", 0)
        assert modulus >= 1 and 0 <= residue < modulus
        # Certify the reduction is constant for EVERY parameter in this
        # residue class by the exact substitution t=residue+modulus*u.
        substitution = [residue, modulus]
        specialized = [compose(a, substitution) for a in a_polynomials]
        assert all(all(c % p == 0 for c in a[1:]) for a in specialized)
        a = [a[0] % p for a in specialized]
        assert evaluate(inv["delta"], residue) % p != 0
        actual, by_x = point_count(a, p)
        assert actual == witness["count"]
        assert by_x == witness["affine_counts_by_x"]
        COUNTS["point_counts"] += 1
    if parity_coverage:
        at2 = [w for w in row["point_counts"] if w["prime"] == 2]
        at3 = [w for w in row["point_counts"] if w["prime"] == 3]
        assert sorted((w["parameter_modulus"], w["parameter_residue"])
                      for w in at2) == [(2, 0), (2, 1)]
        assert len(at3) == 1 and at3[0].get("parameter_modulus", 1) == 1
        for witness in at2:
            assert witness["count"] % 3 != 0
            assert gcd(witness["count"], at3[0]["count"]) == 1
            assert (3 - witness["count"]) % 5 in (2, 3)
        assert (4 - at3[0]["count"]) % 5 in (2, 3)
        return
    counts = {x["prime"]: x["count"] for x in row["point_counts"]}
    # These are the divisibility obstructions when Proposition 21 applies.
    # The families' mod-5 surjectivity is proved separately below, without
    # assuming that proposition's valuation hypothesis at 5.
    for ell in (2, 3, 5):
        assert any(p != ell and count % ell for p, count in counts.items())
    # For every prime >=7, the counts at 2 and 3 already have coprime gcd.
    assert gcd(counts[2], counts[3]) == 1


def check_curves(data):
    for row in data["curves"]:
        a = [[n] for n in row["a_invariants"]]
        inv = invariants(a)
        assert inv == {key: [value] for key, value in row["invariants"].items()}
        delta, c4 = inv["delta"][0], inv["c4"][0]
        assert prime(abs(delta)) and gcd(delta, c4) == 1
        assert delta % 8 == 5 and delta % 3 != 0
        assert valuation(delta, abs(delta)) == 1
        assert c4 ** 3 == row["j_numerator"]
        check_count_rows(row, a, inv)
        check_division_polynomials(row, inv)
        COUNTS["seed_curves"] += 1


def check_families(data):
    for row in data["families"]:
        a = row["a_invariants"]
        inv = invariants(a)
        assert inv == row["invariants"], row["id"]
        delta = inv["delta"]
        assert delta[0] % 3 != 0 and all(c % 3 == 0 for c in delta[1:])
        # No bad prime divides c4: its only prime divisors are 2 or 3,
        # whereas Delta is a unit at both.
        c4 = inv["c4"]
        assert len(c4) == 1
        rest = c4[0]
        for p in (2, 3):
            while rest % p == 0:
                rest //= p
        assert abs(rest) == 1
        for residue in row["nonpower_residues"]:
            modulus, exponent = residue["modulus"], residue["exponent"]
            assert modulus == 8 or prime(modulus)
            reduced = trim([c % modulus for c in delta])
            assert reduced == [residue["value"]]
            values = {pow(x, exponent, modulus) for x in range(modulus)}
            if residue.get("allow_negative", False):
                values |= {-x % modulus for x in tuple(values)}
            assert sorted(values) == residue["power_residues"]
            assert residue["value"] not in values
            COUNTS["uniform_nonpower_residue_checks"] += 1
        assert {r["exponent"] for r in row["nonpower_residues"]} == {2}
        check_count_rows(row, a, inv, parity_coverage=True)
        check_division_polynomials(row, inv)
        # If a rational root x exists for psi2^2, z=2x is a rational
        # root of the monic integral cubic 2*psi2^2(z/2), hence an integer.
        # Its eight residues below are nonzero, for all integer parameters.
        scaled_two_division = [scale(c, Fraction(2, 2**k))
                               for k, c in enumerate(row["psi2_squared"])]
        assert scaled_two_division == row["scaled_two_division_cubic"]
        assert scaled_two_division[-1] == [1]
        assert all(all(c % 8 == 0 for c in coefficient[1:])
                   for coefficient in scaled_two_division)
        residues = [evaluate([coefficient[0] for coefficient in scaled_two_division], z) % 8
                    for z in range(8)]
        assert residues == row["scaled_two_division_residues_mod8"]
        assert 0 not in residues
        COUNTS["uniform_two_division_irreducibility_checks"] += 1
        for example in row["valuation_examples"]:
            value = evaluate(delta, example["parameter"])
            assert value == example["discriminant"]
            assert prime(example["prime"])
            assert valuation(value, example["prime"]) == example["valuation"] == 1
            if "complete_factorization" in example:
                product_value = -1 if value < 0 else 1
                squarefree = product_value
                for p, e in example["complete_factorization"]:
                    assert prime(p) and e > 0
                    product_value *= p ** e
                    if e % 2:
                        squarefree *= p
                assert product_value == value
                assert squarefree == example["signed_squarefree_part"]
            COUNTS["valuation_examples"] += 1
        COUNTS["integer_parameter_families"] += 1


def check_noncube_descents():
    """Exact identities and local obstructions in the two elementary descents."""
    variable = [0, 1]
    # 64-(4-3a)^3 = 9a(3a^2-12a+16).
    lhs = add([64], scale(power([4, -3], 3), -1))
    rhs = scale(mul(variable, [16, -12, 3]), 9)
    assert lhs == rhs
    # After a=3b, the equation becomes b Q(b)=s^2.
    q = [16, -36, 27]
    assert q == add(scale(power([-2, 3], 2), 3), [4])
    assert q[0] == 16  # gcd(b,Q(b))=gcd(b,16), hence 1 for odd b.
    obstruction = {evaluate(q, u*u) % 16 for u in range(1, 16, 2)}
    assert obstruction == {7}
    assert not obstruction.intersection({x*x % 16 for x in range(16)})
    # For B, gcd(r,27r+16)=gcd(r,16)=1 for odd r. If both are
    # signed cubes, the second would be 16 modulo 9, not a cube.
    assert gcd(27, 16) == 1
    assert all(gcd(r, 16) == 1 for r in range(1, 16, 2))
    assert {pow(x, 3, 9) for x in range(9)} == {0, 1, 8}
    assert 16 % 9 == 7
    COUNTS["noncube_descent_identity_checks"] += 2


def mmul(g, h, n):
    a, b, c, d = g
    e, f, z, w = h
    return ((a*e + b*z) % n, (a*f + b*w) % n,
            (c*e + d*z) % n, (c*f + d*w) % n)


def minv(g, n):
    a, b, c, d = g
    t = pow((a*d - b*c) % n, -1, n)
    return d*t % n, -b*t % n, -c*t % n, a*t % n


def upper(t, n):
    return 1, t % n, 0, 1


def lower(t, n):
    return 1, 0, t % n, 1


def check_mod5_frobenius_generation():
    """All relative positions of the two constant Frobenius conjugacy classes.

    Frobenius at 2 has eigenvalues (1,2) or (-1,-2), so it can be
    conjugated to diag(1,2) or its negative.  At 3 the trace is 2 or 3, with
    determinant 3.  Enumerating ALL matrices with those invariants provides
    an independent finite certificate of the written projective argument.
    """
    n = 5
    identity = (1, 0, 0, 1)
    all_gl = {g for g in product(range(n), repeat=4)
              if (g[0]*g[3] - g[1]*g[2]) % n}
    assert len(all_gl) == 480
    for trace in (2, 3):
        candidates = [g for g in all_gl if (g[0]+g[3]) % n == trace
                      and (g[0]*g[3] - g[1]*g[2]) % n == 3]
        assert len(candidates) == 20
        for b in candidates:
            bpower = identity
            projective_order = None
            for k in range(1, 7):
                bpower = mmul(bpower, b, n)
                if bpower[1] == bpower[2] == 0 and bpower[0] == bpower[3]:
                    projective_order = k
                    break
            assert projective_order == 6 and bpower == (3, 0, 0, 3)
            for a in ((1, 0, 0, 2), (4, 0, 0, 3)):
                generated = {identity}
                queue = [identity]
                for g in queue:
                    for h in (a, b):
                        gh = mmul(g, h, n)
                        if gh not in generated:
                            generated.add(gh)
                            queue.append(gh)
                assert generated == all_gl
                COUNTS["mod5_relative_frobenius_generations"] += 1


def check_matrix_lemmas(data):
    identity = (1, 0, 0, 1)
    for row in data["matrix_checks"]:
        n = row["modulus"]
        checked = 0
        for a, b, c, d in product(range(n), repeat=4):
            determinant = (a*d - b*c) % n
            if gcd(determinant, n) != 1 or gcd(c, n) != 1:
                continue
            g = a, b, c, d
            h = mmul(upper(-a * pow(c, -1, n), n), g, n)
            assert h == (0, -determinant * pow(c, -1, n) % n, c, d)
            for t in range(n):
                actual = mmul(mmul(h, upper(t, n), n), minv(h, n), n)
                expected = lower(-c*c * pow(determinant, -1, n) * t, n)
                assert actual == expected
                checked += 1
        assert checked == row["conjugation_cases"]
        COUNTS["matrix_conjugation_cases"] += checked
        generated = {identity}
        queue = [identity]
        for g in queue:
            for h in (upper(1, n), lower(1, n)):
                gh = mmul(g, h, n)
                if gh not in generated:
                    generated.add(gh)
                    queue.append(gh)
        exact = {g for g in product(range(n), repeat=4)
                 if (g[0]*g[3] - g[1]*g[2]) % n == 1}
        assert generated == exact and len(exact) == row["sl2_order"]
        for unit in range(n):
            if gcd(unit, n) != 1:
                continue
            expression = identity
            for g in (upper(unit, n), lower(-pow(unit, -1, n), n), upper(unit, n),
                      upper(-1, n), lower(1, n), upper(-1, n)):
                expression = mmul(expression, g, n)
            assert expression == (unit, 0, 0, pow(unit, -1, n))
        COUNTS["full_sl2_generation_checks"] += 1
    # Verify the support separation for all possible valuation residues.
    for v in range(72):
        if v % 2:
            supported = {(9*v*a % 8, 9*v*a % 9) for a in range(72)}
            assert supported == {(x, 0) for x in range(8)}
            COUNTS["supported_inertia_checks"] += 1
        if v % 3:
            supported = {(8*v*a % 8, 8*v*a % 9) for a in range(72)}
            assert supported == {(0, x) for x in range(9)}
            COUNTS["supported_inertia_checks"] += 1


def prime_divisors(n):
    result = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.append(n)
    return result


def exact_integer(x):
    assert x.denominator == 1
    return x.numerator


def degree_and_group_orders(n, d):
    primes = prime_divisors(n)
    jordan = Fraction(n*n)
    phi = Fraction(n)
    gl_order = Fraction(n**4)
    for p in primes:
        jordan *= 1 - Fraction(1, p*p)
        phi *= 1 - Fraction(1, p)
        gl_order *= (1 - Fraction(1, p)) * (1 - Fraction(1, p*p))
    eta = 2 if n % (2 * abs(d)) == 0 else 1
    h_order = gl_order / eta
    return dict(division_degree=3 if n == 2 else exact_integer(jordan / 2),
                modular_degree=exact_integer(jordan / phi),
                division_group_order=exact_integer(h_order / (1 if n == 2 else 2)),
                modular_group_order=exact_integer(h_order / phi),
                linear_group_order=exact_integer(gl_order), index=eta)


def check_degrees_and_orders(data):
    for row in data["degree_and_order_examples"]:
        assert degree_and_group_orders(row["level"], row["fundamental_discriminant"]) == row["expected"]
        COUNTS["degree_and_order_examples"] += 1
    for n in range(2, 101):
        degree_sum = sum(degree_and_group_orders(d, 37)["division_degree"]
                         for d in range(2, n + 1) if n % d == 0)
        expected = (n*n - 1) // 2 if n % 2 else (n*n + 2) // 2
        assert degree_sum == expected
        COUNTS["whole_division_factor_degree_checks"] += 1


def main():
    data = json.loads(CERTIFICATE.read_text())
    assert data["schema"] == "elliptic-all-levels-exact-inputs-v1"
    check_curves(data)
    check_families(data)
    check_noncube_descents()
    check_mod5_frobenius_generation()
    check_matrix_lemmas(data)
    check_degrees_and_orders(data)
    print("All elliptic all-level finite certificates passed.")
    for key, value in sorted(COUNTS.items()):
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
