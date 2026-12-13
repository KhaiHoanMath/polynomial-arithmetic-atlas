"""Independent exact boundary checks added during the 13 December review.

These are diagnostics of formulas and exceptional loci, not a proof of the
unbounded theorems.  The finite bridges in verification/ have a different role.
"""
import math
from flint import fmpq, fmpq_poly
import sympy as sp


def valuation(integer, prime):
    integer = abs(int(integer))
    assert integer
    result = 0
    while integer % prime == 0:
        integer //= prime
        result += 1
    return result


def logarithmic_valuations():
    # Includes the exceptional prime 11 at two exponents; the general proof
    # handles every exponent in ramified cyclotomic extensions.
    cases = [(5, 1), (5, 2), (7, 1), (7, 2), (11, 1), (11, 2), (19, 1)]
    for p, exponent in cases:
        n = 3 * p**exponent
        poly = fmpq_poly([fmpq(1)] + [fmpq(1, j) for j in range(1, n + 1)])
        disc = poly.discriminant()
        actual = valuation(disc.numerator, p) - valuation(disc.denominator, p)
        expected = exponent * (2 - n)
        if p == 11:
            expected += p**exponent - 1
        assert actual == expected, (p, exponent, actual, expected)
        print(f"Logarithmic degree {n}: v_{p}(disc) = {actual}", flush=True)
    return len(cases)


def monomial_boundaries():
    x, q = sp.symbols("x q")
    # Arithmetic and geometric factor counts in signed, zero-coordinate,
    # same-parity, different-parity and nonprimitive directions.
    primitive = [(1, 0), (0, 1), (1, 1), (1, -1), (1, -3), (2, -1)]
    cases = []
    for A, C in primitive:
        for g in (1, 2):
            for b, d in ((0, 1), (1, 1)):
                a, c = g * A, g * C
                if a*d-b*c:
                    cases.append((a, b, c, d))
    for a, b, c, d in cases:
        T, Q = x**a*q**b, x**c*q**d
        residual = sp.expand(1 + Q*(3+4*Q+3*Q**2)*T + Q**4*T**2)
        exponents = [term.as_powers_dict() for term in sp.Add.make_args(residual)]
        min_x = min(int(e.get(x, 0)) for e in exponents)
        min_q = min(int(e.get(q, 0)) for e in exponents)
        normalized = sp.expand(residual*x**(-min_x)*q**(-min_q))
        arith = sp.factor_list(normalized, x, q)[1]
        geom = sp.factor_list(normalized, x, q, extension=sp.sqrt(-3))[1]
        arith = [(f, e) for f, e in arith if sp.degree(f, x) > 0]
        geom = [(f, e) for f, e in geom if sp.degree(f, x) > 0]
        expected = 2 if (a+c) % 2 == 0 and (b+d) % 2 == 0 else 1
        assert len(arith) == 1 and arith[0][1] == 1, (a, b, c, d, arith)
        assert len(geom) == expected and all(e == 1 for _, e in geom), (
            a, b, c, d, expected, geom)
    return len(cases)


def radical_counterexample():
    x = sp.symbols("x")
    f = x**3 - 2*(x-1)**2
    assert sp.discriminant(f, x) == -76
    assert sp.rem(x**4 - 2*x*(x-1)**2, f, x) == 0
    # The norm and rational square classes make the six-root splitting field
    # L(sqrt(2)), of order 12; this identity exhibits the missing independence.
    return 2


if __name__ == "__main__":
    n1 = logarithmic_valuations()
    n2 = monomial_boundaries()
    n3 = radical_counterexample()
    print(f"PASS: {n1} exact logarithmic discriminant valuations, "
          f"{n2} symbolic Carlitz factorization cases, and "
          f"{n3} radical-hypothesis counterexample identities.")
