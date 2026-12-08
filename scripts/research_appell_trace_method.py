#!/usr/bin/env python3
# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
"""Verify the Appell trace certificate in Nguyen-Dang, Appendix B.

Source: Khai-Hoan Nguyen-Dang, Uniform irreducibility and Galois groups
of generalized Laguerre polynomials, Hexagon 2611.00087v1, pp. 72--73.
https://hexagonmath.org/pdf/2611.00087v1

The residuals are reconstructed from their definition on p. 61:
  R_{m,c}(n,X) = sum_k (n)_k^fall [t^k]((1-t)(1-c*t))^m X^(2*m-k).

For c=2, n=11, and p=479, the degree-four residual splits over F_p.
Enumerate its 14 nonempty proper subset sums z. For the companion C of
the degree-six residual, construct the additive exterior powers C^[k],
k=1,...,5, of dimensions 6,15,20,15,6. The eigenvalues of C^[k] are
the k-element sums of the eigenvalues of C, by triangularization.
Consequently V_3(x)=product_{k=1}^5 det(x*I-C^[k]), a degree-62 polynomial.

All arithmetic below is exact integer arithmetic or arithmetic in F_479.
No symbolic algebra package, floating-point arithmetic, or network is used.
The published table is used only as an expected output, never as input to
the computation. Both specialized resultant residues are also obtained
from the root-product formula.

Run:
    python scripts/research_appell_trace_method.py
    python scripts/research_appell_trace_method.py --json
"""

from __future__ import annotations

import argparse
import json
from itertools import combinations
from math import comb, isqrt, prod
from typing import Sequence


PRIME = 479
N = 11
SCALE = 2
SOURCE = "https://hexagonmath.org/pdf/2611.00087v1"

# All polynomial coefficient lists called "descending" below start with
# the leading coefficient. These expected lists are transcribed from p. 72.
PAPER_R2 = [1, -66, 1430, -11880, 31680]
PAPER_R3 = [1, -99, 3630, -62370, 522720, -1995840, 2661120]
PAPER_R3_MOD = [1, 380, 277, 379, 131, 153, 275]
PAPER_ROOTS = [72, 180, 353, 419]
PAPER_ROWS = [
    (12, 442, 466),
    (54, 442, 222),
    (72, 222, 452),
    (120, 391, 238),
    (126, 78, 27),
    (180, 181, 347),
    (192, 382, 320),
    (252, 313, 457),
    (293, 313, 60),
    (353, 382, 112),
    (365, 181, 74),
    (419, 78, 151),
    (425, 391, 262),
    (473, 222, 53),
]


