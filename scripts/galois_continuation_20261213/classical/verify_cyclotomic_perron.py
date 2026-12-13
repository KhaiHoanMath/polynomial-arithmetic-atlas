"""Independent exact diagnostics for cyclotomic Perron completion.

The unbounded theorem has a written proof and no finite proof exceptions.
All bounded calculations below are independent diagnostics, including the
modular examples; they do not replace the all-degree arguments.
"""
from math import comb, isqrt, gcd
from pathlib import Path
import json


def v2(n):
    assert n
    return (abs(n) & -abs(n)).bit_length()-1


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


def local_diagnostics():
    polys, coefficients = 0, 0
    for e in range(1,9):
        for m in range(1,16,2):
            n = 2**e*m
            assert 2*n//2**(e+1) == m
            assert 4*comb(n,2)//2**(e+1) == m*(n-1)
            assert m % 2 and (m*(n-1)) % 2
            coefficient = 1
            for j in range(1,n+1):
                coefficient = coefficient*(n-j+1)//j
                if j <= 5:
                    assert coefficient == comb(n,j)
                if j >= 3:
                    assert v2(coefficient) >= e-v2(j)
                    assert j-v2(j) >= 2
                    assert (2**j*coefficient) % 2**(e+2) == 0
                    coefficients += 1
            polys += 1
    eisenstein = 0
    for e in range(1,11):
        D = 2**e
        for j in range(1,D):
            assert v2(comb(D,j)) == e-v2(j)
            eisenstein += 1
    return {"scaled_polynomials":polys,
            "higher_coefficient_divisibilities":coefficients,
            "cyclotomic_Eisenstein_coefficients":eisenstein}


def norm_diagnostics():
    tested = 0
    for h in range(1,13):
        solutions = []
        for r in range(2**h):
            square = sum(((r >> j) & 1) << (2*j) for j in range(h))
            equation = square ^ (r << h) ^ r
            if equation == 0:
                solutions.append(r)
            tested += 1
        assert solutions == [0]
    u,v = 1,0
    for j in range(1,65):
        u,v = 3*u+4*v,2*u+3*v
        assert u*u-2*v*v == 1
        assert u % 4 == (-1)**j % 4
        if j % 2 == 0:
            assert u >= 17 and v >= 12
    assert 17*17-2*12*12 == 1
    assert 8*193**2 < 67**3
    assert 2*8**2 > 11**2
    thresholds = []
    for C in [8,16,32,64,128,192,208,256,1024]:
        s = C.bit_length()
        assert 2**(s-1) < C+1 <= 2**s
        n = 2*(C+1)*s+1
        # No logarithms or floating-point powers occur in this comparison.
        assert (2*C+3)**(n-1) > (C+1)*(2*C+2)**(n-1)
        thresholds.append({"coefficient_abs":C,"s":s,"degree_lower_bound":n})
    return {"mod_two_polynomial_candidates":tested,
            "Pell_units":64,"closed_thresholds":thresholds}


def check_examples():
    data = json.loads(Path(__file__).with_name(
        "cyclotomic_perron_examples.json").read_text())
    expected_pairs = [(16,32),(48,32),(80,64),(112,128),(80,96),
                      (48,160),(16,192),(40,48),(24,176)]
    assert [(r["n"],r["c"]) for r in data["records"]] == expected_pairs
    count = 0
    for record in data["records"]:
        n,c = record["n"],record["c"]
        assert v2(n) <= 4 and v2(n) < v2(c)
        assert gcd(n,c//2**v2(c)) == 1 and c <= 192
        patterns = []
        for witness in record["witnesses"]:
            p = witness["prime"]
            assert is_prime(p)
            product,ds = [1],[]
            factors = witness["factors"]
            assert len(set(map(tuple,factors))) == len(factors)
            for factor in factors:
                assert all(0 <= value < p for value in factor)
                check_irreducible(factor,p)
                product = poly_mul(product,factor,p)
                ds.append(len(factor)-1)
                count += 1
            assert product == [1,c % p]+[0]*(n-2)+[1]
            assert ds == witness["degrees"] and sum(ds) == n
            patterns.append(ds)
        assert patterns[0] == [1,n-1]
        assert [d for d in patterns[1] if d % 2 == 0] == [2]
    return {"independent_symmetric_group_examples":len(expected_pairs),
            "irreducible_modular_factors":count}


def main():
    result = {"status":"passed",
              "proof_dependency":"All finite checks are diagnostics; the infinite theorem has no finite exceptions.",
              "local":local_diagnostics(),
              "norm":norm_diagnostics(),
              "examples":check_examples()}
    print(json.dumps(result,indent=2))
    Path(__file__).with_name("cyclotomic_perron_checks.json").write_text(
        json.dumps(result,indent=2)+"\n")


if __name__ == "__main__":
    main()
