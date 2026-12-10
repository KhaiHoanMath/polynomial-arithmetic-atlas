#!/usr/bin/env python3
"""Exact certificates accompanying gh_extension.tex.

Python 3 standard library only.  These checks certify the numerical endpoints
and the displayed obstruction example.  They do not replace the cited global
prime-gap computation or the analytic theorems used in the proof.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, gcd, prod

if not __debug__:
    raise RuntimeError('Run this certificate verifier without Python optimization (-O).')

T = 4 * 10**18
M = 39_097_000
D = 1_500_000
H0 = 39_096_989
B = 2*H0 - 2

# Complete Lucas certificates: n-1 factorization plus an element of order n-1.
# Primality of every factor is recursively certified, starting at 2.
CERT = {
    3: (2, [(2, 1)]),
    5: (2, [(2, 2)]),
    7: (3, [(2, 1), (3, 1)]),
    11: (2, [(2, 1), (5, 1)]),
    13: (2, [(2, 2), (3, 1)]),
    19: (2, [(2, 1), (3, 2)]),
    29: (2, [(2, 2), (7, 1)]),
    43: (3, [(2, 1), (3, 1), (7, 1)]),
    53: (2, [(2, 2), (13, 1)]),
    89: (3, [(2, 3), (11, 1)]),
    107: (2, [(2, 1), (53, 1)]),
    157: (5, [(2, 2), (3, 1), (13, 1)]),
    541: (2, [(2, 2), (3, 3), (5, 1)]),
    947: (2, [(2, 1), (11, 1), (43, 1)]),
    6421: (6, [(2, 2), (3, 1), (5, 1), (107, 1)]),
    7577: (3, [(2, 3), (947, 1)]),
    192631: (3, [(2, 1), (3, 1), (5, 1), (6421, 1)]),
    4318891: (2, [(2, 1), (3, 1), (5, 1), (19, 1), (7577, 1)]),
    2712263549: (2, [(2, 2), (157, 1), (4318891, 1)]),
    39096989: (2, [(2, 2), (7, 1), (29, 1), (89, 1), (541, 1)]),
    181818181818181813: (5, [(2, 2), (3, 1), (29, 1),
                                  (192631, 1), (2712263549, 1)]),
    3999999999999999887: (5, [(2, 1), (11, 1), (181818181818181813, 1)]),
}

@lru_cache(None)
def certify_prime(n):
    if n == 2:
        return True
    a, factors = CERT[n]
    assert prod(p**e for p, e in factors) == n - 1
    assert all(e > 0 and certify_prime(p) for p, e in factors)
    assert pow(a, n - 1, n) == 1
    assert all(gcd(pow(a, (n - 1)//p, n) - 1, n) == 1
               for p, e in factors)
    return True

@lru_cache(None)
def log_interval(x):
    """Rational lower/upper bounds for log(x), from the atanh series.

    Reduction gives 1 <= r < 2 and x=2**k*r.  For z=(r-1)/(r+1),
    log(r)=2 sum_{j>=0} z**(2j+1)/(2j+1), 0 <= z < 1/3.
    The discarded tail after N terms is bounded by
    2*z**(2*N+1)/((2*N+1)*(1-z*z)).
    """
    x = F(x)
    assert x > 0
    k, r = 0, x
    while r >= 2:
        r /= 2
        k += 1
    while r < 1:
        r *= 2
        k -= 1

    def unit_log(a):
        z = (a - 1)/(a + 1)
        z2, power, total = z*z, z, F(0)
        N = 100
        for j in range(N):
            total += 2*power/(2*j + 1)
            power *= z2
        tail = 2*power/((2*N + 1)*(1 - z2))
        return total, total + tail

    lo_r, hi_r = unit_log(r)
    lo_2, hi_2 = unit_log(F(2))
    if k >= 0:
        return lo_r + k*lo_2, hi_r + k*hi_2
    return lo_r + k*hi_2, hi_r + k*lo_2


def numerical_certificates():
    assert certify_prime(T - 113)
    assert certify_prime(H0)
    assert H0 + 3 <= M
    assert B == 78_193_976 and B*(B + 1) < 2*T
    assert D**3 + 1501*D - 1 < T
    assert M > 2*(D + 1)
    assert F(T, D) - 1 > D**2 + 1500
    assert F(1, 2) - F(3, 2)*F(213, 10**6) > F(499, 1000)

    log_T_lo, log_T_hi = log_interval(F(T))
    bmor = F(1, 4) + F(3750, 840)/log_interval(F(T, 2))[0]
    assert bmor < F(356, 1000)
    print('BMOR forbidden-mass upper bound:', float(bmor))
    for ell, modulus_bound, claimed_upper in [
        (3, 600_000, F(495149, 10**6)),
        (5, 10_500_000, F(329829, 10**6)),
        (11, D**2, F(284273, 10**6)),
    ]:
        bt = log_T_hi/(ell*log_interval(F(T, 2*modulus_bound))[0])
        assert bt < claimed_upper < F(499, 1000)
        print('BT forbidden-mass upper bound, ell >=', ell, ':', float(bt))

    d = 10**9
    ell2_margin = (log_interval(F(126))[0] + 1
        - F(502024, 100000)*(1 + log_interval(F(63, 2))[1]
                                /log_interval(F(2*d))[0]))
    ell3_margin = (log_interval(F(63))[0] + 1
        - F(376518, 100000)*(1 + log_interval(F(63, 2))[1]
                                /log_interval(F(2*d))[0])
        - F(3, 2*d)*log_interval(F(d))[1])
    assert ell2_margin > F(732, 100000)
    assert ell3_margin > F(7714, 10000)
    print('Deletion margin at d=10^9, ell=2:', float(ell2_margin))
    print('Deletion margin at d=10^9, ell>=3:', float(ell3_margin))
    print('Complete recursive primality certificate verified for T-113.')
    print('Complete recursive primality certificate verified for h0 =', H0)
    print('Extended all-order folded-degree bound B =', B)


def vp_integer(x, p):
    assert x != 0
    x, v = abs(x), 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def vp_factorial(n, p):
    v = 0
    while n:
        n //= p
        v += n
    return v


def primes_upto(n):
    return [p for p in range(2, n + 1)
            if all(p % q for q in range(2, int(p**0.5) + 1))]


def g_coefficients(n, d):
    m, r = divmod(n, d)
    numer = factorial(n)
    out = []
    for i in range(m + 1):
        denom = factorial(m - i)*factorial(d*i + r)
        assert numer % denom == 0
        out.append(numer//denom)
    return out


def det_bareiss(matrix):
    """Fraction-free exact determinant with row pivoting."""
    a = [row[:] for row in matrix]
    n = len(a)
    sign, old_pivot = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap = next((j for j in range(k + 1, n) if a[j][k]), None)
            if swap is None:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numer = a[i][j]*pivot - a[i][k]*a[k][j]
                assert numer % old_pivot == 0
                a[i][j] = numer//old_pivot
        for i in range(k + 1, n):
            a[i][k] = 0
        old_pivot = pivot
    return sign*a[-1][-1]


def discriminant(f):
    m = len(f) - 1
    assert m >= 1
    deriv = [i*f[i] for i in range(1, m + 1)]
    n = len(deriv) - 1
    fd, gd = f[::-1], deriv[::-1]
    matrix = []
    for shift in range(n):
        matrix.append([0]*shift + fd + [0]*(n - 1 - shift))
    for shift in range(m):
        matrix.append([0]*shift + gd + [0]*(m - 1 - shift))
    res = det_bareiss(matrix)
    assert res % f[-1] == 0
    return (-1)**(m*(m-1)//2)*res//f[-1]


def local_obstruction_example():
    small = g_coefficients(8, 4)
    large = g_coefficients(25, 4)
    assert small == [20160, 1680, 1]
    assert discriminant(small) == 2741760
    assert [a % 17 for a in large] == [0, 0, 0, 0, 15, 14, 1]
    delta = discriminant(large)
    assert vp_integer(delta, 17) == 4
    print('g_(25,4) coefficients, ascending:', large)
    print('disc(g_(25,4)):', delta)
    print('v_17(disc(g_(25,4))) = 4, as claimed.')


def check_unit_formula():
    primes = primes_upto(101)
    checks = 0
    for d in range(2, 21):
        for n in range(d, 401):
            m = n//d
            for p in primes:
                if p <= d:
                    continue
                unit_indices = [j for j in range(m + 1)
                    if vp_factorial(n, p) - vp_factorial(j, p)
                       - vp_factorial(n - d*j, p) == 0]
                k = (n % p)//d
                assert unit_indices == list(range(k + 1)), (n, d, p)
                checks += 1
    print('Exact unit-coefficient formula cross-checks:', checks)


def main():
    numerical_certificates()
    local_obstruction_example()
    check_unit_formula()
    print('All exact certificates and cross-checks passed.')


if __name__ == '__main__':
    main()
