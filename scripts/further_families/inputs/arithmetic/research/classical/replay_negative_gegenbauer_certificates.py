#!/usr/bin/env python3
"""Replay every low-degree negative-half Gegenbauer certificate.

Input coefficients come from the integer three-term recurrence, independently
of the generator's Pochhammer formula. Modular factors are checked by Rabin;
middle factors are reconstructed as exact Möbius transforms of cyclotomic
polynomials, whose irreducibility is the classical cyclotomic theorem.
No factorization routine is used.
"""

import json
from functools import lru_cache, reduce
from math import gcd
from pathlib import Path

from flint import fmpz_poly
from replay_gegenbauer_certificates import check_explicit_modular, recurrence_coefficients


def primitive(coeff):
    content = reduce(gcd, coeff)
    if coeff[-1] < 0:
        content = -content
    return [a // content for a in coeff]


@lru_cache(None)
def cyclotomic(n):
    f = fmpz_poly([-1] + [0] * (n - 1) + [1])
    for d in range(1, n):
        if n % d == 0:
            divisor = cyclotomic(d)
            assert f % divisor == 0
            f //= divisor
    return f


def mobius_cyclotomic(n):
    phi = cyclotomic(n)
    degree = phi.degree()
    minus = fmpz_poly([-1, 1])
    plus = fmpz_poly([1, 1])
    f = sum((int(a) * plus ** j * minus ** (degree - j)
             for j, a in enumerate(phi)), fmpz_poly())
    assert f.degree() == degree
    return primitive(list(map(int, f)))


def replay():
    path = Path(__file__).with_name("negative_gegenbauer_finite_certificates.json")
    report = json.loads(path.read_text())
    assert report["r_range"] == [1, 13]
    seen = set()
    counts = {"modular": 0, "mobius_cyclotomic": 0}
    reducible = []
    for row in report["rows"]:
        r, n = row["r"], row["n"]
        assert 1 <= r <= 13 and 2 <= n < 2 * r
        assert (r, n) not in seen
        seen.add((r, n))
        coeff = primitive(recurrence_coefficients(-r, n))
        assert coeff == row["coefficients"]
        method = row["method"]
        counts[method] += 1
        if method == "modular":
            assert n not in (r - 1, r)
            check_explicit_modular(coeff, row)
        else:
            assert n in (r - 1, r)
            if n == r:
                orders = [d for d in range(3, 2 * r + 1)
                          if 2 * r % d == 0 and r % d != 0]
            else:
                orders = [d for d in range(3, r + 1) if r % d == 0]
            assert orders == row["orders"]
            factors = [mobius_cyclotomic(d) for d in orders]
            assert sorted(factors) == sorted(row["factors"])
            product = fmpz_poly([1])
            for f in factors:
                product *= fmpz_poly(f)
            assert list(map(int, product)) == coeff
            if len(factors) > 1:
                reducible.append([r, n])
    expected = {(r, n) for r in range(1, 14) for n in range(2, 2 * r)}
    assert seen == expected and len(seen) == 156
    assert counts == {"modular": 133, "mobius_cyclotomic": 23}
    assert reducible == [[6, 5], [6, 6], [8, 7], [9, 8], [9, 9],
                         [10, 9], [10, 10], [12, 11], [12, 12]]
    return {"negative_gegenbauer_cases": len(seen), **counts,
            "reducible_indices": reducible, "verified": True,
            "factorization_routine_used": False}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python's -O option.")
    print(json.dumps(replay()))
