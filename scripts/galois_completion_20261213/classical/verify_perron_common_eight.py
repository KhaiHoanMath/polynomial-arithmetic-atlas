"""Exact diagnostics for the unbounded common-eight Perron proof.

All arithmetic is rational/integer.  No computed Galois group is used.
The written proof, rather than the finite diagnostic ranges, proves the
unbounded statement.
"""
from fractions import Fraction as F
from math import comb, isqrt
import json
from pathlib import Path


def v2(n):
    assert n
    return (abs(n) & -abs(n)).bit_length() - 1


def lower_hull(points):
    hull = []
    for point in points:
        while len(hull) > 1:
            a, b = hull[-2:]
            if (b[1]-a[1])*(point[0]-b[0]) >= \
                    (point[1]-b[1])*(b[0]-a[0]):
                hull.pop()
            else:
                break
        hull.append(point)
    return hull


def herbrand_quadratic(break_value, t):
    assert break_value >= 0
    return t if t <= break_value else break_value+(t-break_value)/2


def poly_trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def poly_sub(a, b, p):
    return poly_trim([
        ((a[i] if i < len(a) else 0)-(b[i] if i < len(b) else 0)) % p
        for i in range(max(len(a), len(b)))])


def poly_rem(a, b, p):
    a = a[:]
    inverse = pow(b[-1], -1, p)
    while len(a) >= len(b):
        offset = len(a)-len(b)
        factor = a[-1]*inverse % p
        for j, value in enumerate(b):
            a[offset+j] = (a[offset+j]-factor*value) % p
        poly_trim(a)
    return a


def poly_mul(a, b, p):
    # Exact nonnegative convolution by integer packing.  The chosen
    # radix is larger than every unreduced convolution coefficient.
    if not a or not b:
        return []
    bits = (min(len(a), len(b))*(p-1)**2).bit_length()
    mask = (1 << bits)-1
    left = sum(value << (bits*i) for i, value in enumerate(a))
    right = sum(value << (bits*i) for i, value in enumerate(b))
    product = left*right
    return poly_trim([
        ((product >> (bits*i)) & mask) % p
        for i in range(len(a)+len(b)-1)])


def poly_power(a, exponent, modulus, p):
    result = [1]
    a = poly_rem(a, modulus, p)
    while exponent:
        if exponent & 1:
            result = poly_rem(poly_mul(result, a, p), modulus, p)
        exponent //= 2
        if exponent:
            a = poly_rem(poly_mul(a, a, p), modulus, p)
    return result


def poly_gcd(a, b, p):
    while b:
        a, b = b, poly_rem(a, b, p)
    if not a:
        return []
    inverse = pow(a[-1], -1, p)
    return [value*inverse % p for value in a]


def is_prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def check_irreducible(f, p):
    degree = len(f)-1
    assert degree >= 1 and f[-1] == 1
    tests = {degree//r for r in range(2, degree+1)
             if degree % r == 0 and is_prime(r)}
    x = poly_rem([0, 1], f, p)
    z = x
    for exponent in range(1, degree+1):
        z = poly_power(z, p, f, p)
        if exponent in tests:
            assert poly_gcd(f, poly_sub(z, x, p), p) == [1]
    assert z == x


def check_examples():
    data = json.loads(Path(__file__).with_name(
        "perron_common_eight_examples.json").read_text())
    assert [(r["n"], r["c"]) for r in data["records"]] == [
        (8, 24), (16, 24), (24, 40), (40, 24), (56, 24), (64, 40)]
    factors_checked = 0
    for record in data["records"]:
        n, c = record["n"], record["c"]
        assert record["constant"] == 1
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
            expected[0], expected[1], expected[n] = 1, c % p, 1
            assert product == expected
            assert ds == witness["degrees"] and sum(ds) == n
            degrees.append(ds)
        assert len(degrees) == 2
        assert degrees[0] == [1, n-1]
        assert [d for d in degrees[1] if d % 2 == 0] == [2]
    return len(data["records"]), factors_checked


