"""Check compatibility of the finite computations with one another and the stated bounds.

The analytic inequalities and group deductions remain mathematical inputs.
Only finite endpoint arithmetic, tables and scope coverage are checked here.
"""
from fractions import Fraction as Q
import json
from math import gcd
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LIMIT = 1 << 20


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def check_hahn():
    """Compare the two independent bounded group arguments, including their exceptions."""
    base = "scout/certificates/"
    sieve = read(base + "hahn_prime_bridge.json")
    bounds = read("computations/hahn_prime_bridge_results.json")
    assert sieve["cutoff"] == LIMIT
    assert len(sieve["shapes"]) == len(bounds) == 14
    for r, (row, other) in enumerate(zip(sieve["shapes"], bounds)):
        assert row["r"] == other["shape"] == r
        assert row["successes"] == other["large_finite_successes"]
        last = LIMIT - 2 * r - 2
        assert other["last_degree"] == last
        assert row["successes"] + len(row["exceptions"]) == last - 1
        supplement = other["prime_cycle_exceptions_resolved"] + other["remaining_small_cases"]
        assert sorted(x["n"] for x in supplement) == row["exceptions"]

    left = read("computations/hahn_small_group_certificates.json")
    right = read(base + "hahn_small_certificates.json")
    assert len(left) == 54 and len(right) == 345
    assert {(x["r"], x["n"]) for x in left} == {
        (y["r"], y["n"]) for y in right if y["modular"]}
    assert sum(len(x["witnesses"]) for x in left) == 95
    assert sum(len(y["modular"]) for y in right) == 72

    # For the last tail, one table removes the content 405². The other
    # retains it. Compare coefficients before any modular reduction.
    first = read("computations/arithmetic_hahn_half_certificates.json")
    second = read(base + "hahn_half_uniform_tail_certificates.json")["tails"]
    for h, a, b in zip((4, 6, 8, 10), first, second, strict=True):
        assert a["tail"] == b["tail"] == h
        assert a["folded_scaled_coefficients"] == b["F_numerator_coefficients_ascending_w"]
        assert a["folded_common_denominator"] == b["F_denominator_coefficients_ascending_n"]
        factor = 405**2 if h == 10 else 1
        assert [factor * x for x in a["D_coefficients"]] == b[
            "discriminant_numerator_coefficients_ascending_n"]


def check_laguerre():
    sieve = read("root/half_band_prime_bridge.json")
    assert sieve["cutoff"] == LIMIT
    assert [r["a"] for r in sieve["shapes"]] == list(range(-35, 92, 2))
    assert sieve["total_cases"] == 64 * (LIMIT - 5)
    assert sieve["exceptions"] == sum(len(r["exceptions"]) for r in sieve["shapes"]) == 511
    assert sieve["successes"] + sieve["exceptions"] == sieve["total_cases"]
    data = read("q_orthogonal/half_band_radical_certificates.json")
    mixed = data["mixed_newton_certificates"]
    assert len(mixed) == 113 and all(r["u"] < 0 and r["n"] <= 38 and r["q"] % 2 for r in mixed)
    assert len(data["kummer_frobenius_certificates"]) == 887


def check_taylor():
    shapes = {(a, b) for b in (3, 4, 5) for a in range(1-b, b) if gcd(a, b) == 1}
    small = read("combinatorial/taylor_small_seed_certificates.json")["seed_table"]
    assert len(small) == len(shapes) == 16
    assert {(r["a"], r["b"]) for r in small} == shapes
    for row in small:
        assert [r["n"] for r in row["degrees"]] == [1, 2, 3, 4]
    intervals = read("root/taylor_prime_chains.json")
    assert intervals["start"] == 65 and intervals["analytic_threshold"] == 10**12
    assert len(intervals["chains"]) == 16 and len(intervals["primality_certificates"]) == 5251
    assert sum(len(c["rows"]) for c in intervals["chains"]) == 951
    for chain in intervals["chains"]:
        assert chain["rows"][0]["lo"] == 65 and chain["rows"][-1]["hi"] >= 10**12 - 1
        assert all(r["type"] in {"coprime-single", "triple"} for r in chain["rows"])

    # The residue classes in the infinite-range argument are different for
    # the two signs of a. Check each congruence for a complete period.
    table = [(3, 9, 18, [1, 1, 11, 5]), (4, 8, 24, [1, 19, 5, 7]),
             (5, 25, 150, [1, 1, 53, 77, 103, 7, 29, 59])]
    for b, modulus, period, residues in table:
        numerators = sorted(a for a, den in shapes if den == b)
        for a, rho in zip(numerators, residues, strict=True):
            c = 2 if a % 2 and b % 2 else 1
            assert gcd(rho, period) == 1 and (c * rho - a - b) % modulus == 0
            step = c * period // b
            assert step * b == c * period
            assert all(gcd((c*rho-a)//b + t*step, 6*b) == 1
                       for t in range(6*b // gcd(6*b, step)))
            assert period / Q(b, 8*c) <= 480


def exp_bounds(x):
    """Bound exp(x) by an exact partial sum and a geometric majorant of its tail."""
    assert 0 < x < 28
    term = total = Q(1)
    for i in range(1, 81):
        term *= x / i
        total += term
    return total, total + term * x / (81 - x)


def check_prime_estimates():
    # The estimates of Ramaré and Rumely apply to the maximum up to x.
    assert (2 * Q("2.072"))**2 * Q(5, 4) < 25
    assert 5 * 20 * 10 <= 1024
    assert 2 * Q("0.004560") * Q(5, 4) < Q(1, 20)
    # Rational bounds for the six logarithms in the complementary-cycle proof.
    L = Q("27.6")
    assert exp_bounds(L)[1] < 10**12 < exp_bounds(Q("27.7"))[0]
    for value, bound in ((Q(35,8), "1.48"), (480, "6.18"),
                         (480*23, "9.36"), (480000, "13.09")):
        assert value < exp_bounds(Q(bound))[0]
    assert (L - Q("3.25")) / (L + Q("1.48")) > Q("0.83")
    assert 2*L / (4*(L - Q("9.36"))) < Q("0.76")
    assert 2*L / (6*(L - Q("13.09"))) < Q("0.64")
    assert 2*L / (32*(L/2 - Q("6.18"))) < Q("0.23")
    assert Q("27.7") * (Q(1, 10**6) + Q(214, 10**12)) < Q("0.01")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. These checks use assertions.")
    check_hahn()
    check_laguerre()
    check_taylor()
    check_prime_estimates()
    print("PASS: Hahn agreement, finite ranges, Taylor residue classes and prime-bound margins.")
