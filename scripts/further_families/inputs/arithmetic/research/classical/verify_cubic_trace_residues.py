#!/usr/bin/env python3
"""Standard-library replay of the depressed-cubic trace residue certificate."""

from math import isqrt


def verify():
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29]
    expected = {
        3: [0, 1], 5: [0, 1], 7: [0, 1],
        11: [0, 1, 0, 1], 13: [0, 1, 0, 2],
        17: [0, 1, 0, 5, 0, 1],
        19: [0, 1, 0, 7, 0, 3],
        23: [0, 1, 0, 12, 0, 14, 0, 1],
        29: [0, 1, 0, 22, 0, 66, 0, 30, 0, 1],
    }
    sums = [[3], [0], [2]]
    for j in range(3, 32):
        a, b = sums[j - 2], [0] + sums[j - 3]
        result = [0] * max(len(a), len(b))
        for i, value in enumerate(a):
            result[i] += value
        for i, value in enumerate(b):
            result[i] += value
        while len(result) > 1 and result[-1] == 0:
            result.pop()
        sums.append(result)
    for ell in primes:
        assert ell >= 3 and all(ell % d for d in range(2, isqrt(ell) + 1))
        assert all(coefficient % ell == 0 for coefficient in sums[ell])
        coeff = [coefficient // ell for coefficient in sums[ell]]
        assert coeff == expected[ell]
        roots = [u for u in range(ell)
                 if sum(a * pow(u, j, ell) for j, a in enumerate(coeff)) % ell == 0]
        assert roots == [0]
    # A deliberate boundary check: the same zero-set assertion is false at31.
    assert all(a % 31 == 0 for a in sums[31])
    coeff31 = [a // 31 for a in sums[31]]
    roots31 = [u for u in range(31)
               if sum(a * pow(u, j, 31) for j, a in enumerate(coeff31)) % 31 == 0]
    assert roots31 == [0, 6, 25]
    return {"cubic_trace_primes": primes, "residues_checked": sum(primes),
            "each_zero_set": [0], "boundary31_zero_set": roots31,
            "verified": True, "factorization_routine_used": False}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this verifier without Python's -O option.")
    import json
    print(json.dumps(verify()))
