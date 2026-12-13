"""Exact Odlyzko-table certificate for the dyadic tame-three lemma.

The theorem and group-theoretic elimination are in
dyadic_tame_three_lemma.md. This file verifies every rational-power
comparison and exhausts every inertia/degree pair in its finite table.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def verify():
    rows = [
        (F(13, 3), 600, 20329),
        (F(403, 96), 200, 18379),
        (F(273, 64), 300, 19237),
        (F(1651, 384), 400, 19742),
        (F(611, 144), 260, 18955),
        (F(1235, 288), 360, 19567),
        (F(4979, 1152), 480, 20023),
    ]
    certificates = []
    for exponent, degree, bound_milli in rows:
        assert F(bound_milli, 1000)**exponent.denominator > 2**exponent.numerator
        certificates.append({
            "exponent_numerator": exponent.numerator,
            "exponent_denominator": exponent.denominator,
            "Odlyzko_degree_row": degree,
            "lower_bound_numerator": bound_milli,
            "lower_bound_denominator": 1000,
        })
    residual = []
    inertia_orders = []
    for odd in (1, 3):
        for a in range(10):
            h = odd*2**a
            if h >= 600:
                continue
            inertia_orders.append(h)
            exponent = F(13, 3)*(1-F(1, h))
            cutoffs = [degree for _, degree, milli in rows
                       if F(milli, 1000)**exponent.denominator > 2**exponent.numerator]
            cutoff = min(cutoffs)
            for degree in range(272, cutoff):
                if degree % h == 0 and degree & (degree-1):
                    residual.append([h, degree, cutoff])
    assert residual == [[128,384,400], [96,288,360],
                        [192,384,480], [384,384,480]]
    assert sorted({x[1] for x in residual}) == [288, 384]
    assert 288 == 9*32 and 384 == 3*128
    assert (3**2-1)*(3**2-3) == 48 and 48 % 32 != 0
    assert 2 % 128 != 0
    return {
        "status": "passed",
        "sources": [
            "https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.table2",
            "https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.tables.txt",
        ],
        "strict_rational_power_inequalities": certificates,
        "inertia_orders_exhausted": sorted(inertia_orders),
        "residual_inertia_degree_cutoff_triples": residual,
        "group_theoretic_elimination": {
            "order_288": "C3^2 would require a faithful Sylow 2 action of order 32 in GL2(3), whose order is 48.",
            "order_384": "C3 would require a faithful Sylow 2 action of order 128 in Aut(C3), whose order is 2.",
        },
    }


if __name__ == "__main__":
    result = verify()
    print(json.dumps(result, indent=2))
    Path(__file__).with_name("dyadic_tame_three_checks.json").write_text(
        json.dumps(result, indent=2)+"\n")
