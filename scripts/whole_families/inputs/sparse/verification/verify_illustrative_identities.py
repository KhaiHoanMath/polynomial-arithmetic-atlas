#!/usr/bin/env python3
"""Small exact transcription checks for the accompanying proof notes.

Uses only the Python standard library. These checks verify displayed identities,
finite exception parametrizations, and representative cyclotomic formulas. They
are not replacements for the uniform mathematical proofs in the notes.

Run from any working directory:
    python verify_illustrative_identities.py
The JSON report is written beside this script.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial, gcd
from pathlib import Path
import json


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def add(a, b):
    c = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += x
    return trim(c)


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


def evaluate(a, x):
    value = 0
    for y in reversed(a):
        value = value * x + y
    return value


def divmod_poly(a, b):
    a = trim([Fraction(x) for x in a])
    b = trim([Fraction(x) for x in b])
    assert b != [0]
    q = [Fraction(0)] * max(1, len(a) - len(b) + 1)
    while a != [0] and len(a) >= len(b):
        shift = len(a) - len(b)
        scale = a[-1] / b[-1]
        q[shift] = scale
        for j, x in enumerate(b):
            a[shift + j] -= scale * x
        a = trim(a)
    return trim(q), a


def exact_quotient(a, b):
    q, r = divmod_poly(a, b)
    assert r == [0], (a, b, r)
    assert all(x.denominator == 1 for x in q)
    result = [int(x) for x in q]
    assert mul(result, b) == trim(a)
    return result


def monic_gcd(a, b):
    a, b = trim(a), trim(b)
    while b != [0]:
        a, b = b, divmod_poly(a, b)[1]
    return [x / Fraction(a[-1]) for x in a]


def compose_power(a, u):
    result = [0] * ((len(a) - 1) * u + 1)
    for i, x in enumerate(a):
        result[i * u] = x
    return trim(result)


def derivative(a):
    return trim([i * a[i] for i in range(1, len(a))])


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(None)
def cyclotomic(n):
    a = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n:
            a = exact_quotient(a, cyclotomic(d))
    return a


def cleared_shifted_section(coefficients):
    """Return (n+1)! times sum a_j X^j/(j+1)!."""
    n = len(coefficients) - 1
    return [a * (factorial(n + 1) // factorial(j + 1))
            for j, a in enumerate(coefficients)]


def all_cubic_root_patterns(height):
    patterns = []
    for a1, a2, a3 in product(range(-height, height + 1),
                             range(-height, height + 1), (-1, 1)):
        coefficients = [1, a1, a2, a3]
        cleared = cleared_shifted_section(coefficients)
        roots = [t for t in (-2, 2) if evaluate(cleared, t) == 0]
        if not roots:
            continue
        assert len(roots) == 1
        t = roots[0]
        monic = [a3 * x for x in cleared]
        quotient = exact_quotient(monic, [-t, 1])
        discriminant = quotient[1] ** 2 - 4 * quotient[0]
        patterns.append({
            "coefficients_a0_to_a3": coefficients,
            "rational_root": t,
            "monic_quadratic_coefficients": quotient,
            "quadratic_discriminant": discriminant,
        })
    return patterns


def verify_cubics():
    ternary = all_cubic_root_patterns(1)
    height_two = all_cubic_root_patterns(2)
    assert len(ternary) == 2
    assert len(height_two) == 8
    expected_ternary = {(1, 0, -1, -1), (1, 0, -1, 1)}
    assert {tuple(x["coefficients_a0_to_a3"]) for x in ternary} == expected_ternary
    base_patterns = [(-2, 1, 1), (0, -2, 1),
                     (-2, 2, -1), (0, -1, -1)]
    expected_height_two = set()
    for a1, a2, a3 in base_patterns:
        expected_height_two.add((1, a1, a2, a3))
        expected_height_two.add((1, -a1, a2, -a3))
    assert {tuple(x["coefficients_a0_to_a3"]) for x in height_two} == expected_height_two
    assert {x["quadratic_discriminant"] for x in height_two} == {-12, 84}
    for epsilon in (-1, 1):
        lhs = cleared_shifted_section([1, 0, -1, epsilon])
        rhs = mul([2, epsilon], [12, -6 * epsilon, 1])
        assert lhs == rhs
    return {"ternary_count": 2, "ternary_patterns": ternary,
            "height_two_count": 8, "height_two_patterns": height_two}


def verify_septics():
    predicted = {}
    low_triple_counts = {}
    for s in (-1, 1):
        triples = [(b1, b2, b3) for b1, b2, b3 in product(range(-2, 3), repeat=3)
                   if 3 * b1 + 2 * b2 + b3 == -3 - s]
        low_triple_counts[str(s)] = len(triples)
        for epsilon, tau in product((-1, 1), repeat=2):
            for b1, b2, b3 in triples:
                b = [1, b1, b2, b3, 2 * s,
                     (3 * s + epsilon) // 2, -2 * epsilon, epsilon]
                a = tuple(tau ** j * x for j, x in enumerate(b))
                root = 2 * tau
                assert a not in predicted
                cleared = cleared_shifted_section(a)
                assert evaluate(cleared, root) == 0
                assert evaluate(cleared, -root) != 0
                monic = [a[-1] * x for x in cleared]
                quotient = exact_quotient(monic, [-root, 1])
                assert abs(quotient[0]) == 20160
                assert quotient[0] % 5 == 0 and quotient[0] % 25 != 0
                assert quotient[0] % 7 == 0 and quotient[0] % 49 != 0
                assert evaluate(quotient, root) != 0
                predicted[a] = {
                    "coefficients_a0_to_a7": list(a),
                    "rational_root": root,
                    "monic_sextic_coefficients": quotient,
                    "parameters": {"s": s, "epsilon": epsilon, "tau": tau},
                }
    assert low_triple_counts == {"-1": 8, "1": 7}
    assert len(predicted) == 60

    # Independent bounded enumeration of the possible +/-2 root conditions.
    # This checks 31,250 coefficient patterns; no polynomial factorizations.
    actual = set()
    weights = {t: [(factorial(8) // factorial(j + 1)) * t ** j
                   for j in range(8)] for t in (-2, 2)}
    for middle in product(range(-2, 3), repeat=6):
        for endpoint in (-1, 1):
            a = (1,) + middle + (endpoint,)
            if any(sum(a[j] * weights[t][j] for j in range(8)) == 0
                   for t in (-2, 2)):
                actual.add(a)
    assert actual == set(predicted)
    return {"count": 60, "low_triple_counts_by_s": low_triple_counts,
            "patterns": [predicted[a] for a in sorted(predicted)],
            "independent_coefficient_patterns_checked": 31250}


def newman_polynomial(a, b, n):
    assert 0 < a < b < n - a and n != 2 * b
    p = [0] * (n + 1)
    for j in (0, a, b, n - a, n):
        p[j] = 1
    return p


def newman_cyclotomic_indices(a, b, n):
    indices = []
    for h in divisors(abs(n - 2 * b)):
        left = h // gcd(h, b)
        right = h // gcd(h, b - a)
        fifth = left == 5 and ((a + b) % h == 0 or (a - 3 * b) % h == 0)
        third_fourth = {left, right} == {3, 4}
        second_sixth = {left, right} == {2, 6}
        if fifth or third_fourth or second_sixth:
            indices.append(h)
    return indices


def verify_newman():
    examples = [
        ("regular_fifth_roots", 1, 2, 9, [5]),
        ("orders_three_and_four", 1, 4, 20, [12]),
        ("orders_two_and_six", 2, 3, 12, [6]),
        ("irreducible_b6_seed", 1, 2, 6, []),
    ]
    report = []
    for label, a, b, n, expected in examples:
        p = newman_polynomial(a, b, n)
        indices = newman_cyclotomic_indices(a, b, n)
        assert indices == expected
        c = [1]
        for h in indices:
            c = mul(c, cyclotomic(h))
        assert monic_gcd(p, list(reversed(p))) == [Fraction(x) for x in c]
        quotient = exact_quotient(p, c)
        report.append({"label": label, "parameters": {"a": a, "b": b, "N": n},
                       "cyclotomic_indices": indices,
                       "cyclotomic_part_coefficients": c,
                       "residual_coefficients": quotient})
    p9 = newman_polynomial(1, 2, 9)
    q9 = [1, 0, 0, -1, 0, 1]
    assert p9 == mul(cyclotomic(5), q9)
    p9_dilated = compose_power(p9, 2)
    c_dilated = compose_power(cyclotomic(5), 2)
    assert c_dilated == mul(cyclotomic(5), cyclotomic(10))
    assert p9_dilated == mul(c_dilated, compose_power(q9, 2))
    assert monic_gcd(p9_dilated, list(reversed(p9_dilated))) == [Fraction(x) for x in c_dilated]
    return {"examples": report,
            "phi5_special_identity": "P_9(X)=Phi_5(X)*(X^5-X^3+1)",
            "dilated_phi5_identity": "Phi_5(X^2)=Phi_5(X)*Phi_10(X)",
            "dilated_identity_verified": True}


def prime_factors(n):
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def mobius(n):
    primes = prime_factors(n)
    if any(n % (p * p) == 0 for p in primes):
        return 0
    return (-1) ** len(primes)


def necklace(n):
    a = [0] * (n + 1)
    for d in divisors(n):
        a[n // d] = mobius(d)
    return trim(a)


def verify_necklace():
    report = []
    for n in (2, 6, 12, 18, 30, 60, 210):
        m = 1
        for p in prime_factors(n):
            m *= p
        u = n // m
        pn, pm = necklace(n), necklace(m)
        assert pn == compose_power(pm, u)
        right = [0] * (u - 1) + [u * a for a in compose_power(derivative(pm), u)]
        assert derivative(pn) == trim(right)
        report.append({"n": n, "radical_m": m, "u": u,
                       "derivative_identity_verified": True})
    assert derivative(necklace(6)) == [1, -2, -3, 0, 0, 6]
    signed_f = [0, 1, 1, 1, 0, 0, -1]
    signed_derivative = derivative(signed_f)
    signed_core = exact_quotient(signed_derivative, [-1, 1])
    assert evaluate(signed_f, 1) == 2
    return {"index_reductions": report,
            "P6_derivative_coefficients": derivative(necklace(6)),
            "signed_example": {"f_coefficients": signed_f,
                               "cyclotomic_factor": [-1, 1],
                               "derivative_residual_coefficients": signed_core,
                               "cyclotomic_critical_value": 2}}


def sparse_polynomial(terms):
    result = [0] * (max(terms) + 1)
    for exponent, coefficient in terms.items():
        result[exponent] = coefficient
    return trim(result)


def verify_quadrinomials():
    cases = [
        ({8: 1, 7: 1, 1: 1, 0: -1}, [-1, 0, 1, 1], [1, -1, 0, 1]),
        ({8: 1, 7: -1, 1: -1, 0: -1}, [1, 0, -1, 1], [-1, -1, 0, 1]),
        ({8: 1, 4: 1, 2: 1, 0: -1}, [-1, 0, 1, 1], [1, 0, -1, 1]),
        ({8: 1, 6: -1, 4: -1, 0: -1}, [-1, -1, 0, 1], [1, -1, 0, 1]),
    ]
    for terms, left, right in cases:
        assert sparse_polynomial(terms) == mul([1, 0, 1], mul(left, right))
    first_core = [-1, 2, -1, 1]
    second_core = [-1, 1, -2, 1]
    assert mul([1, 1], first_core) == [-1, 1, 1, 0, 1]
    assert mul([1, 1], second_core) == [-1, 0, -1, -1, 1]
    assert compose_power(first_core, 2) == mul([-1, 0, 1, 1], [1, 0, -1, 1])
    assert compose_power(second_core, 2) == mul([-1, -1, 0, 1], [1, -1, 0, 1])
    return {"Mills_exception_identities_verified": 4,
            "half_index_factorizations_verified": 2,
            "half_index_warning": "These two irreducible cubic residuals split after X -> X^2."}


def valuation(n, p):
    n = abs(n)
    assert n != 0
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def verify_all_residue_factorials():
    coefficients = [1, 0, -6, 1]
    cleared = [b * (factorial(9) // factorial(2 * j + 3))
               for j, b in enumerate(coefficients)]
    assert cleared == [60480, 0, -432, 1]
    assert cleared == mul([-12, 1], [-5040, -420, 1])
    edge_values = [valuation(factorial(9) // factorial(j + 1), 2)
                   for j in (0, 2, 4, 6, 8)]
    assert edge_values == [7, 6, 4, 3, 0]
    assert (8 * 9 * 10) % 5 == 0
    assert 5 == 3 + 1 + 1
    return {"next_shift_counterexample": {"d": 2, "r": 3, "m": 3,
                                         "b_coefficients": coefficients,
                                         "cleared_coefficients": cleared,
                                         "factors": [[-12, 1], [-5040, -420, 1]]},
            "degree_eight_even_coefficient_valuation_bounds": edge_values,
            "M10_K3_local_prime": 5}


def main():
    report = {
        "purpose": "Exact transcription checks, not substitutes for the uniform proofs.",
        "coefficient_order": "All coefficient arrays use ascending powers of X.",
        "arithmetic": "Exact Python integers and fractions; standard library only.",
        "cubics": verify_cubics(),
        "septics": verify_septics(),
        "newman": verify_newman(),
        "necklace": verify_necklace(),
        "quadrinomials": verify_quadrinomials(),
        "all_residue_factorials": verify_all_residue_factorials(),
        "status": "All exact checks passed.",
    }
    path = Path(__file__).resolve().with_name("illustrative_identity_checks.json")
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"],
                      "ternary_cubic_exceptions": report["cubics"]["ternary_count"],
                      "height_two_cubic_exceptions": report["cubics"]["height_two_count"],
                      "height_two_septic_exceptions": report["septics"]["count"],
                      "newman_examples": len(report["newman"]["examples"]),
                      "necklace_index_identities": len(report["necklace"]["index_reductions"]),
                      "json_report": str(path)}, indent=2))


if __name__ == "__main__":
    main()
