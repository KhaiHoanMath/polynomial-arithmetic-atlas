#!/usr/bin/env python3
"""Exact finite certificates for the analysis/dynamics/topology proof chapters.

These computations check signs, normalizations, and identities at stated finite
inputs. The unbounded irreducibility and Galois results are proved in the HTML;
the script does not infer them from these checks.

Run: python verify_analysis_dynamics.py --output analysis_dynamics_certificates.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path

import sympy as sp


X, T, L, M = sp.symbols("X T L M")


def verify_zero(value, label: str) -> None:
    residual = sp.cancel(sp.expand(value))
    if residual != 0:
        raise AssertionError(f"{label}: nonzero residual {residual}")


def verify(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def tex(value) -> str:
    return sp.latex(value)


def squarefree_integer(value: int) -> int:
    """Signed squarefree representative of a nonzero integer squareclass."""
    verify(value != 0, "squareclass of zero is undefined")
    answer = -1 if value < 0 else 1
    for prime, exponent in sp.factorint(abs(value)).items():
        if exponent % 2:
            answer *= int(prime)
    return answer


def beta(a: int, b: int, variable=X):
    d = a + b - 1
    return sp.expand(sum(sp.binomial(d, j) * variable**j *
                         (1-variable)**(d-j) for j in range(a, d+1)))


def beta_certificates() -> list[dict]:
    # Both parameter orders and all degree/parity cases are represented.
    pairs = [(2, 2), (2, 3), (3, 2), (3, 3), (2, 4), (4, 2),
             (3, 4), (4, 3), (2, 5), (5, 2), (3, 5), (4, 4),
             (4, 5), (5, 4), (5, 5), (3, 7), (7, 3)]
    rows = []
    for a, b in pairs:
        d = a+b-1
        f = beta(a, b)
        c = (-1)**(b-1) * sp.binomial(d-1, a-1)
        verify_zero(f.subs(X, 0), f"B({a},{b})(0)")
        verify_zero(f.subs(X, 1)-1, f"B({a},{b})(1)")
        verify_zero(sp.Poly(f, X).LC()-c, f"leading coefficient ({a},{b})")
        verify_zero(sp.diff(f, X)-d*c*X**(a-1)*(X-1)**(b-1),
                    f"derivative ({a},{b})")

        actual_disc = sp.factor(sp.discriminant(f-T, X))
        predicted_disc = ((-1)**((d-1)*(d-2)//2) * d**d * c**(d-1) *
                          T**(a-1)*(T-1)**(b-1))
        verify_zero(actual_disc-predicted_disc, f"beta discriminant ({a},{b})")

        # Compute the product over all roots via an independent resultant.
        A = (-1)**(d*(d-1)//2+a-1) * d**d * c**(d-1)
        disc_in_X = A*X**(a-1)*(1-X)**(b-1)
        verify_zero(disc_in_X-actual_disc.subs(T, X), "discriminant normalization")
        norm_disc = sp.resultant(f-T, disc_in_X, X) / c**(d-1)
        u = (-1)**((d+1)*(a-1)) * A**(d+1) / c**(d-1)
        verify_zero(actual_disc*norm_disc-
                    u*(T**(a-1)*(1-T)**(b-1))**2,
                    f"product discriminant ({a},{b})")

        epsilon = 1 if d % 2 else (-1)**(d//2)
        rational_square_root = d**(d*(d+1)//2) * c**(d*(d-1)//2)
        verify_zero(u-epsilon*rational_square_root**2,
                    f"product constant squareclass ({a},{b})")
        row = {
            "a": a, "b": b, "degree": d,
            "polynomial": str(f),
            "leading_coefficient": str(c),
            "exact_discriminant": str(actual_disc),
            "discriminant_formula_verified": True,
            "product_discriminant_identity_verified": True,
            "product_constant_u": str(u),
            "product_constant_squareclass": epsilon,
            "rational_square_root_of_u_over_squareclass": str(rational_square_root),
        }
        if a % 2 and b % 2:
            eta = (-1)**((d-1)//2)*d
            h = (d*c)**((d-1)//2)*T**((a-1)//2)*(T-1)**((b-1)//2)
            verify_zero(actual_disc-eta*h**2, f"odd-odd constant ({a},{b})")
            row["odd_odd_eta"] = eta
            row["odd_odd_signed_squarefree_constant"] = squarefree_integer(eta)
            square_degree = isqrt(d)**2 == d
            row["square_discriminant_over_Q_T"] = square_degree
            if square_degree:
                verify(eta > 0 and isqrt(eta)**2 == eta, "odd square sign")
                row["exact_discriminant_square_root"] = str(sp.factor(isqrt(eta)*h))
        if (a, b) == (5, 5):
            witness = 3**9*70**4*T**2*(T-1)**2
            verify_zero(actual_disc-witness**2, "B55 published-sentence counterexample")
            row["B55_square_root_in_requested_form"] = "3^9 * 70^4 * T^2 * (T-1)^2"
            row["B55_square_root_integer_coefficient"] = str(3**9*70**4)
        rows.append(row)

    for d in (1, 2, 3, 7):
        verify_zero(beta(d, 1)-X**d, "beta power boundary b=1")
        verify_zero(beta(1, d)-(1-(1-X)**d), "beta power boundary a=1")
    return rows


def daubechies_certificates() -> dict:
    rows = []
    for n in list(range(1, 13)) + [24]:
        N = n+1
        p = sum(sp.binomial(n+j, j)*X**j for j in range(n+1))
        mobius = sum(sp.binomial(2*n+1, j)*X**j*(1-X)**(n-j)
                     for j in range(n+1))
        geometric_sum = sum(X**j for j in range(2*n+1))
        C = sp.binomial(2*n, n)
        verify_zero(p-mobius, f"Daubechies Mobius identity n={n}")
        verify_zero(p-sp.diff(geometric_sum, X, n)/sp.factorial(n),
                    f"middle derivative n={n}")
        verify_zero((1-X)*sp.diff(p, X)-(n+1)*p+(2*n+1)*C*X**n,
                    f"Daubechies differential identity n={n}")
        verify_zero((1-X)**N*p+X**N*p.subs(X, 1-X)-1,
                    f"Daubechies Bezout identity n={n}")
        verify_zero(X**N*p.subs(X, 1-X)-beta(N, N),
                    f"Daubechies beta-tail identity n={n}")
        actual_disc = sp.discriminant(p, X)
        predicted_disc = (-1)**(n*(n-1)//2)*(n+1)*(2*n+1)**(n-1)*C**(n-2)
        verify_zero(actual_disc-predicted_disc, f"Daubechies discriminant n={n}")
        integer_disc = int(actual_disc)
        is_square = integer_disc >= 0 and isqrt(integer_disc)**2 == integer_disc
        if n >= 2:
            pell_square = (isqrt(N)**2 == N and isqrt(2*N-1)**2 == 2*N-1)
            verify(is_square == pell_square, f"Daubechies Pell criterion n={n}")
        row = {
            "N": N, "degree_n": n,
            "polynomial": str(p),
            "mobius_identity_verified": True,
            "geometric_sum_derivative_identity_verified": True,
            "differential_identity_verified": True,
            "bezout_identity_verified": True,
            "beta_tail_identity_verified": True,
            "exact_discriminant": str(actual_disc),
            "discriminant_formula_verified": True,
            "is_discriminant_square": is_square,
        }
        if is_square:
            row["exact_nonnegative_discriminant_square_root"] = str(isqrt(integer_disc))
        rows.append(row)

    pell = []
    v, u = 1, 1
    for j in range(8):
        verify(v*v-2*u*u == -1, f"negative Pell solution {j}")
        verify(u*u-1 == (u*u-1)//4*4, "Pell degree divisible by four")
        pell.append({"j": j, "u": u, "v": v,
                     "N": u*u, "n": u*u-1,
                     "v_squared_minus_2u_squared": -1,
                     "nonconstant_Daubechies_range": j > 0})
        v, u = 3*v+4*u, 2*v+3*u
    return {"identity_cases": rows, "pell_solutions": pell,
            "pell_recurrence": "(v,u) -> (3v+4u,2v+3u), starting at (1,1)",
            "degree_one_exception": "n=1 has discriminant 1; the Pell iff statement assumes n>=2"}


def figure_eight_certificates() -> dict:
    x = X
    b = x**4-x**2-2-x**(-2)+x**(-4)
    q_plus = x**4+x**2+1
    q_minus = x**4-3*x**2+1
    plus_square = x**(-2)*(x**2-1)
    minus_square = x**(-2)*(x**2+1)
    verify_zero(b+2-plus_square**2*q_plus, "figure-eight B+2 squareclass")
    verify_zero(b-2-minus_square**2*q_minus, "figure-eight B-2 squareclass")
    verify_zero(b*b-4-(x**(-4)*(x**4-1))**2*q_plus*q_minus,
                "figure-eight discriminant squareclass")
    verify(sp.gcd(q_plus, sp.diff(q_plus, x)) == 1, "Q+ squarefree")
    verify(sp.gcd(q_minus, sp.diff(q_minus, x)) == 1, "Q- squarefree")
    verify(sp.gcd(q_plus, q_minus) == 1, "Q+ and Q- coprime")
    verify(q_plus.subs(x, 0) == q_minus.subs(x, 0) == 1, "quartic constants")
    verify_zero(sp.discriminant(L**2-b*L+1, L)-(b*b-4),
                "figure-eight L discriminant")
    verify(sp.limit(x**4*b, x, 0) == 1, "B pole order four")
    verify(sp.limit(x**8*(b*b-4), x, 0) == 1, "D pole order eight")

    clearing = []
    for m, r in [(1, 1), (2, 1), (1, 3), (2, 3), (3, 2)]:
        raw = L**(2*m)-b.subs(x, M**r)*L**m+1
        expected = (M**(4*r)*L**(2*m) -
                    (M**(8*r)-M**(6*r)-2*M**(4*r)-M**(2*r)+1)*L**m +
                    M**(4*r))
        verify_zero(M**(4*r)*raw-expected, f"denominator clearing m={m}, r={r}")
        coeffs = sp.Poly(expected, L).all_coeffs()
        coefficient_gcd = sp.Poly(coeffs[0], M)
        for coefficient in coeffs[1:]:
            coefficient_gcd = sp.gcd(coefficient_gcd, sp.Poly(coefficient, M))
        verify(coefficient_gcd.degree() == 0, "primitive cleared polynomial")
        clearing.append({"longitude_power_m": m, "meridian_power_r": r,
                         "cleared_polynomial": str(expected),
                         "identity_verified": True, "coefficient_gcd": "1"})
    return {
        "B": str(b),
        "B_plus_2": {"square_factor": str(plus_square), "squarefree_factor": str(q_plus)},
        "B_minus_2": {"square_factor": str(minus_square), "squarefree_factor": str(q_minus)},
        "B_squared_minus_4": {
            "square_factor": str(x**(-4)*(x**4-1)),
            "squarefree_factor": str(sp.expand(q_plus*q_minus))},
        "quartics_squarefree_and_coprime": True,
        "quartic_factorizations_over_Q": [str(sp.factor(q_plus)), str(sp.factor(q_minus))],
        "pole_order_B_at_zero": 4,
        "pole_order_discriminant_at_zero": 8,
        "denominator_clearing_cases": clearing,
    }


def torus_power_action_certificates() -> list[dict]:
    """Check the finite root actions and their central kernels exactly."""
    rows = []
    pairs = [(1, 6), (2, 6), (3, 6), (4, 6), (6, 6), (8, 6),
             (12, 6), (6, 10), (8, 12), (9, 6), (10, 15), (12, 15), (12, 30)]
    for m, N in pairs:
        g = gcd(m, N)
        u, v = m//g, N//g
        units = [a for a in range(2*m) if gcd(a, 2*m) == 1]
        full = {(a, b): tuple((a*j-2*g*v*b) % (2*m) for j in range(2*m))
                for a in units for b in range(u)}
        odd = {(a, b): tuple((a*(2*j+1)-2*g*v*b-1)//2 % m for j in range(m))
               for a in units for b in range(u)}
        verify(len(set(full.values())) == u*len(units), "torus full-root action is faithful")
        odd_order = u*len(units)//(2 if u % 2 == 0 else 1)
        verify(len(set(odd.values())) == odd_order, "torus odd-root action order")
        odd_kernel = sorted([pair for pair, action in odd.items() if action == tuple(range(m))])
        expected_kernel = [(1, 0)] if u % 2 else [(1, 0), (1+m, u//2)]
        verify(odd_kernel == expected_kernel, "torus central quotient kernel")

        def orbit_sizes(actions, degree):
            unseen = set(range(degree))
            sizes = []
            while unseen:
                root = min(unseen)
                orbit = {action[root] for action in actions}
                verify(orbit <= unseen, "orbits form a partition")
                unseen -= orbit
                sizes.append(len(orbit))
            return sorted(sizes)

        full_degrees = sorted(int(u*sp.totient(d)) for d in sp.divisors(2*g))
        odd_degrees = sorted(int(u*sp.totient(d)) for d in sp.divisors(2*g) if g % d)
        verify(orbit_sizes(full.values(), 2*m) == full_degrees, "torus full factor degrees")
        verify(orbit_sizes(odd.values(), m) == odd_degrees, "torus odd factor degrees")
        rows.append({"m": m, "N": N, "g": g, "u": u, "v": v,
                     "q_greater_than_2_group_order": u*len(units),
                     "q_greater_than_2_factor_degrees": full_degrees,
                     "q_equals_2_group_order": odd_order,
                     "q_equals_2_factor_degrees": odd_degrees,
                     "q_equals_2_kernel_pairs_a_b": odd_kernel,
                     "geometric_group_order": u,
                     "all_action_checks_passed": True})
    return rows


def thue_morse_certificates() -> list[dict]:
    rows = []
    for b, n, m in [(2, 1, 1), (2, 4, 1), (2, 3, 6), (3, 3, 2), (6, 3, 1), (4, 3, 3)]:
        N = m*b**(n-1)
        direct = sp.prod(1-X**(m*b**j) for j in range(n))
        multiplicities = {int(d): sum(m*b**j % d == 0 for j in range(n)) for d in sp.divisors(N)}
        factored = (-1)**n*sp.prod(sp.cyclotomic_poly(d, X)**e for d, e in multiplicities.items())
        verify_zero(direct-factored, f"finite Mahler factorization {(b,n,m)}")
        verify(sp.degree(direct, X) == m*(b**n-1)//(b-1), "finite Mahler degree")
        reductions = []
        for p in (2, 3, 5):
            prime_free = []
            for j in range(n):
                value, exponent = m*b**j, 0
                while value % p == 0:
                    value //= p
                    exponent += 1
                prime_free.append((value, exponent))
            N_prime = prime_free[-1][0]
            reduced_multiplicities = {
                int(d): sum(p**a for s, a in prime_free if s % d == 0)
                for d in sp.divisors(N_prime)}
            reduced_factorization = (-1)**n*sp.prod(
                sp.cyclotomic_poly(d, X)**e for d, e in reduced_multiplicities.items())
            verify(sp.Poly(sp.expand(direct-reduced_factorization), X, modulus=p).is_zero,
                   f"finite Mahler characteristic-{p} factorization")
            reductions.append({"characteristic": p, "prime_free_root_order": N_prime,
                               "cyclotomic_order_multiplicities": reduced_multiplicities,
                               "identity_verified": True})
        if b == 2 and m == 1:
            digital = sum((-1)**j.bit_count()*X**j for j in range(2**n))
            verify_zero(direct-digital, "Thue-Morse binary digit formula")
        rows.append({"b": b, "n": n, "m": m, "root_order_N": N,
                     "cyclotomic_order_multiplicities": multiplicities,
                     "rational_factorization_verified": True,
                     "finite_characteristic_checks": reductions})
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="analysis_dynamics_certificates.json")
    args = parser.parse_args()
    results = {
        "schema_version": 1,
        "status": "all exact checks passed",
        "scope": "Finite exact checks of identities, signs, squareclasses and conventions. Not an inference of unbounded irreducibility or Galois groups.",
        "sympy_version": sp.__version__,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "beta": beta_certificates(),
        "daubechies": daubechies_certificates(),
        "figure_eight": figure_eight_certificates(),
        "torus_power_actions": torus_power_action_certificates(),
        "finite_mahler_products": thue_morse_certificates(),
        "sources": [
            "https://dlmf.nist.gov/8.17",
            "https://link.springer.com/article/10.1007/s00229-020-01204-3",
            "https://link.springer.com/article/10.1007/s10998-020-00376-5",
            "https://arxiv.org/pdf/1306.0758",
            "https://homepages.math.uic.edu/~culler/papers/PlaneCurves/curves.pdf",
        ],
    }
    target = Path(args.output)
    target.write_text(json.dumps(results, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps({"status": results["status"], "output": str(target),
                      "beta_cases": len(results["beta"]),
                      "daubechies_identity_cases": len(results["daubechies"]["identity_cases"]),
                      "pell_solutions": len(results["daubechies"]["pell_solutions"]),
                      "figure_eight_clearing_cases": len(results["figure_eight"]["denominator_clearing_cases"]),
                      "torus_power_action_cases": len(results["torus_power_actions"]),
                      "finite_mahler_product_cases": len(results["finite_mahler_products"])}))


if __name__ == "__main__":
    main()
