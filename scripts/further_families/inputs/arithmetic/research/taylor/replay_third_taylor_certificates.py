"""Exact replay of the four third-parameter Taylor sequences.

The coefficient recurrence used by the generator is not used here.  A closed
rising-factorial product reconstructs every primitive integer polynomial.
Newton polygons, complete modular factorizations, and all prime norm valuations
are checked by the independently written common Taylor replay helpers.
No polynomial or integer factorization routine is used.
"""
from fractions import Fraction
from math import factorial, gcd, lcm, prod
from pathlib import Path
import json

from replay_taylor_certificates import check_factor

if not __debug__:
    raise RuntimeError("Run without Python -O: assertions are proof checks.")

HERE = Path(__file__).resolve().parent


def coefficients(a, n):
    rational = [Fraction(prod(a + 3*k for k in range(j)),
                         3**j * factorial(j)) for j in range(n + 1)]
    denominator = lcm(*(q.denominator for q in rational))
    integer = [int(denominator*q) for q in rational]
    content = 0
    for value in integer:
        content = gcd(content, value)
    if integer[-1] < 0:
        content = -content
    return [value // content for value in integer]


def verify():
    data = json.loads((HERE / "third_taylor_certificates.json").read_text())
    assert data["version"] == 1 and data["a_values"] == [-2, -1, 1, 2]
    cutoffs = {-2: 25, -1: 25, 1: 40, 2: 80}
    assert data["cutoffs"] == {str(a): n for a, n in cutoffs.items()}
    expected = {(a, n) for a, bound in cutoffs.items()
                for n in range(1, bound)}
    seen = set()
    exceptions = []
    local_steps = 0
    max_prime = 0
    for row in data["rows"]:
        a, n = row["a"], row["n"]
        assert (a, n) in expected and (a, n) not in seen
        seen.add((a, n))
        record = row["factor"]
        assert record["coefficients"] == coefficients(a, n)
        check_factor(record)
        local_steps += len(record["steps"])
        max_prime = max([max_prime] + [s["prime"] for s in record["steps"]])
        if record["norm"]["gcd"] != 1:
            exceptions.append((a, n, record["norm"]["gcd"]))
    assert seen == expected and len(seen) == 166
    assert exceptions == [(-2, 2, 2), (-2, 3, 2), (-1, 2, 2)]
    # Degree-two root norms are negative, which rules out a square in their
    # quadratic root fields.  The remaining cubic square obstruction is
    # resolved by one additional exact, independently checked factor proof.
    assert coefficients(-2, 2) == [-9, 6, 1]
    assert coefficients(-1, 2) == [-9, 3, 1]
    cubic = coefficients(-2, 3)
    assert cubic == [-81, 54, 9, 4]
    square_coefficients = [0] * 7
    square_coefficients[::2] = cubic
    extra = data["exceptional_square_certificate"]
    assert extra["coefficients"] == square_coefficients
    check_factor(extra)
    assert [(s["type"], s["prime"]) for s in extra["steps"]] == [
        ("newton", 3), ("modular", 19)]
    return {"all_checks_pass": True, "third_taylor_cases": len(seen),
            "local_certificates": local_steps, "maximum_prime": max_prime,
            "norm_exceptions": exceptions, "tiny_square_certificate": True,
            "factorization_routine_used": False}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
