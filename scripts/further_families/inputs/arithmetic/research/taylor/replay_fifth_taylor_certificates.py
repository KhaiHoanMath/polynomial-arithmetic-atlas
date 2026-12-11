"""Independent replay of the eight fifth-parameter Taylor sequences."""
from fractions import Fraction
from math import factorial, gcd, lcm, prod
from pathlib import Path
import json

from replay_taylor_certificates import check_factor, multiply, prime
from verify_two_prime_interval import verify as verify_prime_interval

if not __debug__:
    raise RuntimeError("Run without Python -O: assertions are proof checks.")

HERE = Path(__file__).resolve().parent


def coefficients(a, n):
    rational = [Fraction(prod(a + 5*k for k in range(j)),
                         5**j * factorial(j)) for j in range(n + 1)]
    denominator = lcm(*(q.denominator for q in rational))
    integer = [int(denominator*q) for q in rational]
    content = 0
    for value in integer:
        content = gcd(content, value)
    if integer[-1] < 0:
        content = -content
    return [value // content for value in integer]


def verify():
    data = json.loads((HERE / "fifth_taylor_certificates.json").read_text())
    values = [-4, -3, -2, -1, 1, 2, 3, 4]
    assert data["version"] == 1 and data["a_values"] == values
    assert data["cutoff"] == 128
    expected = {(a, n) for a in values for n in range(1, 128)}
    seen = set()
    norm_exceptions = []
    reducible = []
    local_steps = 0
    max_prime = 0
    for row in data["rows"]:
        a, n = row["a"], row["n"]
        assert (a, n) in expected and (a, n) not in seen
        seen.add((a, n))
        reconstructed = coefficients(a, n)
        assert row["coefficients"] == reconstructed
        factors = row["factors"]
        assert len(factors) == (2 if n == 2 and a in [-2, -1] else 1)
        if len(factors) == 2:
            reducible.append((a, n))
            assert [f["coefficients"] for f in factors] == [
                [-5, 3 if a == -2 else 2], [5, 1]]
        product = [1]
        for i, record in enumerate(factors):
            check_factor(record)
            product = multiply(product, record["coefficients"])
            local_steps += len(record["steps"])
            max_prime = max([max_prime] + [s["prime"] for s in record["steps"]])
            if record["norm"]["gcd"] != 1:
                norm_exceptions.append((a, n, i, record["norm"]["gcd"]))
        assert product == reconstructed
    assert seen == expected and len(seen) == 1016
    assert reducible == [(-2, 2), (-1, 2)]
    assert norm_exceptions == [(-2, 3, 0, 3)]
    cubic = coefficients(-2, 3)
    assert cubic == [-125, 50, 15, 8]
    extra = data["exceptional_cube_obstruction"]
    p, residue = extra["prime"], extra["root_residue"]
    assert p == 19 and residue == 9 and prime(p) and p % 3 == 1
    assert cubic[-1] % p and 0 < residue < p
    assert sum(c*pow(residue, j, p) for j, c in enumerate(cubic)) % p == 0
    derivative = sum(j*c*pow(residue, j-1, p)
                     for j, c in enumerate(cubic) if j) % p
    assert derivative == extra["derivative_residue"] == 3
    assert pow(residue, (p-1)//3, p) == extra["cube_character"] == 11
    prime_interval = verify_prime_interval()
    return {"all_checks_pass": True, "fifth_taylor_cases": len(seen),
            "irreducible_factors": len(seen) + len(reducible),
            "local_certificates": local_steps, "maximum_prime": max_prime,
            "reducible_base_cases": reducible, "norm_exceptions": norm_exceptions,
            "exceptional_cube_obstruction": extra,
            "prime_interval": prime_interval, "factorization_routine_used": False}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
