#!/usr/bin/env python3
"""Exact checks of the finite identities in the Littlewood probability proof.

The uniform theorem is proved in the accompanying Markdown note. This program
checks exact sign counts and the covariance constant; it infers no asymptotic
irreducibility statement from a finite range.
"""
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import json


def divides_quadratic(coeffs, middle, constant=1):
    """Test x^2 + middle*x + constant by exact integer remainder."""
    rem = list(coeffs)
    for j in range(len(rem) - 1, 1, -1):
        lead = rem[j]
        rem[j] = 0
        rem[j - 1] -= middle * lead
        rem[j - 2] -= constant * lead
    return rem[0] == rem[1] == 0


records = []
sign_vectors = 0
for n in range(1, 15):
    length = n + 1
    counts = {"plus_one": 0, "minus_one": 0, "linear_union": 0,
              "linear_intersection": 0, "phi3": 0, "phi4": 0,
              "phi6": 0, "phi3_phi6_intersection": 0}
    for coeffs in product((-1, 1), repeat=length):
        sign_vectors += 1
        plus = sum(coeffs) == 0
        minus = sum((-1) ** j * a for j, a in enumerate(coeffs)) == 0
        three = divides_quadratic(coeffs, 1)
        four = divides_quadratic(coeffs, 0)
        six = divides_quadratic(coeffs, -1)
        for name, yes in (("plus_one", plus), ("minus_one", minus),
                          ("linear_union", plus or minus),
                          ("linear_intersection", plus and minus),
                          ("phi3", three), ("phi4", four), ("phi6", six),
                          ("phi3_phi6_intersection", three and six)):
            counts[name] += int(yes)
    if n % 2:
        m = length // 2
        each = comb(2 * m, m)
        overlap = comb(m, m // 2) ** 2 if m % 2 == 0 else 0
        assert counts["plus_one"] == counts["minus_one"] == each
        assert counts["linear_intersection"] == overlap
        assert counts["linear_union"] == 2 * each - overlap
    else:
        assert counts["linear_union"] == 0
        assert counts["phi4"] == 0
        assert counts["phi3_phi6_intersection"] == 0
        if length % 3:
            assert counts["phi3"] == counts["phi6"] == 0
        else:
            q = length // 3
            franel = sum(comb(q, j) ** 3 for j in range(q + 1))
            assert counts["phi3"] == counts["phi6"] == franel
    records.append({"degree": n, "sample_space": 2 ** length, **counts})

# The walk whose return probability is the normalized Franel number.
steps = [(b1 - b3, b2 - b3) for b1, b2, b3 in product((0, 1), repeat=3)]
mean = [sum(Fraction(s[j], 8) for s in steps) for j in range(2)]
covariance = [[sum(Fraction(s[i] * s[j], 8) for s in steps)
               for j in range(2)] for i in range(2)]
assert mean == [0, 0]
assert covariance == [[Fraction(1, 2), Fraction(1, 4)],
                      [Fraction(1, 4), Fraction(1, 2)]]
determinant = covariance[0][0] * covariance[1][1] - covariance[0][1] ** 2
assert determinant == Fraction(3, 16)
assert steps.count((0, 0)) == 2
for s in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)):
    assert steps.count(s) == 1

report = {
    "status": "passed",
    "sign_vectors_enumerated": sign_vectors,
    "records": records,
    "walk_covariance": [[str(v) for v in row] for row in covariance],
    "walk_covariance_determinant": str(determinant),
    "logical_scope": "Exact finite count and constant checks only; uniform proof is in the companion note.",
}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"status": report["status"],
                  "sign_vectors_enumerated": sign_vectors,
                  "degree_range": [1, 14],
                  "covariance_determinant": str(determinant),
                  "report": str(target)}))
