#!/usr/bin/env python3
"""Exact, standard-library verification of the finite Laguerre norm claims.

No polynomial irreducibility routine or numerical approximation is used.
The infinite ranges are treated by Bertrand's theorem in the companion note.
Run with --write to replace half_integral_norm_certificates.json.
"""

import argparse
import json
from functools import reduce
from math import gcd
from pathlib import Path


def factor(n):
    assert n >= 1
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def valuations(u, n):
    out = {2: -n}
    for j in range(1, n + 1):
        for p, e in factor(abs(2 * u + 2 * j + 1)).items():
            out[p] = out.get(p, 0) + e
    return dict(sorted(out.items()))


def make_row(u, n):
    v = valuations(u, n)
    return {"u": u, "n": n, "valuations": v,
            "gcd": reduce(gcd, (abs(e) for e in v.values()))}


def verify():
    positive = [make_row(u, n) for u in range(1, 46)
                for n in range(1, u + 1)]
    assert len(positive) == 1035
    assert all(row["gcd"] == 1 for row in positive)
    no_unit = [(r["u"], r["n"]) for r in positive
               if all(abs(e) != 1 for e in r["valuations"].values())]
    assert no_unit == [(11, 2)]
    assert valuations(11, 2) == {2: -2, 3: 3, 5: 2}

    negative = [make_row(-k, n) for k in range(2, 19)
                for n in range(1, 3 * k - 2)]
    assert len(negative) == 459
    exceptional = []
    for row in negative:
        k = -row["u"]
        expected = 2 if row["n"] == 2 * k - 2 else 1
        assert row["gcd"] == expected, row
        if expected == 2:
            exceptional.append((row["u"], row["n"]))
    assert len(exceptional) == 17
    return {"description": "Prime valuations of 2^(-n) times product(2u+2j+1,j=1..n)",
            "positive": positive, "negative": negative,
            "positive_count": 1035, "negative_count": 459,
            "negative_gcd_two_cases": exceptional}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = verify()
    path = Path(__file__).with_name("half_integral_norm_certificates.json")
    if args.write:
        path.write_text(json.dumps(data, indent=2) + "\n")
    elif path.exists():
        saved = json.loads(path.read_text())
        assert saved == json.loads(json.dumps(data))
    print("Verified 1,035 positive-band norms (gcd 1) and 459 negative-band norms "
          "(gcd 2 exactly in the 17 cases n=-2u-2; gcd 1 otherwise).")
