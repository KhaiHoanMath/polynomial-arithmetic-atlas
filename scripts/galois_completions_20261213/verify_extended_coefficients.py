#!/usr/bin/env python3
"""Reconstruct the Meixner square-fiber input in FLINT, independently of SymPy.

For each degree 14, 16, 18, 20, compare the centered recurrence with the
defining finite sum, construct the uniquely forced monic square root, and
check every stored remainder coefficient up to a nonzero rational scalar.
The companion source replay verifies the resultants and Bezout identities.
"""
from __future__ import annotations

import importlib.util
import json
from math import comb
from pathlib import Path
import sys

from flint import fmpq_mpoly_ctx


def main() -> None:
    if sys.flags.optimize:
        raise ValueError("assertions must be enabled")
    certificate = Path(sys.argv[1]).resolve()
    spec = importlib.util.spec_from_file_location(
        "source_replay", certificate.with_name("replay_extended_certificates.py"))
    replay = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(replay)
    records = json.loads(certificate.read_text())
    assert len(records) == 4 and {r["degree"] for r in records} == {14, 16, 18, 20}
    ring = fmpq_mpoly_ctx.get(["a", "t", "z"])
    a, t, z = ring.gens()
    zero = ring.from_dict({})
    one = ring.from_dict({(0, 0, 0): 1})

    def coefficient(poly, degree):
        return ring.from_dict({(i, j, 0): value
                               for (i, j, k), value in poly.to_dict().items()
                               if k == degree})

    def parse(text):
        return replay.parse_polynomial(text, {"a": a, "t": t},
                                       lambda n: ring.from_dict({(0, 0, 0): n}))

    count = 0
    for record in records:
        n = record["degree"]
        previous, current = zero, one
        for r in range(n):
            previous, current = current, (
                (z - (n - 1 - 2*r)*t)*current
                + r*(a+r-1)*(1-t*t)*previous)

        # Evaluate the independent defining sum in the same rational polynomial
        # ring, using products for falling and rising factorials.
        y, p = (z-a-(a+n-1)*t)/2, (t+1)/2
        falling = [one]
        for j in range(n):
            falling.append(falling[-1]*(y-j))
        raw = zero
        for j in range(n+1):
            rising = one
            for k in range(n-j):
                rising *= a+j+k
            raw += comb(n, j)*falling[j]*rising*p**(n-j)
        assert current == 2**n*raw, (n, "finite sum differs from centered recurrence")

        m = n//2
        root = z**m
        for j in range(1, m+1):
            root += coefficient(current-root*root, n-j)/2*z**(m-j)
        remainder = current-root*root
        assert all(k < m for _, _, k in remainder.to_dict()), (n, "square-root matching failed")
        nonzero = [j for j in range(m-1, -1, -1) if coefficient(remainder, j) != zero]
        stored = record["remainder_coefficients"]
        assert [j for j, _ in stored] == nonzero[:len(stored)]
        for degree, expression in stored:
            actual, recorded = coefficient(remainder, degree), parse(expression)
            assert actual != zero and recorded != zero
            key, value = next(iter(recorded.to_dict().items()))
            scalar = actual.to_dict().get(key, 0)/value
            assert scalar != 0 and actual == scalar*recorded, (n, degree, "necessary coefficient mismatch")
            count += 1
        print(f"n={n}: defining sum, recurrence, forced square root and {len(stored)} necessary coefficients verified")
    print(f"Verified all {count} stored necessary coefficients in four extended degrees.")


if __name__ == "__main__":
    main()
