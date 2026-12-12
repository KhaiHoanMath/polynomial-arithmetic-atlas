#!/usr/bin/env python3
"""Exact finite proof certificate for the norm gcd in the 64-shape band.

Only Python's standard library is used.  The infinite n>=94 range is
proved by the proper prime packet in the accompanying theorem.
"""
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import json


def factor(n):
    n = abs(n)
    assert n
    out = Counter()
    q = 2
    while q*q <= n:
        while n % q == 0:
            out[q] += 1
            n //= q
        q += 1
    if n > 1:
        out[n] += 1
    return out


def main():
    checked = 0
    exceptional = []
    for u in range(-18, 46):
        norm = Fraction(1)
        vals = Counter()
        for n in range(1, 94):
            term = 2*u+2*n+1
            assert term != 0
            norm *= Fraction(term, 2)
            vals.update(factor(term))
            vals[2] -= 1
            h = reduce(gcd, (abs(v) for v in vals.values()))
            expected = 2 if u <= -2 and n == -2*u-2 else 1
            assert h == expected, (u,n,h,expected)
            # Independently refactor the reduced numerator and denominator.
            if n >= 4:
                direct = factor(norm.numerator)
                direct.subtract(factor(norm.denominator))
                assert {p:v for p,v in direct.items() if v} == {
                    p:v for p,v in vals.items() if v}
                checked += 1
            if h == 2:
                odd_df = 1
                for j in range(1,n,2):
                    odd_df *= j
                expected_norm = (-1)**(n//2)*Fraction(odd_df,2**(n//2))**2
                assert norm == expected_norm, (u,n,norm,expected_norm)
                exceptional.append({"u":u,"n":n,"norm":str(norm)})
    result = {"passed":True,"finite_pairs_n_4_through_93":checked,
              "all_pairs_n_1_through_93":64*93,
              "gcd_two_cases":exceptional,
              "infinite_range":"n>=94: a unique odd multiple of a prime q in (n,6n/5) has valuation one"}
    target = Path(__file__).with_name("half_band_norm_verification.json")
    target.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