def main():
    counts = {"binomial_valuations": 0, "root_difference_polygons": 0,
              "translated_eisenstein_clusters": 0,
              "different_towers": 0, "herbrand_identities": 0,
              "residue_obstructions": 0, "small_dyadic_polygons": 0}

    for e in [1, 2]:
        D = 2**e
        for m in range(1, 32, 2):
            n = D*m
            points = [(0, e*D)]
            points += [(j-1, D*v2(comb(n, j))) for j in range(2, D+1)]
            expected = [(0, 2), (1, 0)] if e == 1 else [
                (0, 8), (1, 4), (3, 0)]
            assert lower_hull(points) == expected
            counts["small_dyadic_polygons"] += 1
    assert herbrand_quadratic(F(1), F(3)) == 2

    # Includes degree valuation boundaries e=3 and large e; all n are
    # finite diagnostics for the exact binary-digit identity in the proof.
    for e in range(3, 10):
        D = 2**e
        for m in range(1, 16, 2):
            n = D*m
            for j in range(1, D):
                assert v2(comb(n,j)) == e-v2(j)
                counts["binomial_valuations"] += 1
            assert v2(comb(n,D)) == 0
            counts["binomial_valuations"] += 1

            # Actual translated polynomials at the distinguished cluster
            # zeta=1.  The other cluster constants are 2+8a*zeta and
            # have the same valuation one by the symbolic argument.
            for a in [-9, -5, -1, 1, 3, 7, 11]:
                c = 8*a
                pts = [(0, v2(c+2))]
                for j in range(1, D+1):
                    coefficient = comb(n,j) + (c if j == 1 else 0)
                    if coefficient:
                        pts.append((j, v2(coefficient)))
                assert lower_hull(pts) == [(0,1),(D,0)]
                counts["translated_eisenstein_clusters"] += 1

            if e == 3:
                for delta in [0,1]:
                    pts = [(0,24+delta)]
                    pts += [(j-1,D*v2(comb(n,j)))
                            for j in range(2,D+1)]
                    assert lower_hull(pts) == [
                        (0,24+delta),(1,16),(3,8),(7,0)]
                    counts["root_difference_polygons"] += 1
                    d_rel_4 = 8+delta
                    d_rel_2 = 8+delta+2*4
                    d_total = 8+delta+2*4+4*2
                    d_2 = (d_total-d_rel_2)//4
                    d_4 = (d_total-d_rel_4)//2
                    assert d_2 == 2 and d_4 == 8
                    assert d_4-2*d_2 == 4
                    assert d_total == 24+delta
                    counts["different_towers"] += 1
            else:
                q = D//4
                pts = [(0,3*D)]
                pts += [(j-1,D*v2(comb(n,j)))
                        for j in range(2,D+1)]
                assert lower_hull(pts) == [
                    (0,12*q),(q-1,8*q),
                    (2*q-1,4*q),(4*q-1,0)]
                counts["root_difference_polygons"] += 1
                d_rel_4 = (q-1)*F(4*q,q-1)
                d_rel_2 = d_rel_4+4*q
                d_total = d_rel_2+2*(2*q)
                assert d_rel_4 == 4*q
                assert d_rel_2 == 8*q
                assert d_total == 12*q
                d_2 = (d_total-d_rel_2)/(2*q)
                d_4 = (d_total-d_rel_4)/q
                assert d_2 == 2 and d_4 == 8
                assert d_4-2*d_2 == 4
                assert q-2+(q-1)*4*q == \
                    q*(q-1)-1+(3*q+1)*(q-1)
                counts["different_towers"] += 1

    assert herbrand_quadratic(F(1),
           herbrand_quadratic(F(3), F(8))) == F(13,4)
    counts["herbrand_identities"] += 1
    for exponent in range(2,17):
        q = 2**exponent
        u = herbrand_quadratic(F(1),
            herbrand_quadratic(F(3), F(3*q+1,q-1)))
        assert u == F(2)+F(1,q-1)
        assert u <= F(7,3)
        counts["herbrand_identities"] += 1

    # Jones, Table 1, all-signature unconditional root-discriminant bounds.
    assert F(19742,1000)**4 > 2**17
    assert F(18788,1000)**512 > 2**2159
    assert F(16032,1000)**3 > 2**10
    for degree in range(1,400):
        if degree & (degree-1):
            assert 2**v2(degree) <= 128

    # The decisive modulo-16 contradiction after the polynomial coefficient
    # reductions: P(1)=2 mod4, Q(1) odd, c=8 mod16.
    for P in range(2,16,4):
        for Q in range(1,16,2):
            assert (P*P-2*Q*Q) % 16 == 2
            assert (8+2) % 16 == 10
            counts["residue_obstructions"] += 1

    counts["example_groups"], counts["irreducible_modular_factors"] = \
        check_examples()

    result = {
        "status": "passed",
        "scope": "diagnostics for the written common-eight Perron theorem",
        "counts": counts,
        "global_inequalities": [
            "2^(17/4) < 19.742",
            "2^(2159/512) < 18.788",
            "2^(10/3) < 16.032"
        ],
        "meaning": "Finite checks supplement the unbounded written proof."
    }
    print(json.dumps(result, indent=2))
    Path(__file__).with_name("perron_common_eight_checks.json").write_text(
        json.dumps(result,indent=2)+"\n")


if __name__ == "__main__":
    main()
