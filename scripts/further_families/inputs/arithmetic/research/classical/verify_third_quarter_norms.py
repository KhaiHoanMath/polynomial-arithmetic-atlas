#!/usr/bin/env python3
"""Exact finite norms for the eight third/quarter Laguerre families."""

import json
from functools import reduce
from math import gcd
from pathlib import Path


def factor(n):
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


def verify():
    rows, exceptions = [], []
    for q in (3, 4):
        for a in range(1 - q, q):
            if gcd(a, q) != 1:
                continue
            v = {}
            for n in range(1, 26):
                for p, e in factor(q).items():
                    v[p] = v.get(p, 0) - e
                for p, e in factor(q * n + a).items():
                    v[p] = v.get(p, 0) + e
                g = reduce(gcd, map(abs, v.values()), 0)
                rows.append({"a": a, "q": q, "n": n,
                             "valuations": dict(sorted(v.items())), "gcd": g})
                if g != 1:
                    exceptions.append((a, q, n, g))
    assert len(rows) == 200
    assert exceptions == [(-2, 3, 2, 2), (-3, 4, 1, 2)]
    return {"rows": rows, "exceptions": exceptions}


if __name__ == "__main__":
    data = verify()
    path = Path(__file__).with_name("third_quarter_norm_certificates.json")
    path.write_text(json.dumps(data, indent=2) + "\n")
    print("Verified 200 finite norms; gcd 2 only at alpha=-2/3,n=2 "
          "and alpha=-3/4,n=1; gcd 1 everywhere else.")
