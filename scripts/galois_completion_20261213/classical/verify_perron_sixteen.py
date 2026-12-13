"""Exact proof certificate for coefficient 16, v2(n) different from 4.

Only integer arithmetic is used.  The coefficient tree is exhaustive,
and the finite bridge is checked with exact Rabin tests.  The local/global
unbounded argument is proved in the companion Markdown note.
"""
from math import isqrt, comb
from fractions import Fraction as F
from pathlib import Path
import json
from verify_dyadic_tame_three import verify as verify_tame_three
from verify_perron_common_eight import (
    is_prime, check_irreducible, poly_mul, v2, lower_hull,
    herbrand_quadratic)


def local_diagnostics():
    counts = {"small_dyadic_polygons":0, "large_dyadic_polygons":0,
              "large_different_towers":0, "herbrand_identities":0}
    for e in [1,2,3]:
        D = 2**e
        for m in range(1,16,2):
            n = D*m
            points = [(0,e*D)]
            points += [(j-1,D*v2(comb(n,j))) for j in range(2,D+1)]
            expected = [(0,e*D)]
            expected += [(2**j-1,(e-j)*D) for j in range(1,e+1)]
            assert lower_hull(points) == expected
            counts["small_dyadic_polygons"] += 1
    assert herbrand_quadratic(F(1),F(3)) == 2
    assert herbrand_quadratic(F(1),
        herbrand_quadratic(F(3),F(7))) == 3
    for e in range(5,10):
        D = 2**e
        q = D//8
        for m in range(1,16,2):
            n = D*m
            points = [(0,4*D)]
            points += [(j-1,D*v2(comb(n,j))) for j in range(2,D+1)]
            assert lower_hull(points) == [
                (0,32*q),(q-1,24*q),(2*q-1,16*q),
                (4*q-1,8*q),(8*q-1,0)]
            counts["large_dyadic_polygons"] += 1
            d_8 = (q-1)*F(8*q,q-1)
            d_4 = d_8+q*8
            d_2 = d_4+2*q*4
            d_total = d_2+4*q*2
            assert (d_8,d_4,d_2,d_total) == (8*q,16*q,24*q,32*q)
            base_2 = (d_total-d_2)/(4*q)
            base_4 = (d_total-d_4)/(2*q)
            base_8 = (d_total-d_8)/q
            assert (base_2,base_4-2*base_2,base_8-2*base_4) == (2,4,8)
            assert q-2+(q-1)*8*q == q*(q-1)-1+(7*q+1)*(q-1)
            counts["large_different_towers"] += 1
        u = herbrand_quadratic(F(1),herbrand_quadratic(F(3),
            herbrand_quadratic(F(7),F(7*q+1,q-1))))
        assert u == 3+F(1,q-1) and u <= F(10,3)
        if e >= 6:
            assert u <= F(22,7)
        counts["herbrand_identities"] += 1
    assert F(18788,1000)**7 > 2**29
    assert F(16032,1000) > 16
    # The remaining excluded stratum, and the newly settled tame-three case.
    assert herbrand_quadratic(F(1),herbrand_quadratic(F(3),
        herbrand_quadratic(F(7),F(16)))) == F(33,8)
    assert herbrand_quadratic(F(1),herbrand_quadratic(F(3),
        herbrand_quadratic(F(7),F(29,3)))) == F(10,3)
    assert F(21535,1000)**3 > 2**13 > F(19742,1000)**3
    return counts


def coefficient_tree():
    endpoints = []
    for v in range(-5, 6):
        for u in range(-12, 13):
            if u*u-2*v*v != 1 or 2*u*u+4*v*v > 258:
                continue
            # u+v*sqrt(2)>1 and 0<u-v*sqrt(2)<1 force u>1,v>0.
            if u > 1 and v > 0:
                endpoints.append((u, v))
    assert endpoints == [(3, 2)]
    states = [((), 224)]
    expected = [4, 7, 16, 17, 25, 38, 50, 8, 4, 3, 2, 1, 0]
    counts = []
    last_prefix = ((0,-2),(4,2),(0,2),(0,3),(0,1),(4,0),
                   (4,-1),(-1,-1),(-2,1),(-1,1),(-2,-1),(0,0))
    for j in range(1, 14):
        new = []
        for prefix, budget in states:
            t = (16 if j == 1 else 0)-sum(
                prefix[i-1][0]*prefix[j-i-1][0]
                -2*prefix[i-1][1]*prefix[j-i-1][1]
                for i in range(1, j))
            if j == 13:
                assert prefix == last_prefix and budget == 0 and t == -8
            bound = isqrt(budget//4)
            for v in range(-bound, bound+1):
                numerator = t+8*v
                if numerator % 6:
                    continue
                u = numerator//6
                cost = 2*u*u+4*v*v
                if cost <= budget:
                    new.append((prefix+((u,v),), budget-cost))
        states = new
        counts.append(len(states))
    assert counts == expected
    assert not states
    assert sum(2*u*u+4*v*v for u,v in last_prefix) == 224
    return counts


def finite_bridge():
    data = json.loads(Path(__file__).with_name(
        "perron_sixteen_certificates.json").read_text())
    assert [r["n"] for r in data["records"]] == [4,8,12,20,24]
    factors_checked = 0
    for record in data["records"]:
        n = record["n"]
        assert record["c"] == 16 and record["constant"] == 1
        assert record["group"] == "S_"+str(n)
        degrees = []
        for witness in record["witnesses"]:
            p = witness["prime"]
            assert is_prime(p)
            product, ds = [1], []
            factors = witness["factors"]
            assert len(set(map(tuple, factors))) == len(factors)
            for factor in factors:
                assert all(0 <= value < p for value in factor)
                check_irreducible(factor, p)
                product = poly_mul(product, factor, p)
                ds.append(len(factor)-1)
                factors_checked += 1
            expected = [0]*(n+1)
            expected[0], expected[1], expected[n] = 1, 16 % p, 1
            assert product == expected
            assert ds == witness["degrees"] and sum(ds) == n
            degrees.append(ds)
        assert len(degrees) == 2
        assert degrees[0] == [1,n-1]
        assert [d for d in degrees[1] if d % 2 == 0] == [2]
    return len(data["records"]), factors_checked


def main():
    local = local_diagnostics()
    counts = coefficient_tree()
    groups, factors = finite_bridge()
    tame_three = verify_tame_three()
    result = {
        "status":"passed",
        "scope":"Perron coefficient ±16, constant +1, every n>=2 with v2(n) != 4",
        "local_diagnostics":local,
        "tame_three_quotient":tame_three,
        "coefficient_tree_survivor_counts":counts,
        "last_prefix_remaining_budget":0,
        "last_required_trace":-8,
        "bridge_groups":groups,
        "irreducible_modular_factors":factors,
        "proof_dependency":"The exact tree, complete five-case bridge, and Odlyzko finite table are proof inputs."
    }
    print(json.dumps(result, indent=2))
    Path(__file__).with_name("perron_sixteen_checks.json").write_text(
        json.dumps(result,indent=2)+"\n")


if __name__ == "__main__":
    main()

