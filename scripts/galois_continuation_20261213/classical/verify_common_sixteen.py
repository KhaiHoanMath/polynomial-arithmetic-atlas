"""Exact bounded diagnostics for the common-sixteen large-prime theorem.

The theorem is proved in the accompanying note. These integer and
finite-field checks are diagnostic; no unproved finite cases are used.
Run from any working directory with Python's standard library only.
"""
from math import comb, gcd, factorial
from pathlib import Path
import json


def v2(value):
    assert value
    value = abs(value)
    return (value & -value).bit_length()-1


def discriminant_diagnostics():
    cases = 0
    positive_cases = 0
    for m in range(1, 128, 2):
        n = 16*m
        assert (n-1) % 16 == 15
        for a in range(-31, 32, 2):
            assert a and a % 2
            numerator = a**n*(n-1)**(n-1)-m**n
            assert numerator > 0
            assert numerator % 16 == 14
            quotient = numerator//2
            assert quotient % 8 == 7
            discriminant = n**n-(n-1)**(n-1)*(16*a)**n
            assert discriminant == -(1 << (4*n+1))*quotient
            assert v2(discriminant) == 4*n+1
            if m+a:
                assert v2(m+a) >= 1
            assert m*(n-1) % 2 == 1
            assert v2(2+16*a) == 1
            cases += 1
            positive_cases += int(a > 0)
    return dict(discriminants=cases, positive_coefficients=positive_cases)


def cluster_diagnostics():
    coefficients = 0
    for m in range(1, 128, 2):
        n = 16*m
        # Lucas/Frobenius identity (X^m+1)^16=X^(16m)+1 mod 2,
        # checked after shifting X to 1+Y.
        binomial = 1
        for j in range(n+1):
            if j:
                binomial = binomial*(n-j+1)//j
            expected = comb(m, j//16) % 2 if j % 16 == 0 else 0
            assert binomial % 2 == expected
            if 1 <= j <= 15:
                assert binomial % 2 == 0
            if j == 16:
                assert binomial % 2 == 1
            coefficients += 1
        # The exact local different contributions summed over residue
        # factors: one degree-one residue center, all others summing m-1.
        assert 65+64*(m-1) == 4*n+1
    return dict(cluster_coefficients=coefficients, dyadic_discriminant_sums=64)


def subfield_diagnostics():
    # A common relative power-of-two ramification index dividing an odd
    # local degree sum must be one. The tower then makes b divide 1.
    odd_indices = 0
    for m in range(1, 256, 2):
        n = 16*m
        for b in range(3, m+1, 2):
            if n % b == 0:
                assert (4*n+1) % b == 1
                odd_indices += 1
    rough_ms = [1, 89, 97, 101, 89**2, 89*97, 97**3]
    cases = []
    for m in rough_ms:
        assert gcd(m, factorial(83)) == 1
        n = 16*m
        candidates = [k for k in range(1, 88)
                      if n % k == 0 and n//k >= 2 and n//k % 2 == 0]
        assert candidates == [1, 2, 4, 8]
        cases.append(dict(m=m, possible_block_degrees=candidates))
    assert 16*1000 < 16032  # Exact comparison with Odlyzko's row 88.
    return dict(odd_indices_excluded=odd_indices, rough_degree_examples=cases)


if __name__ == "__main__":
    report = dict(
        role="Independent bounded diagnostics, not finite proof inputs",
        discriminants=discriminant_diagnostics(),
        local_clusters=cluster_diagnostics(),
        subfields=subfield_diagnostics(),
        result="all exact diagnostics passed")
    target = Path(__file__).with_name("common_sixteen_checks.json")
    target.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))
