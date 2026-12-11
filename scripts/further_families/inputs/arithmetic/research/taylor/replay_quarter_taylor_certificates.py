"""Independent closed-product replay of all four quarter-parameter bridges."""
from fractions import Fraction
from math import factorial, gcd, lcm, prod
from pathlib import Path
import json

from replay_taylor_certificates import check_factor

if not __debug__:
    raise RuntimeError("Run without Python -O: assertions are proof checks.")

HERE = Path(__file__).resolve().parent


def coefficients(a, n):
    rational = [Fraction(prod(a + 4*k for k in range(j)),
                         4**j * factorial(j)) for j in range(n + 1)]
    denominator = lcm(*(q.denominator for q in rational))
    integer = [int(denominator*q) for q in rational]
    content = 0
    for value in integer:
        content = gcd(content, value)
    if integer[-1] < 0:
        content = -content
    return [value // content for value in integer]


def verify():
    data = json.loads((HERE / "quarter_taylor_certificates.json").read_text())
    assert data["version"] == 1 and data["a_values"] == [-3, -1, 1, 3]
    assert data["cutoff"] == 48
    expected = {(a, n) for a in [-3, -1, 1, 3] for n in range(1, 48)}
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
    assert seen == expected and len(seen) == 188
    assert exceptions == [(-1, 1, 2), (1, 1, 2)]
    assert coefficients(-1, 1) == [-4, 1]
    assert coefficients(1, 1) == [4, 1]
    return {"all_checks_pass": True, "quarter_taylor_cases": len(seen),
            "local_certificates": local_steps, "maximum_prime": max_prime,
            "norm_exceptions": exceptions, "factorization_routine_used": False}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
