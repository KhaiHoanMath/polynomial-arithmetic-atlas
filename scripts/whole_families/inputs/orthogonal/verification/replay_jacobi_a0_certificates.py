"""Verify the complete Jacobi a=1..5,b=0 certificate files.

No factorization oracle is called. Input polynomials are reconstructed by
the Legendre recurrence followed by exact Christoffel transforms.
"""
import argparse
import json
from fractions import Fraction
from math import comb, prod
from pathlib import Path

from replay_radau_certificates import check_modular, is_prime, prime_divisors

if not __debug__:
    raise RuntimeError("Certificate verification requires assertions; run Python without -O.")


def legendre_sequence(nmax):
    previous = [1]
    yield 0, previous
    if nmax == 0:
        return
    current = [1, 2]
    yield 1, current
    for n in range(1, nmax):
        numerator = [(2 * n + 1) * a for a in current] + [0]
        for j, a in enumerate(current):
            numerator[j + 1] += 2 * (2 * n + 1) * a
        for j, a in enumerate(previous):
            numerator[j] -= n * a
        assert all(a % (n + 1) == 0 for a in numerator)
        following = [a // (n + 1) for a in numerator]
        yield n + 1, following
        previous, current = current, following


def christoffel_lift(sequence, a):
    """Lift parameter a to a+1 using an exact contiguous Jacobi identity."""
    previous = None
    for k, current in sequence:
        if previous is None:
            assert k == 0
            previous = current
            continue
        n = k - 1
        difference = [(n + 1) * value for value in current]
        for j, value in enumerate(previous):
            difference[j] -= (n + a + 1) * value
        divisor = 2 * n + a + 2
        assert difference[0] == 0 and all(value % divisor == 0 for value in difference)
        coeff = [value // divisor for value in difference[1:]]
        assert len(coeff) == n + 1 and coeff[-1] > 0
        assert sum((-1) ** j * value for j, value in enumerate(coeff)) == (-1) ** n
        yield n, coeff
        previous = current


def jacobi_sequence(a, nmax):
    sequence = legendre_sequence(nmax + a)
    for previous_a in range(a):
        sequence = christoffel_lift(sequence, previous_a)
    return sequence


def central_data(a, m, delta):
    # Explicit factored formulas, independently of the generator's sum.
    table = {
        1: [(1, 1), (2 * m + 1, 2 * (m + 1))],
        2: [(1, m + 1), (2 * (2 * m + 1), 2 * (m + 1))],
        3: [(1 - 2 * m, m + 1), (2 * (2 * m + 1) * (m + 3), 2 * (m + 1) * (m + 2))],
        4: [(-2 * (2 * m * m + 5 * m - 1), (m + 1) * (m + 2)),
            (8 * (2 * m + 1), 2 * (m + 1) * (m + 2))],
        5: [(-2 * (2 * m * m + 11 * m - 1), (m + 1) * (m + 2)),
            (2 * (2 * m + 1) * (15 - 3 * m - 2 * m * m), 2 * (m + 1) * (m + 2) * (m + 3))],
    }
    return table[a][delta]


def check_criterion(a, row, primes):
    n = row["n"]
    m, delta = divmod(n, 2)
    M, S = m + a + 2, 2 * n + a + 1
    T = prod(n + j for j in range(1, a + 1))
    B = comb(n + a, a)
    A, D = central_data(a, m, delta)
    Z = 1
    for p in primes:
        if p > M:
            break
        power = 1
        while power * p <= S:
            power *= p
        Z *= power
    W = prod(p for p in prime_divisors(T * abs(A)) if p > M)
    for key, value in {"m": m, "delta": delta, "M": M, "S": S,
        "B": B, "A": A, "D": D, "W": W}.items():
        assert row[key] == value
    assert int(row["T"]) == T and int(row["Z"]) == Z and A != 0
    assert m >= 2 * a + 10
    assert (a + 1) ** (2 * a + 2) * 4 ** n * A ** 2 > 64 * (2 * a + 1) ** (2 * a + 1) * m * B ** 2 * D ** 2 * Z ** 2 * W ** 2


def check_uniform_tail_base():
    def exp_lower(q, terms=100):
        total = term = Fraction(1)
        for k in range(1, terms + 1):
            term *= q / k
            total += term
        return total
    for a in range(1, 6):
        assert 144 * (a + 1) ** (2 * a + 2) > (2 * a + 1) ** (2 * a + 1)
    assert 32 ** 2 > 1002
    assert exp_lower(Fraction(11, 10)) > 3
    assert exp_lower(Fraction(19)) > 1536 * 3 ** 10
    assert exp_lower(Fraction(7)) > 1000
    upper = 71 * Fraction(11, 10) + 19 + Fraction(27, 2) * 7
    assert upper == Fraction(958, 5) < Fraction(2000, 7)


def replay(path):
    report = json.loads(Path(path).read_text())
    a = report["a"]
    assert 1 <= a <= 5 and report["finite_range_n"] == [1, 1999] and report["tail_from_m"] == 1000
    check_uniform_tail_base()
    primes = [p for p in range(2, 2000) if is_prime(p)]
    seen = set()
    for row in report["criterion_cases"]:
        assert row["n"] not in seen
        seen.add(row["n"])
        check_criterion(a, row, primes)
    modular = {row["n"]: row for row in report["modular_cases"]}
    assert len(modular) == len(report["modular_cases"])
    linear = {row["n"]: row for row in report["linear_cases"]}
    assert linear == {1: {"n": 1, "coefficients": [a + 1, a + 2]}}
    for n, coeff in jacobi_sequence(a, max(modular)):
        if n in linear:
            assert n not in seen and coeff == linear[n]["coefficients"]
            seen.add(n)
        if n in modular:
            assert n not in seen
            seen.add(n)
            check_modular(coeff, modular[n])
        if n and n % 100 == 0:
            print(f"a={a}: verified through n={n}", flush=True)
    assert seen == set(range(1, 2000))
    print(json.dumps({"file": str(path), "a": a, "all_checks_pass": True,
        "finite_indices": len(seen), "linear_cases": 1,
        "criterion_cases": len(report["criterion_cases"]),
        "modular_cases": len(modular)}, indent=2), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificates", nargs="+")
    args = parser.parse_args()
    for path in args.certificates:
        replay(path)
