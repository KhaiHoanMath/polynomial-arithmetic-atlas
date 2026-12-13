#!/usr/bin/env python3
"""Exact finite certificates for the omitted elimination-family notes.

This script checks identities, coefficient signs, finite-field factorizations,
and the displayed Eisenstein coefficients.  These finite cases are not evidence
for an unbounded theorem: the uniform proofs are supplied in the HTML notes.

Run:
    python check_omitted_elimination_examples.py --output omitted_elimination_examples.json
"""

from __future__ import annotations

import argparse
from itertools import product
import json
from math import gcd
import os
from pathlib import Path

os.environ.setdefault("SYMPY_GROUND_TYPES", "python")
import sympy as sp
from sympy.polys.matrices import DomainMatrix


ASSERTIONS = 0


def require(condition: bool, message: str) -> None:
    global ASSERTIONS
    ASSERTIONS += 1
    if not condition:
        raise AssertionError(message)


def require_equal(left, right, message: str) -> None:
    require(sp.expand(left - right) == 0, message)


def mod_expr(expression, variables, prime: int):
    return sp.Poly(sp.expand(expression), *variables, modulus=prime).as_expr()


def require_mod_equal(left, right, variables, prime: int, message: str) -> None:
    require(sp.Poly(sp.expand(left - right), *variables, modulus=prime).is_zero, message)


def polynomial_terms(expression, variables, prime: int):
    polynomial = sp.Poly(expression, *variables, modulus=prime)
    return [
        {"exponents": list(monomial), "coefficient": int(coefficient) % prime}
        for monomial, coefficient in polynomial.terms()
    ]


def sylvester_resultant(f, g, variable):
    """Fix the signed resultant convention by an explicit Sylvester matrix."""
    F, G = sp.Poly(f, variable), sp.Poly(g, variable)
    m, n = F.degree(), G.degree()
    first, second = F.all_coeffs(), G.all_coeffs()
    rows = [[0]*i+first+[0]*(n-1-i) for i in range(n)]
    rows += [[0]*i+second+[0]*(m-1-i) for i in range(m)]
    return DomainMatrix.from_Matrix(sp.Matrix(rows)).det().as_expr()


def quartic_certificate():
    T, Z = sp.symbols("T Z")
    slice0 = sp.Matrix([[-T, T], [-T, 1]])
    slice1 = sp.Matrix([[T + 1, -T], [-1, 0]])
    determinant = sp.expand((slice0 + Z * slice1).det())
    expected_determinant = -T * Z**2 + (1 + 2*T - T**2)*Z + T**2 - T
    require_equal(determinant, expected_determinant, "The 2x2x2 matrix-slice determinant")
    P = T**4 - 2*T**2 + 4*T + 1
    require_equal(sp.discriminant(determinant, Z), P, "The Cayley quartic")
    discriminant = sp.discriminant(P, T)
    require(discriminant == -11008, "The quartic discriminant")
    require(discriminant == -(2**8)*43, "The quartic discriminant factorization")

    P3 = sp.Poly(P, T, modulus=3)
    roots3 = [int(P3.eval(t)) % 3 for t in range(3)]
    require(all(roots3), "The mod-3 quartic has no linear factor")
    quadratics = []
    for b, c in product(range(3), repeat=2):
        Q = T**2 + b*T + c
        if all(int(Q.subs(T, t)) % 3 for t in range(3)):
            quadratics.append(Q)
    expected_quadratics = [T**2+1, T**2+T+2, T**2+2*T+2]
    require(quadratics == expected_quadratics, "All irreducible monic quadratics over F3")
    expected_remainders = [T+1, 1, 1-T]
    remainder_data = []
    for Q, expected in zip(quadratics, expected_remainders):
        remainder = sp.rem(P3, sp.Poly(Q, T, modulus=3)).as_expr()
        require_mod_equal(remainder, expected, [T], 3, "A mod-3 quadratic remainder")
        require(remainder != 0, "No irreducible quadratic divides the mod-3 quartic")
        remainder_data.append({"divisor": str(Q), "remainder": str(remainder)})
    require(sp.gcd(P3, P3.diff()).degree() == 0, "Squarefree reduction at 3")

    cubic = T**3 - 4*T**2 + 3*T + 3
    require_mod_equal(P, (T+4)*cubic, [T], 11, "The mod-11 factorization")
    cubic_values = [int(cubic.subs(T, t)) % 11 for t in range(11)]
    require(cubic_values == [3,3,1,3,4,10,5,6,8,6,6], "The mod-11 cubic value list")
    require(all(cubic_values), "The mod-11 cubic is irreducible")
    P11 = sp.Poly(P, T, modulus=11)
    require(sp.gcd(P11, P11.diff()).degree() == 0, "Squarefree reduction at 11")
    return {
        "polynomial": str(P),
        "matrix_slice_determinant": str(determinant),
        "discriminant": int(discriminant),
        "mod_3": {"root_values": roots3, "quadratic_remainders": remainder_data, "factor_degrees": [4]},
        "mod_11": {"factors": [str(T+4), str(cubic)], "cubic_values": cubic_values, "factor_degrees": [1,3]},
        "proved_group": "S4",
        "inference": "The mod-3 irreducibility proves rational irreducibility. Squarefree reductions give a 4-cycle and a 3-cycle; their subgroup of S4 has order divisible by 12 and contains an odd permutation, hence is S4.",
    }