def require(condition: bool, message: str) -> None:
    """A verification check that remains active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def is_prime_by_trial_division(p: int) -> bool:
    """Sufficient here; no probabilistic primality assumption is used."""
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def polynomial_product(a: Sequence[int], b: Sequence[int]) -> list[int]:
    """Multiply integer polynomials with coefficients in ascending order."""
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def residual_polynomial(n: int, c: int, m: int) -> list[int]:
    """Return R_{m,c}(n,X), with coefficients in descending order."""
    require(n >= 2 * m and m >= 0, "Residual degree requires n >= 2m >= 0")
    a_power = [1]
    for _ in range(m):
        a_power = polynomial_product(a_power, [1, -(1 + c), c])
    falling = 1
    out = []
    for k, coefficient in enumerate(a_power):
        if k:
            falling *= n - k + 1
        out.append(falling * coefficient)
    return out


def polynomial_value(descending: Sequence[int], x: int, p: int) -> int:
    value = 0
    for coefficient in descending:
        value = (value * x + coefficient) % p
    return value


def companion_matrix(descending: Sequence[int], p: int) -> list[list[int]]:
    """Multiplication by X in basis 1,X,...,X^(d-1) modulo a monic polynomial."""
    require(descending[0] % p == 1, "Companion polynomial must be monic")
    d = len(descending) - 1
    out = [[0] * d for _ in range(d)]
    for j in range(d - 1):
        out[j + 1][j] = 1
    # X^d = -a_0 - a_1 X - ... - a_(d-1) X^(d-1).
    for row in range(d):
        out[row][d - 1] = -descending[d - row] % p
    return out


def additive_compound(matrix: Sequence[Sequence[int]], k: int, p: int) -> list[list[int]]:
    """Matrix of sum_j I wedge ... wedge C wedge ... wedge I on wedge^k.

    The ordered basis consists of increasing k-tuples of coordinate indices.
    Each wedge replacement is reordered by its exact permutation sign.
    Repeated coordinate indices give zero.
    """
    d = len(matrix)
    require(all(len(row) == d for row in matrix), "Matrix must be square")
    require(1 <= k <= d, "Compound index must lie between 1 and dimension")
    basis = list(combinations(range(d), k))
    index = {indices: i for i, indices in enumerate(basis)}
    out = [[0] * len(basis) for _ in basis]
    for column, indices in enumerate(basis):
        for position, old_index in enumerate(indices):
            for new_index in range(d):
                coefficient = matrix[new_index][old_index] % p
                if not coefficient:
                    continue
                replaced = list(indices)
                replaced[position] = new_index
                if len(set(replaced)) != k:
                    continue
                inversions = sum(
                    replaced[i] > replaced[j]
                    for i in range(k)
                    for j in range(i + 1, k)
                )
                sign = -1 if inversions % 2 else 1
                row = index[tuple(sorted(replaced))]
                out[row][column] = (out[row][column] + sign * coefficient) % p
    return out


def determinant_mod(matrix: Sequence[Sequence[int]], p: int) -> int:
    """Exact Gaussian elimination over F_p, including row-swap signs."""
    size = len(matrix)
    require(all(len(row) == size for row in matrix), "Determinant matrix must be square")
    work = [[entry % p for entry in row] for row in matrix]
    determinant = 1
    for column in range(size):
        pivot_row = next(
            (row for row in range(column, size) if work[row][column]), None
        )
        if pivot_row is None:
            return 0
        if pivot_row != column:
            work[column], work[pivot_row] = work[pivot_row], work[column]
            determinant = -determinant % p
        pivot = work[column][column]
        determinant = determinant * pivot % p
        inverse = pow(pivot, -1, p)
        for row in range(column + 1, size):
            factor = work[row][column] * inverse % p
            if factor:
                for j in range(column + 1, size):
                    work[row][j] = (work[row][j] - factor * work[column][j]) % p
            work[row][column] = 0
    return determinant


def characteristic_value(matrix: Sequence[Sequence[int]], x: int, p: int) -> int:
    """Evaluate det(xI-matrix), without polynomial interpolation."""
    size = len(matrix)
    return determinant_mod(
        [
            [((x if i == j else 0) - matrix[i][j]) % p for j in range(size)]
            for i in range(size)
        ],
        p,
    )


def subset_trace_value(compounds: Sequence[Sequence[Sequence[int]]], x: int, p: int) -> int:
    """Product of characteristic determinants for all nontrivial subset sizes."""
    value = 1
    for matrix in compounds:
        value = value * characteristic_value(matrix, x, p) % p
    return value


def verify_certificate() -> dict:
    p = PRIME
    require(is_prime_by_trial_division(p), "479 is not prime")

    # Reconstruct residuals from the generating polynomial, rather than
    # taking the displayed residuals as unverified input.
    r2 = residual_polynomial(N, SCALE, 2)
    r3 = residual_polynomial(N, SCALE, 3)
    require(r2 == PAPER_R2, f"R2 integer coefficients differ: {r2}")
    require(r3 == PAPER_R3, f"R3 integer coefficients differ: {r3}")
    require([x % p for x in r3] == PAPER_R3_MOD, "R3 reduction differs")

    roots = [x for x in range(p) if polynomial_value(r2, x, p) == 0]
    require(roots == PAPER_ROOTS, f"R2 roots differ: {roots}")
    require(len(roots) == 4, "The quartic does not have four distinct F_p roots")
    subset_sums = sorted(
        sum(subset) % p
        for k in range(1, len(roots))
        for subset in combinations(roots, k)
    )
    require(len(subset_sums) == len(set(subset_sums)) == 14, "Subset sums are not distinct")
    require(subset_sums == [row[0] for row in PAPER_ROWS], "Subset-sum list differs")

    companion = companion_matrix(r3, p)
    compounds = [additive_compound(companion, k, p) for k in range(1, 6)]
    dimensions = [len(matrix) for matrix in compounds]
    require(dimensions == [comb(6, k) for k in range(1, 6)], "Wrong compound dimensions")
    require(sum(dimensions) == 62, "Product of determinants must have degree 62")

    inverse_two = pow(2, -1, p)
    rows = []
    expected_by_z = {z: (first, second) for z, first, second in PAPER_ROWS}
    for z in subset_sums:
        expected_first, expected_second = expected_by_z[z]
        first_argument = 3 * z * inverse_two % p
        second_argument = 2 * z % p
        # This also checks the companion convention against the independently
        # reconstructed polynomial at every argument used in the certificate.
        for x in (first_argument, second_argument):
            require(
                characteristic_value(companion, x, p) == polynomial_value(r3, x, p),
                f"Companion characteristic polynomial mismatch at {x}",
            )
        first = subset_trace_value(compounds, first_argument, p)
        second = subset_trace_value(compounds, second_argument, p)
        require(
            (first, second) == (expected_first, expected_second),
            f"Table mismatch at z={z}: computed {(first, second)}, "
            f"published {(expected_first, expected_second)}",
        )
        require(first != 0 and second != 0, f"Vanishing table entry at z={z}")
        rows.append(
            {
                "z": z,
                "argument_3z_over_2": first_argument,
                "argument_2z": second_argument,
                "V3_3z_over_2": first,
                "V3_2z": second,
            }
        )

    # D0 = Res_D(V2(6D), V3(9D)); D1 = Res_D(V2(3D), V3(6D)).
    # For degree-14 F and degree-62 G,
    # Res(F,G)=lc(F)^62 * product_{F(alpha)=0} G(alpha).
    leading_coefficients = {
        "V2(6D)": pow(6, 14, p),
        "V3(9D)": pow(9, 62, p),
        "V2(3D)": pow(3, 14, p),
        "V3(6D)": pow(6, 62, p),
    }
    require(all(leading_coefficients.values()), "Degree drops on reduction")
    d0 = pow(6, 14 * 62, p) * prod(row["V3_3z_over_2"] for row in rows) % p
    d1 = pow(3, 14 * 62, p) * prod(row["V3_2z"] for row in rows) % p
    require(d0 != 0 and d1 != 0, "A specialized resultant vanishes")

    return {
        "source": SOURCE,
        "source_pages": "72-73, Appendix B; residual definition on p. 61",
        "n": N,
        "c": SCALE,
        "prime": p,
        "R2_descending_integer_coefficients": r2,
        "R3_descending_integer_coefficients": r3,
        "R3_descending_coefficients_mod_479": [x % p for x in r3],
        "R2_roots_mod_479": roots,
        "proper_subset_sums_mod_479": subset_sums,
        "additive_compound_dimensions": dimensions,
        "V3_degree": sum(dimensions),
        "rows": rows,
        "entries_compared": 2 * len(rows),
        "all_published_entries_match": True,
        "all_entries_nonzero": True,
        "leading_coefficients_mod_479": leading_coefficients,
        "D0_11_2_mod_479": d0,
        "D1_11_2_mod_479": d1,
        "product_mod_479": d0 * d1 % p,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Emit the complete exact result as JSON")
    args = parser.parse_args()
    result = verify_certificate()
    if args.json:
        print(json.dumps(result, indent=2))
        return
    print("PASS: Appell trace certificate, n=11, c=2, modulus 479")
    print("Residual polynomials reconstructed exactly from ((1-t)(1-2t))^m.")
    print("R2 roots:", result["R2_roots_mod_479"])
    print("Additive-compound dimensions:", result["additive_compound_dimensions"])
    print("V3 degree:", result["V3_degree"])
    print()
    print("  z   V3(3z/2)   V3(2z)")
    for row in result["rows"]:
        print(f'{row["z"]:3d}   {row["V3_3z_over_2"]:8d}   {row["V3_2z"]:6d}')
    print()
    print("All 28 residues equal the published table and are nonzero.")
    print("Leading coefficients modulo 479:", result["leading_coefficients_mod_479"])
    print("D0(11,2) mod 479 =", result["D0_11_2_mod_479"])
    print("D1(11,2) mod 479 =", result["D1_11_2_mod_479"])
    print("Product mod 479 =", result["product_mod_479"])


if __name__ == "__main__":
    main()
