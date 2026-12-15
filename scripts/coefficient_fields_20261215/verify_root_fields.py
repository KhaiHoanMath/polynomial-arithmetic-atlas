#!/usr/bin/env python3
"""Replay nine independent Rudin--Shapiro root-field arithmetic computations.

SymPy's maximal-order and prime-decomposition algorithms independently compute
the discriminants, generated-order indices, and primes above two. Real roots
are counted exactly on the entire real line. The results are checked against
the manuscript formulas and the committed expected JSON. These are finite
checks of the stated formulas, not proofs for unbounded levels or powers.

The default is read-only. Use --write to replace the expected JSON only after
all nine computations and the exact companion-mate checks pass. Each root-field
case runs in a separate process with a hard 60-second timeout; an error or
timeout fails the whole verifier and never becomes a passing certificate.

Required packages: sympy==1.14.0 and python-flint==0.9.0.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError("Run this verifier without -O or -OO.")

import argparse
import json
from math import isqrt
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True

import flint
import sympy
from sympy import I, Poly, Symbol, conjugate, divisors, n_order, oo, totient
from sympy.external.gmpy import GROUND_TYPES
from sympy.polys.domains import ZZ, ZZ_I
from sympy.polys.numberfields import prime_decomp, round_two


HERE = Path(__file__).resolve().parent
EXPECTED = HERE / "root_field_checks.json"
CASE_TIMEOUT_SECONDS = 60
CASES = (
    (2, 1, "P"),
    (2, 2, "P"),
    (2, 3, "P"),
    (2, 2, "Q"),
    (3, 1, "P"),
    (3, 2, "P"),
    (4, 1, "P"),
    (4, 1, "Q"),
    (2, 7, "P"),
)
X = Symbol("X")


def require(condition: bool, message: str) -> None:
    """Keep every mathematical guard active independently of assert settings."""
    if not condition:
        raise ValueError(message)


def verify_versions() -> dict:
    versions = {"sympy": sympy.__version__, "python_flint": flint.__version__,
                "sympy_ground_types": GROUND_TYPES}
    require(versions == {"sympy": "1.14.0", "python_flint": "0.9.0",
                         "sympy_ground_types": "flint"},
            "Use sympy==1.14.0 and python-flint==0.9.0 with the flint ground "
            f"types; observed {versions!r}")
    return versions


def valuation_two(value: int) -> int:
    value = abs(int(value))
    require(value > 0, "The two-adic valuation of zero is not a finite integer")
    return (value & -value).bit_length() - 1


def rudin_shapiro(level: int) -> tuple[Poly, Poly]:
    p = q = Poly(1, X, domain=ZZ)
    for step in range(level):
        monomial = Poly(X ** (1 << step), X, domain=ZZ)
        p, q = p + monomial * q, p - monomial * q
    return p, q


def input_power(polynomial: Poly, exponent: int) -> Poly:
    return Poly.from_dict({(degree[0] * exponent,): coefficient
                           for degree, coefficient in polynomial.terms()},
                          X, domain=polynomial.domain)


def monic_residual(level: int, family: str) -> Poly:
    require(level >= 2 and family in ("P", "Q"), "Invalid residual family")
    p, q = rudin_shapiro(level)
    a = p if family == "P" else q
    if level % 2:
        a = a.exquo(Poly(X + 1 if family == "P" else X - 1, X, domain=ZZ))
    require(a.LC() in (-1, 1), "Residual leading coefficient is not a unit")
    a = a.mul_ground(int(a.LC()))
    require(a.LC() == 1 and abs(a.TC()) == 1, "Residual normalization failed")
    require(a.degree() == (1 << level) - 1 - level % 2,
            "Residual degree disagrees with the defining recurrence")
    return a


def check_root_field(level: int, exponent: int, family: str) -> dict:
    """Compute one case; the parent process supplies its timeout."""
    verify_versions()
    a = monic_residual(level, family)
    polynomial = input_power(a, exponent)
    require(polynomial.is_irreducible,
            f"The {family}, k={level}, r={exponent} residual is reducible")

    maximal_order, field_discriminant = round_two(polynomial)
    field_discriminant = int(field_discriminant)
    primes = prime_decomp(2, T=polynomial, ZK=maximal_order,
                          dK=field_discriminant)
    observed_primes = sorted([int(prime.e), int(prime.f)] for prime in primes)

    height = level // 2
    constant = 3 if level % 2 == 0 else 6
    dyadic_power = 1 << valuation_two(exponent)
    odd_part = exponent // dyadic_power
    predicted_primes = []
    for side in range(height):
        for order in divisors(odd_part):
            order = int(order)
            residue_degree = 1 if order == 1 else int(n_order(2, order))
            orbit_count, remainder = divmod(int(totient(order)), residue_degree)
            require(remainder == 0, "A Frobenius orbit count is not integral")
            predicted_primes.extend(
                [[dyadic_power * constant * 4 ** side, residue_degree]]
                * orbit_count)
    predicted_primes.sort()
    require(observed_primes == predicted_primes,
            f"Prime decomposition mismatch: {observed_primes!r} != "
            f"{predicted_primes!r}")
    require(sum(e * f for e, f in observed_primes) == polynomial.degree(),
            "Local degrees do not exhaust the number-field degree")

    polynomial_discriminant = int(polynomial.discriminant())
    discriminant_ratio, remainder = divmod(polynomial_discriminant,
                                          field_discriminant)
    require(remainder == 0 and discriminant_ratio > 0,
            "Polynomial/field discriminant ratio is not a positive integer")
    order_index = isqrt(discriminant_ratio)
    require(order_index * order_index == discriminant_ratio,
            "Polynomial/field discriminant ratio is not an integer square")
    index_v2 = valuation_two(order_index)
    predicted_index, remainder = divmod(
        exponent * constant * (4 ** height - 1 - 3 * height), 9)
    require(remainder == 0 and index_v2 == predicted_index,
            f"Index mismatch: {index_v2} != {predicted_index}")

    # Infinite endpoints request exact isolation/counting on the whole real line.
    # No guessed finite interval or numerical root approximation is used.
    real_embeddings = int(polynomial.count_roots(-oo, oo))
    predicted_real = (0 if level % 2 else
                      1 if exponent % 2 else
                      2 if family == "P" else 0)
    require(real_embeddings == predicted_real,
            f"Real-root count mismatch: {real_embeddings} != {predicted_real}")
    complex_pairs, remainder = divmod(polynomial.degree() - real_embeddings, 2)
    require(remainder == 0, "The computed signature has a nonintegral pair count")
    expected_sign = (-1) ** complex_pairs
    require((1 if field_discriminant > 0 else -1) == expected_sign,
            "Field discriminant sign disagrees with the exact signature")
    require((1 if polynomial_discriminant > 0 else -1) == expected_sign,
            "Polynomial discriminant sign disagrees with the exact signature")

    return {
        "status": "PASS", "k": level, "r": exponent, "family": family,
        "degree": polynomial.degree(),
        "polynomial_coefficients_descending": [int(c) for c in polynomial.all_coeffs()],
        "irreducible_over_Q": True,
        "primes_above_two_e_f": observed_primes,
        "polynomial_discriminant": str(polynomial_discriminant),
        "field_discriminant": str(field_discriminant),
        "generated_order_index": str(order_index), "index_v2": index_v2,
        "real_embeddings": real_embeddings, "complex_pairs": complex_pairs,
    }


def dagger(polynomial: Poly) -> Poly:
    require(polynomial.TC() != 0, "Hermitian reversal needs a nonzero constant term")
    return Poly.from_list([conjugate(c) for c in reversed(polynomial.all_coeffs())],
                          X, domain=ZZ_I)


def companion_transport(polynomial: Poly, level: int) -> Poly:
    """Exactly (-1)^k X^D H(-1/X), with D=deg(H)=2^k-1."""
    degree = polynomial.degree()
    require(degree == (1 << level) - 1, "Unexpected degree in companion transport")
    return Poly.from_list([(-1) ** (level + j) * polynomial.nth(j)
                           for j in range(degree + 1)], X, domain=ZZ_I)


def check_companion_mates() -> dict:
    """Check every displayed normalized P-mate at levels zero through four."""
    cases = []
    for level in range(5):
        p_integer, q_integer = rudin_shapiro(level)
        p = Poly(p_integer.as_expr(), X, domain=ZZ_I)
        q = Poly(q_integer.as_expr(), X, domain=ZZ_I)
        require(companion_transport(p, level) == q,
                f"The P-to-Q recurrence identity failed at level {level}")
        mates = [p]
        if level >= 2:
            mates.append(dagger(p).mul_ground((-1) ** (level - 1)))
        if level == 3:
            extra = Poly.from_list(list(reversed([1, I, -I, 1, 1, -I, I, 1])),
                                   X, domain=ZZ_I)
            mates.extend([extra, Poly.from_list(
                [conjugate(c) for c in extra.all_coeffs()], X, domain=ZZ_I)])

        target_p, target_q = p * dagger(p), q * dagger(q)
        transported = []
        for mate in mates:
            require(mate.TC() == 1 and mate * dagger(mate) == target_p,
                    f"An explicit P-mate failed at level {level}")
            companion = companion_transport(mate, level)
            require(companion.TC() == 1,
                    f"Companion normalization failed at level {level}")
            require(companion * dagger(companion) == target_q,
                    f"The Q-mate identity failed at level {level}")
            transported.append(tuple(companion.all_coeffs()))
        expected_count = 1 if level < 2 else 4 if level == 3 else 2
        require(len(mates) == len(set(transported)) == expected_count,
                f"Companion mate counts or distinctness failed at level {level}")
        cases.append({"k": level, "degree": p.degree(),
                      "normalized_P_mates": len(mates),
                      "distinct_normalized_Q_mates": len(set(transported)),
                      "recurrence_identity_passed": True,
                      "all_mate_identities_passed": True})
    return {
        "formula": "(-1)^k X^(2^k-1) H(-1/X)",
        "scope": "All displayed normalized base P-mates at levels 0 through 4; "
                 "exact Gaussian-integer polynomial identities.",
        "cases": cases, "mate_count": sum(case["normalized_P_mates"] for case in cases),
        "checks_passed": True,
    }


def replay_case(index: int) -> dict:
    case = CASES[index]
    try:
        completed = subprocess.run(
            [sys.executable, "-B", str(Path(__file__).resolve()), "--case", str(index)],
            check=True, capture_output=True, text=True, encoding="utf-8",
            timeout=CASE_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired as error:
        raise RuntimeError(f"Root-field case {case!r} exceeded "
                           f"{CASE_TIMEOUT_SECONDS} seconds; verification failed") from error
    except subprocess.CalledProcessError as error:
        raise RuntimeError(f"Root-field case {case!r} failed:\n{error.stderr}") from error
    actual = json.loads(completed.stdout)
    require(actual.get("status") == "PASS", f"Case {case!r} did not pass")
    require((actual.get("k"), actual.get("r"), actual.get("family")) == case,
            "A subprocess returned the wrong root-field case")
    return actual


def verify(*, write: bool = False) -> dict:
    versions = verify_versions()
    expected = None if write else json.loads(EXPECTED.read_text(encoding="utf-8"))
    cases = [replay_case(index) for index in range(len(CASES))]
    require(len(cases) == 9, "The arithmetic certificate must contain exactly nine cases")
    report = {
        "schema_version": 1,
        "software": versions,
        "scope": "Nine finite rational residual root fields; exact maximal orders, "
                 "prime decomposition, generated-order indices, and signatures. "
                 "These computations corroborate the uniform written proofs.",
        "case_timeout_seconds": CASE_TIMEOUT_SECONDS,
        "case_count": len(cases), "cases": cases,
        "companion_mate_transport": check_companion_mates(),
        "checks_passed": True,
    }
    if write:
        EXPECTED.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    else:
        require(report == expected,
                "Root-field replay differs from root_field_checks.json; review the "
                "computations before explicitly regenerating the expected file with --write")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true",
                        help="replace the expected JSON after every check passes")
    parser.add_argument("--case", type=int, choices=range(len(CASES)),
                        help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.case is not None:
        if args.write:
            parser.error("--case and --write cannot be combined")
        report = check_root_field(*CASES[args.case])
    else:
        report = verify(write=args.write)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
