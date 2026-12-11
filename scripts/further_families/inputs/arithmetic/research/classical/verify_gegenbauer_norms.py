#!/usr/bin/env python3
"""Exact finite norm check for the all-power Gegenbauer consequence."""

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


def norm_valuations(r, m, delta):
    out = {}
    for a in range(1, 2 * m + 2 * delta, 2):
        for p, e in factor(a).items():
            out[p] = out.get(p, 0) + e
    for j in range(1, m + 1):
        a = 2 * m + 2 * r + 2 * delta + 2 * j - 1
        for p, e in factor(a).items():
            out[p] = out.get(p, 0) - e
    return dict(sorted((p, e) for p, e in out.items() if e))


def verify():
    rows = []
    exceptions = []
    for r in range(0, 14):
        for m in range(1, 13):
            for delta in (0, 1):
                v = norm_valuations(r, m, delta)
                g = reduce(gcd, map(abs, v.values()), 0)
                rows.append({"r": r, "m": m, "delta": delta,
                             "valuations": v, "gcd": g})
                if g != 1:
                    exceptions.append((r, m, delta, g))
    assert len(rows) == 336
    assert exceptions == [(3, 1, 0, 2), (10, 2, 0, 2), (11, 1, 0, 2),
                          (11, 1, 1, 2), (12, 1, 0, 3)]
    return {"rows": rows, "exceptions": exceptions}


if __name__ == "__main__":
    data = verify()
    path = Path(__file__).with_name("gegenbauer_norm_certificates.json")
    path.write_text(json.dumps(data, indent=2) + "\n")
    print("Verified all 336 finite norm cases; the only nonprimitive norms are "
          "r3,n2; r10,n4; r11,n2,n3; r12,n2.")
