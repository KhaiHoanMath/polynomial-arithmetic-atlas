#!/usr/bin/env python3
"""Exact arithmetic check of the Chebyshev n=3, m=248 mixed-character example.

This checks the seed, its three quadratic conductors, the character relation,
and two independent counts of the stated affine action.  The full all-power
Galois assertion uses the proof in odd_coefficient_chebyshev_all_powers.tex;
the computation is not a substitute for that theorem.
"""
from __future__ import annotations

from itertools import permutations, product
import json
from math import gcd, isqrt, lcm

import sympy as sp


def squarefree_part(value: int) -> int:
    if not value:
        raise ValueError("The quadratic squareclass must be nonzero.")
    result = -1 if value < 0 else 1
    for prime, exponent in sp.factorint(abs(value)).items():
        if exponent % 2:
            result *= int(prime)
    return result


def fundamental_discriminant(value: int) -> int:
    squarefree = squarefree_part(value)
    return squarefree if squarefree % 4 == 1 else 4 * squarefree


def sign(permutation) -> int:
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i + 1, len(permutation)))
    return (-1) ** inversions


def character(discriminant: int, unit: int) -> int:
    return int(sp.kronecker_symbol(discriminant, unit))


def least_character_modulus(discriminant: int, modulus: int) -> int:
    """Find the least divisor through which the character on units factors."""
    units = [u for u in range(modulus) if gcd(u, modulus) == 1]
    for candidate in sp.divisors(modulus):
        values = {}
        for unit in units:
            residue = unit % candidate
            value = character(discriminant, unit)
            if residue in values and values[residue] != value:
                break
            values[residue] = value
        else:
            return int(candidate)
    raise AssertionError("The character did not factor through its modulus.")


def main():
    y = sp.Symbol("Y")
    chebyshev = [sp.Integer(2), y]
    for degree in range(1, 3):
        chebyshev.append(sp.expand(y * chebyshev[-1] - chebyshev[-2]))
    f = sp.Poly(chebyshev[3] - 3 * chebyshev[2], y, domain=sp.ZZ)
    assert f.as_expr() == y**3 - 3*y**2 - 3*y + 6
    # A monic cubic can have a proper rational factor only through an integer
    # root dividing its constant coefficient.
    candidates = [s * int(d) for d in sp.divisors(abs(int(f.TC())))
                  for s in (-1, 1)]
    assert all(f.eval(candidate) != 0 for candidate in candidates)
    delta = int(f.discriminant())
    assert delta == -int(sp.resultant(f.as_expr(), f.diff().as_expr(), y))
    assert delta == 837 and isqrt(delta)**2 != delta
    norm = (-1)**f.degree() * int(f.TC())
    assert norm == -6
    seed = fundamental_discriminant(delta)
    direct = fundamental_discriminant(norm)
    mixed = fundamental_discriminant(norm * delta)
    assert (seed, direct, mixed) == (93, -24, -248)
    for discriminant in (seed, direct, mixed):
        assert least_character_modulus(discriminant, abs(discriminant)) == abs(discriminant)

    m = 248
    units = [u for u in range(m) if gcd(u, m) == 1]
    assert len(units) == int(sp.totient(m)) == 120
    assert m % seed != 0 and m % abs(direct) != 0 and m % abs(mixed) == 0
    common_modulus = lcm(seed, abs(direct), abs(mixed))
    common_units = [u for u in range(common_modulus) if gcd(u, common_modulus) == 1]
    assert all(character(direct, u) * character(mixed, u) == character(seed, u)
               for u in common_units)

    # Only parity constrains the rotations. Each parity vector has (m/2)^3
    # lifts to (Z/mZ)^3. Count those parity vectors for every seed/unit pair.
    reduced_count = 0
    for permutation in permutations(range(3)):
        for unit in units:
            required = sign(permutation) * character(mixed, unit)
            count = sum((-1)**sum(parities) == required
                        for parities in product(range(2), repeat=3))
            assert count == 4
            reduced_count += count
    enumerated_order = reduced_count * (m // 2)**3
    theorem_order = m**3 * 6 * len(units) // 2
    assert enumerated_order == theorem_order == 5_491_077_120

    # A conductor-eight-only rule has the same numerical index here but the
    # wrong permutation action. This allowed triple is a direct witness.
    witness_v, witness_pi, witness_u = (1, 0, 0), (1, 0, 2), 1
    left = (-1)**sum(witness_v)
    assert left == sign(witness_pi) * character(mixed, witness_u)
    assert left != character(-8, witness_u)

    print(json.dumps({
        "polynomial": str(f.as_expr()), "seed_group": "S3",
        "seed_discriminant": delta, "root_product": norm,
        "fundamental_discriminants": {
            "seed": seed, "norm": direct, "mixed": mixed,
        },
        "radical_exponent": m, "degree_after_substitution": 3*m,
        "cyclotomic_degree": len(units),
        "seed_conductor_divides_exponent": False,
        "norm_conductor_divides_exponent": False,
        "mixed_conductor_divides_exponent": True,
        "constraint": "(-1)^sum(v_i) = sign(pi) * chi_{-248}(u)",
        "rotation_kernel_order": m**3 // 2,
        "seed_cyclotomic_base_degree": 6*len(units),
        "affine_action_order": theorem_order,
        "counted_parity_seed_unit_triples": reduced_count,
        "character_product_checks": len(common_units),
        "conductor_eight_only_rule_counterexample": {
            "v": witness_v, "pi_zero_based": witness_pi, "u": witness_u,
        },
        "passed": True,
    }, indent=2))


if __name__ == "__main__":
    main()
