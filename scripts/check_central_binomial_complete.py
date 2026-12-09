"""Exact finite inputs for the all-degree central-binomial theorem.

The infinite range is proved in the accompanying chapter, using the published
Ramaré--Rumely and Montgomery--Vaughan bounds and Müller's classification.
This dependency-free verifier checks the finite prime bridge and the small
group certificates.  It never extrapolates a finite computation.
"""

from fractions import Fraction as Q
from math import comb, gcd, isqrt


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


BRIDGE = [
    (65, 101, 103, 107, 113),
    (101, 165, 167, 179, 181),
    (166, 261, 263, 293, 307),
    (262, 477, 479, 487, 491),
    (477, 885, 887, 907, 911),
    (879, 1665, 1667, 1697, 1699),
    (1666, 3201, 3203, 3229, 3251),
    (3200, 6267, 6269, 6271, 6287),
    (6253, 12327, 12329, 12343, 12347),
    (12322, 24405, 24407, 24419, 24421),
    (24405, 48485, 48487, 48491, 48497),
    (48484, 96485, 96487, 96497, 96527),
    (96484, 192339, 192341, 192343, 192347),
    (192334, 383757, 383759, 383777, 383791),
    (383758, 766229, 766231, 766247, 766277),
    (766230, 1530621, 1530623, 1530647, 1530709),
]

SMALL = [
    (5, 5, 7), (7, 9, 11), (11, 11, 19), (13, 21, 23),
    (22, 22, 31), (23, 23, 43), (25, 45, 47), (43, 64, 83),
]


def multiply(a, b, p=None):
    c = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i+j] += ai * bj
    return [x % p for x in c] if p else c


def evaluate(f, x, p):
    result = 0
    for a in reversed(f):
        result = (result*x+a) % p
    return result


def check_prime_bridge():
    next_degree = 65
    for u, v, *primes in BRIDGE:
        assert u <= next_degree <= v + 1
        assert all(is_prime(p) for p in primes)
        indices = [(p-1)//2 for p in primes]
        assert all(gcd(indices[i], indices[j]) == 1
                   for i in range(3) for j in range(i))
        lo, hi = min(indices), max(indices)
        assert u > 64 and u > hi and (u-hi)**2 > u and v < 2*lo
        next_degree = max(next_degree, v+1)
    assert next_degree > 10**6
    covered = set()
    for u, v, p in SMALL:
        assert is_prime(p)
        j = (p-1)//2
        for n in range(u, v+1):
            assert n < p < 2*n
            assert 2*j > n and 2 <= n-j and 2*(n-j) < n
            assert gcd(n, j) == 1
            covered.add(n)
    assert covered == set(range(5, 65)) - {6, 10, 12, 24}
    for n in [10, 12, 24]:
        assert is_prime(2*n-1) and ((2*n-1)-1)//2 == n-1
    for n, p, expected in [(12, 19, (3, 9)), (24, 41, (4, 20))]:
        assert is_prime(p) and n < p < 2*n
        j = (p-1)//2
        assert tuple(sorted([j, n-j])) == expected
    return len(BRIDGE), len(covered)


def check_degree_six():
    # Low-to-high coefficients of the factors in (CB.10).
    factors = [[4, 1], [3, 0, 1], [2, 1, 4, 1]]
    product = [4]
    for f in factors:
        product = multiply(product, f, 5)
    expected = [comb(2*j, j) % 5 for j in range(7)]
    assert product == expected and expected[-1] != 0
    for f in factors[1:]:
        assert all(evaluate(f, x, 5) != 0 for x in range(5))
    # Irreducible quadratic/cubic factors are separable in the perfect field;
    # their distinct degrees, and the explicit root test, make the product
    # squarefree.  Frobenius has (1)(2)(3), whose cube is a transposition.
    assert is_prime(11) and (11-1)//2 == 5
    assert is_prime(13) and (13-1)//2 == 6


def check_normalizations():
    # Exact affine identity, reconstructed independently in both coefficient
    # conventions, detects scalar/sign/index errors in the public formulas.
    for n in range(1, 17):
        transformed = [Q(0) for _ in range(n+1)]
        scale = Q(1)
        for k in range(n):
            scale *= Q(2*k+3, 2*(k+1))
        for j in range(n+1):
            a = scale * Q((-1)**j * comb(n, j), 2*j+1)
            for k in range(j+1):
                transformed[k] += a * comb(j, k) * (-4)**k
        assert transformed == [comb(2*k, k) for k in range(n+1)]


def check_analytic_arithmetic():
    # Every decimal in the prime supply is used as an exact rational bound.
    assert Q(4144, 1000)**2 * Q(7, 4) < Q(55, 10)**2
    assert Q(1, 16) - Q(55, 10_000) == Q(57, 1000)
    assert Q(1, 16) - Q(3990, 1_000_000) > Q(57, 1000)
    assert Q(57, 1000) * Q(1380, 1436) > Q(547, 10000)
    assert Q(1380, 32*(1380-549)) < Q(52, 1000)
    assert Q(1380, 48*(1380-848)) < Q(541, 10000)
    assert Q(1380, 96*(690-388)) < Q(48, 1000)
    assert (Q(1000, 48)+1)*14/Q(10**6) < Q(31, 100000)
    assert Q(541, 10000)+Q(31, 100000) < Q(547, 10000)
    for a in [1, -1]:
        rho = 11 if a == 1 else 1
        assert gcd((rho-a)//2, 6) == 1
    assert (Q(10**6, 8)-Q(1, 2))**2 > 10**6


if __name__ == '__main__':
    rows, small = check_prime_bridge()
    check_degree_six()
    check_normalizations()
    check_analytic_arithmetic()
    print(f'Central-binomial finite proof inputs passed: {rows} prime rows, '
          f'{small} small cycle degrees, three classification exceptions, '
          'degree-six factorization, sixteen exact affine identities, '
          'and rational analytic constants.')
