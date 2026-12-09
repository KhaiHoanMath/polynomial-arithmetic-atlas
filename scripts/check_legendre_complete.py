"""Exact finite bridges in the independently checked all-degree Legendre proof.

This script does not infer any infinite theorem by extrapolation.  The infinite
ranges are proved analytically in Deng §§2–6 and Nguyen-Dang §§5.1–5.3.
Only trial division, integer multiplication and interval comparisons are used.
"""

from math import isqrt


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def check_deng_bridge():
    exponents = {
        122: 97, 143: 109, 144: 109, 185: 146, 186: 146,
        203: 159, 204: 159, 205: 159, 206: 166,
        215: 172, 216: 172, 217: 172, 218: 179, 245: 186, 246: 186,
    }
    exceptions = {
        n for n in range(122, 256)
        if not any(is_prime(p) for p in range(n - 3, n + 5))
    }
    assert exceptions == set(exponents)
    for n, bound in exponents.items():
        m = n // 2
        value = 1
        for p in range(3, m + 1, 2):
            if not is_prime(p):
                continue
            power = p
            while power * p <= 2 * n - 1:
                power *= p
            value *= power
        assert value < 2**bound <= 2 ** (2 * m - 13)
    for m in range(32, 128):
        # Equivalent to 4(m+1)^2/sqrt(m) < 2^13, without square roots.
        assert 16 * (m + 1)**4 < m * 2**26
    return len(exponents)


def check_group_bridge():
    prime_lists = {
        -1: [19, 31, 37, 79, 139, 271, 499, 967, 1867, 3709, 7411,
             14737, 29347, 58687, 117361, 234571, 469009, 937777],
        1: [23, 41, 53, 89, 173, 293, 509, 1013, 2003, 3911, 7691,
            15269, 30449, 60779, 121403, 242681, 485123, 970061],
    }
    exceptional_witnesses = dict(zip(range(73, 82),
                                    [41, 43, 61, 41, 41, 43, 47, 41, 43]))
    for epsilon, primes in prime_lists.items():
        intervals = []
        for ell in primes:
            assert is_prime(ell) and is_prime(2 * ell + epsilon)
            intervals.append((ell + 3, 2 * ell - 2))
        if epsilon == -1:
            for m, ell in exceptional_witnesses.items():
                assert is_prime(ell)
                assert m + 1 < 2 * ell and ell < m - 2
                assert is_prime(2 * (2 * m + 1 - ell) + epsilon)
                intervals.append((m, m))
        covered_through = 25
        for low, high in sorted(intervals):
            assert low <= covered_through + 1
            covered_through = max(covered_through, high)
        assert covered_through >= 999999
    return sum(map(len, prime_lists.values())) + len(exceptional_witnesses)


if __name__ == "__main__":
    print(f"Deng bridge: {check_deng_bridge()} exact resultant comparisons passed.")
    print(f"Group bridge: {check_group_bridge()} exact prime-pair witnesses cover "
          "both signs for 26 <= m < 10^6.")
