#!/usr/bin/env python3
"""Exact scope checks for the independent Carlitz irreducibility audit.

These examples explain the hypotheses of the attached theorems. They do not
replace the all-index proofs, and this file does not modify the attachments.
"""
import json
from math import comb

import sympy as sp

T, q, s = sp.symbols("T q s")


def check_two_layers(expression, n):
    polynomial = sp.Poly(sp.expand(expression), T)
    assert polynomial.degree() == n - 1
    assert polynomial.nth(0) == 1
    for k in range(n):
        coefficient = sp.Poly(polynomial.nth(k), q)
        e = k * (k + 1) // 2
        assert all(coefficient.nth(j) == 0 for j in range(e))
        assert coefficient.nth(e) == comb(n - 1, k)
        assert coefficient.nth(e + 1) == (n + 1) * comb(n - 1, k) - comb(n + 1, k + 1)


def main():
    nonintegral = (
        1 + (4*q + sp.Rational(15, 2)*q**2)*T + q**5*T**2
    ) * (
        1 + (sp.Rational(3, 2)*q**2 + sp.Rational(19, 16)*q**3)*T + q**5*T**2
    )
    check_two_layers(nonintegral, 5)
    assert sp.Poly(nonintegral, T).nth(4) == q**10
    assert sp.Poly(sp.Poly(nonintegral, T).nth(1), q).nth(3) == sp.Rational(19, 16)

    h = q**2 + q**4
    varying_central = (1 + h*T) * (1 + (3*q + 4*q**2 + 3*q**3)*T + q**4*T**2)
    check_two_layers(varying_central, 4)
    assert sp.Poly(varying_central, T).nth(3) == q**6 + q**8

    C3 = 1 + 2*q*(1 + q)*T + q**3*T**2
    denominator = 3 - 4*s - 4*s**2
    phi = 8*s/denominator
    square_root = (3 + 4*s**2)/denominator
    assert sp.cancel(phi**2 + phi + 1 - square_root**2) == 0
    y_plus = 16*s*(3 + 2*s)/denominator**2
    y_minus = 32*s**2*(1 - 2*s)/denominator**2
    assert sp.cancel(C3.subs(q, phi) - (1 + y_plus*T)*(1 + y_minus*T)) == 0
    assert C3.subs(q, -1) == 1 - T**2

    print(json.dumps({
        "nonintegral_two_layer_counterexample": "verified for n=5",
        "variable_central_factor_without_monomial_leading_coefficient": "verified for n=4",
        "degree_two_base_change_splitting_R3": {
            "phi": str(phi),
            "square_root_of_phi2_plus_phi_plus_1": str(square_root),
            "inverse_roots": [str(y_plus), str(y_minus)],
            "status": "exact rational-function identities"
        },
        "numerical_specialization_q_minus_1": "R3(T,-1)=1-T^2",
        "all_checks_passed": True
    }, indent=2))


if __name__ == "__main__":
    main()