def circuit_trinomial_certificates():
    X, a, b, c = sp.symbols("X a b c")
    records = []
    for n in range(2, 9):
        for m in range(1, n):
            g = gcd(m, n)
            r0, r1, r2 = (n-m)//g, -n//g, m//g
            require(gcd(gcd(abs(r0), abs(r1)), abs(r2)) == 1, "Primitive circuit relation")
            require(r0+r1+r2 == 0 and r1*m+r2*n == 0, "Affine circuit relation")
            coefficient_ac = r1**(-r1)
            coefficient_b = -(r0**r0)*(r2**r2)
            delta = coefficient_ac*a**r0*c**r2 + coefficient_b*b**(-r1)
            require(sp.Poly(delta, a, b, c).total_degree() == n//g, "Circuit discriminant degree")
            content = gcd(abs(coefficient_ac), abs(coefficient_b))
            require(content == 1, "Primitive trinomial circuit constants")
            f = a + b*X**m + c*X**n
            ordinary_discriminant = sp.discriminant(f, X)
            scalar = (-1)**(n*(n+1)//2) * g**n
            predicted = scalar*a**(m-1)*c**(n-m-1)*delta**g
            require_equal(ordinary_discriminant, predicted, f"Trinomial discriminant identity for (m,n)=({m},{n})")
            records.append({
                "m": m, "n": n, "gcd": g,
                "primitive_relation": [r0,r1,r2],
                "circuit_discriminant": str(delta),
                "reduced_degree": n//g,
                "ordinary_discriminant_scalar": scalar,
                "ordinary_coordinate_powers": {"a": m-1, "c": n-m-1},
                "circuit_multiplicity": g,
            })
    return {
        "scope": "All 28 pairs 0<m<n<=8; direct symbolic discriminants are compared with the signed circuit formula.",
        "identity": "disc(a+b*X^m+c*X^n) = (-1)^(n(n+1)/2) * gcd(m,n)^n * a^(m-1) * c^(n-m-1) * Delta_A^gcd(m,n)",
        "cases": records,
    }


def sparse_binomial_certificates():
    X, a0, am, b0, bn = sp.symbols("X a0 am b0 bn")
    records = []
    for m, n in product(range(1, 7), repeat=2):
        h = gcd(m, n)
        mp, np = m//h, n//h
        E = (-1)**np*a0**np*bn**mp - (-1)**mp*b0**mp*am**np
        f, g = a0+am*X**m, b0+bn*X**n
        R = sylvester_resultant(f, g, X)
        # Keep degree order explicit in the independent PRS calculation.
        # This avoids relying on a backend's normalization after a degree swap.
        ordered_prs = sp.resultant(f, g, X) if m >= n else (-1)**(m*n)*sp.resultant(g, f, X)
        require_equal(R, ordered_prs, f"Sylvester/ordered-PRS comparison for ({m},{n})")
        scalar = (-1)**(m+h)
        require_equal(R, scalar*E**h, f"Sparse binomial resultant identity for ({m},{n})")
        require(sp.Poly(E, a0, am, b0, bn).total_degree() == (m+n)//h, "Reduced binomial total degree")
        require(gcd(mp,np) == 1, "Primitive binomial exponent difference")
        records.append({
            "m": m, "n": n, "lattice_index": h,
            "reduced_eliminant": str(E),
            "resultant_scalar": scalar,
            "multiplicity": h,
            "reduced_degree": (m+n)//h,
        })
    return {
        "scope": "All 36 pairs 1<=m,n<=6; exact Sylvester determinants cross-checked by a degree-ordered subresultant calculation, including nonsaturated supports.",
        "identity": "Res(a0+am*X^m,b0+bn*X^n) = (-1)^(m+gcd(m,n)) * E_A^gcd(m,n)",
        "cases": records,
    }


def x1_valuation(expression, variables, prime: int):
    polynomial = sp.Poly(expression, *variables, modulus=prime)
    if polynomial.is_zero:
        return None
    return min(monomial[0] for monomial, coefficient in polynomial.terms())


def moore_certificates():
    X, Y = sp.symbols("X Y")
    records = []
    for q, rank in product([2,3], [2,3]):
        coordinates = list(sp.symbols(f"x1:{rank}"))
        variables = coordinates+[X]
        matrix = sp.Matrix([[z**(q**i) for z in variables] for i in range(rank)])
        determinant = mod_expr(matrix.det(), variables, q)
        minor_matrix = sp.Matrix([[z**(q**i) for z in coordinates] for i in range(rank-1)])
        minor = mod_expr(minor_matrix.det(), coordinates, q)
        degree = q**(rank-1)
        P = sp.Poly(determinant, X)
        require(P.degree() == degree, "Moore degree in the output coordinate")
        require_mod_equal(P.LC(), minor, coordinates, q, "Leading Moore minor")
        require_mod_equal(P.coeff_monomial(X), (-1)**(rank-1)*minor**q, coordinates, q, "Linear Moore coefficient")
        require(all(e[0] in [q**i for i in range(rank)] for e in P.monoms()), "Linearized exponent support")
        require_mod_equal(sp.diff(determinant,X), (-1)**(rank-1)*minor**q, variables, q, "Nonzero Moore derivative")
        require(x1_valuation(minor, coordinates, q) == 1, "Moore-minor valuation exactly one")

        kernel = [sum(coefficient*z for coefficient,z in zip(coefficients,coordinates))
                  for coefficients in product(range(q), repeat=rank-1)]
        kernel_product = sp.prod(X-w for w in kernel)
        require_mod_equal(determinant, minor*kernel_product, variables, q, "Complete zero-level Moore factorization")
        require_mod_equal(determinant.subs(X,X+Y), determinant+determinant.subs(X,Y), coordinates+[X,Y], q, "Moore additivity")
        for scalar in range(q):
            require_mod_equal(determinant.subs(X,scalar*X), scalar*determinant, variables, q, "Fq homogeneity")
        for w in kernel:
            require_mod_equal(determinant.subs(X,w), 0, coordinates, q, "Each stated kernel root")
            require_mod_equal(determinant.subs(X,X+w), determinant, variables, q, "Each kernel translation")

        level_records = []
        for constant in range(1,q):
            coefficients = sp.Poly(determinant-constant, X)
            reciprocal = sp.expand(sum(coefficients.coeff_monomial(X**e)*Y**(degree-e) for e in range(degree+1)))
            reciprocal_poly = sp.Poly(reciprocal, Y)
            require_mod_equal(reciprocal_poly.LC(), -constant, coordinates, q, "Reciprocal leading coefficient is a unit")
            require_mod_equal(reciprocal_poly.coeff_monomial(1), minor, coordinates, q, "Reciprocal constant is the Moore minor")
            valuations = []
            for (exponent,), coefficient in reciprocal_poly.terms():
                valuation = x1_valuation(coefficient, coordinates, q)
                require(valuation is not None, "Listed reciprocal coefficient is nonzero")
                if exponent == degree:
                    require(valuation == 0, "Eisenstein leading coefficient valuation zero")
                else:
                    require(valuation >= 1, "Every other coefficient is divisible by x1")
                if exponent == 0:
                    require(valuation == 1, "Eisenstein constant valuation exactly one")
                valuations.append({"degree_in_Y": exponent, "valuation_at_x1": valuation,
                                   "coefficient": str(mod_expr(coefficient, coordinates, q))})
            level_records.append({"constant": constant, "reciprocal_coefficients": valuations})
        records.append({
            "q": q, "rank": rank, "output_degree": degree,
            "determinant": str(determinant), "leading_minor": str(minor),
            "determinant_terms_mod_q": polynomial_terms(determinant, variables, q),
            "kernel": [str(w) for w in kernel],
            "nonzero_level_checks": level_records,
        })
    return {
        "scope": "q=2,3 and ranks 2,3; complete kernel products, linearized coefficients, and reciprocal Eisenstein coefficients for every nonzero constant in Fq.",
        "cases": records,
    }


def moore_q4_group_certificate():
    """The natural affine semilinear action on F4, with w^2=w+1."""
    # The indices 0,1,2,3 stand for 0,1,w,w+1. Addition is binary XOR.
    identity = tuple(range(4))
    translations = [tuple(i ^ a for i in range(4)) for a in range(4)]
    frobenius = (0,1,3,2)

    def compose(p, q):
        return tuple(p[q[i]] for i in range(4))

    def power(p, exponent):
        answer = identity
        for _ in range(exponent):
            answer = compose(p, answer)
        return answer

    def generated_group(generators):
        known, pending = {identity}, [identity]
        while pending:
            p = pending.pop()
            for g in generators:
                candidate = compose(g, p)
                if candidate not in known:
                    known.add(candidate)
                    pending.append(candidate)
        return known

    group = generated_group([translations[1], translations[2], frobenius])
    require(power(frobenius,2) == identity and frobenius != identity, "F4 Frobenius has order two")
    require(len(set(translations)) == 4, "Four distinct F4 translations")
    for a in range(4):
        require(compose(frobenius,compose(translations[a],frobenius)) == translations[frobenius[a]],
                "Frobenius conjugates translations coefficientwise")
    require(len(group) == 8, "The q=4 prime-field splitting group has order eight")
    rotation = compose(translations[2],frobenius)
    reflection = frobenius
    require(rotation == (2,3,1,0), "The natural four-cycle is (0 w 1 w+1)")
    require(power(rotation,4) == identity and power(rotation,2) != identity, "Rotation has order four")
    require(compose(reflection,compose(rotation,reflection)) == power(rotation,3),
            "The dihedral reflection conjugates the rotation to its inverse")
    require(generated_group([rotation,reflection]) == group, "Rotation and reflection generate the full group")
    return {
        "field": "F4=F2(w), w^2+w+1=0",
        "root_labels": ["theta", "theta+x", "theta+w*x", "theta+(w+1)*x"],
        "permutation_index_labels": ["0", "1", "w", "w+1"],
        "translation_by_1": list(translations[1]),
        "translation_by_w": list(translations[2]),
        "frobenius": list(frobenius),
        "rotation": list(rotation),
        "reflection": list(reflection),
        "all_group_elements": [list(p) for p in sorted(group)],
        "order": len(group),
        "group": "Dihedral group of order 8, D_4 acting on four vertices",
        "relations": "r^4=s^2=1 and s*r*s=r^(-1)",
        "distinction": "The acting constant-field group is Gal(F4/F2)=C2. Using F4^times=C3 instead would produce A4 of order12, but that is a different action.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("omitted_elimination_examples.json"))
    arguments = parser.parse_args()
    data = {
        "schema": 1,
        "scope": "Exact finite identities and arithmetic examples. The uniform irreducibility and Galois theorems are proved separately and are not inferred from these finite checks.",
        "hyperdeterminant_quartic": quartic_certificate(),
        "circuit_trinomials": circuit_trinomial_certificates(),
        "sparse_binomials": sparse_binomial_certificates(),
        "moore_determinants": moore_certificates(),
        "moore_q4_group": moore_q4_group_certificate(),
    }
    data["checks"] = {"assertions": ASSERTIONS, "quartics": 1, "circuit_trinomials": 28, "sparse_binomial_pairs": 36, "moore_formats": 4, "nonzero_moore_levels": 6, "moore_q4_group_orders": 1, "status": "passed"}
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(data["checks"], sort_keys=True))
    print(f"Saved {arguments.output}")


if __name__ == "__main__":
    main()
