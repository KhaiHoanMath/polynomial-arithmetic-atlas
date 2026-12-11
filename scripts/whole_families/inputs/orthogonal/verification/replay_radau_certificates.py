"""Replay the complete Gauss-Radau finite proof without a factoring oracle.

Construct J_n from the Legendre three-term recurrence and
2X J_n = P_(n+1)(2X+1)-P_n(2X+1), independently of the coefficient
formula used by the generator.  Check supplied modular factors using Rabin's
criterion; check every exact integer inequality and exhaustive coverage.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

from flint import nmod_poly

if not __debug__:
    raise RuntimeError("Certificate verification requires assertions; run Python without -O.")


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def prime_divisors(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def shifted_jacobi_sequence(nmax):
    """Yield (n,J_n) using integral shifted-Legendre recurrence."""
    previous, current = [1], [1, 2]
    yield 0, [1]
    for n in range(1, nmax + 1):
        numerator = [(2 * n + 1) * a for a in current] + [0]
        for j, a in enumerate(current):
            numerator[j + 1] += 2 * (2 * n + 1) * a
        for j, a in enumerate(previous):
            numerator[j] -= n * a
        assert all(a % (n + 1) == 0 for a in numerator)
        following = [a // (n + 1) for a in numerator]
        difference = following[:]
        for j, a in enumerate(current):
            difference[j] -= a
        assert difference[0] == 0 and all(a % 2 == 0 for a in difference)
        coeff = [a // 2 for a in difference[1:]]
        assert len(coeff) == n + 1 and coeff[-1] > 0
        assert sum((-1) ** j * a for j, a in enumerate(coeff)) == (-1) ** n
        yield n, coeff
        previous, current = current, following


def rabin(g, p):
    d = g.degree()
    assert d >= 1 and int(g[d]) == 1
    x = nmod_poly([0, 1], p) % g
    checkpoints = {d // q for q in prime_divisors(d)}
    z = x
    for k in range(1, d + 1):
        z = z.pow_mod(p, g)
        if k in checkpoints:
            assert g.gcd(z - x).degree() == 0
    assert z == x


def check_modular(coeff, row):
    n = row["n"]
    assert len(coeff) == n + 1
    assert hashlib.sha256(json.dumps(coeff, separators=(",", ":")).encode()).hexdigest() == row["coefficient_sha256"]
    candidates = set(range(1, n // 2 + 1))
    for step in row["steps"]:
        p = step["prime"]
        assert is_prime(p) and coeff[-1] % p
        f = nmod_poly(coeff, p)
        assert f.gcd(f.derivative()).degree() == 0
        product = nmod_poly([step["leading_coefficient"]], p)
        degrees = []
        possible = {0}
        for factor in step["factors"]:
            g = nmod_poly(factor, p)
            rabin(g, p)
            product *= g
            degrees.append(g.degree())
            possible |= {d + g.degree() for d in possible}
        assert degrees == step["factor_degrees"] and product == f
        candidates &= possible
        assert sorted(candidates) == step["remaining_degrees"]
    assert not candidates and row["certified"] is True


def check_criterion(row):
    n = row["n"]
    m, delta = divmod(n, 2)
    S, M = 2 * n + 2, m + 3
    J = isqrt(S) + (isqrt(S) ** 2 < S)
    A, D = (n, n + 1) if delta else (1, 1)
    assert all(row[key] == value for key, value in zip(("m", "delta", "S", "M", "J", "A", "D"), (m, delta, S, M, J, A, D)))
    assert m >= 12
    assert 4 ** n * m > 108 * (m + 1) ** 2 * S ** 2 * (n + 1) ** 8 * A ** 2 * D ** 2 * 3 ** (2 * (M + J))


def replay(path):
    report = json.loads(Path(path).read_text())
    compact = report["finite_range_n"] == [1, 279]
    if compact:
        assert report["tail_from_m"] == 140
        # Exact rational lower sums for exp, proving the upper log bounds
        # used at m=140 in the analytic tail proof.
        def exp_lower(q, terms=30):
            total = term = Fraction(1)
            for k in range(1, terms + 1):
                term *= q / k
                total += term
            return total
        assert Fraction(95, 8) ** 2 > 141
        assert exp_lower(Fraction(11, 10)) > 3
        assert exp_lower(Fraction(152, 25)) > 432
        assert exp_lower(Fraction(124, 25)) > 142
        upper = (3 + 2 * Fraction(95, 8)) * Fraction(11, 10)
        upper += Fraction(76, 25) + Fraction(62, 25) + Fraction(124, 25)
        assert upper == Fraction(7981, 200) < 40
        finite_last = 279
    else:
        assert report["finite_range_n"] == [1, 699] and report["tail_from_m"] == 350
        base = report["tail_base_comparison"]
        lhs = 16 ** 350 * 350
        rhs = 108 * 2 ** 16 * 351 ** 16 * 3 ** 784
        assert int(base["lhs"]) == lhs and int(base["rhs"]) == rhs
        assert rhs < 2 ** 1401 < 2 ** 1408 < lhs
        finite_last = 699
    seen = set()
    for row in report.get("criterion_cases", []):
        assert row["n"] not in seen
        seen.add(row["n"])
        check_criterion(row)
    for row in report.get("eisenstein_cases", []):
        n, p = row["n"], row["prime"]
        assert n not in seen and n >= 2 and is_prime(p)
        assert p == (n if n % 2 else n + 1)
        assert row["type"] == ("central shift" if n % 2 else "endpoint shift")
        seen.add(n)
    modular = {row["n"]: row for row in report["modular_cases"]}
    assert len(modular) == len(report["modular_cases"])
    linear = {row["n"]: row for row in report["linear_cases"]}
    assert linear == {1: {"n": 1, "coefficients": [2, 3]}}
    for n, coeff in shifted_jacobi_sequence(max(modular)):
        if n in linear:
            assert n not in seen and coeff == linear[n]["coefficients"]
            seen.add(n)
        if n in modular:
            assert n not in seen
            seen.add(n)
            check_modular(coeff, modular[n])
        if n and n % 100 == 0:
            print(f"Verified through n={n}", flush=True)
    assert seen == set(range(1, finite_last + 1))
    print(json.dumps({"file": str(path), "all_checks_pass": True,
        "finite_indices": len(seen), "criterion_cases": len(report.get("criterion_cases", [])),
        "eisenstein_cases": len(report.get("eisenstein_cases", [])),
        "modular_cases": len(modular), "linear_cases": len(linear)}, indent=2), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate")
    args = parser.parse_args()
    replay(args.certificate)
