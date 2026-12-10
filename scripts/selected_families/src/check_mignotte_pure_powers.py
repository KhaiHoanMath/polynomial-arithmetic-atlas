#!/usr/bin/env python3
"""Exact modular certificates for the |Z|=1 Mignotte binomial equations.

For each prime 5 <= p < 65000, set B=2*(p-2)**(p-2).  Prove that
neither B-1 nor B+1 is a p-th power by exhibiting a prime q=k*p+1,
2 <= k <= 94, for which its residue is not a p-th power.

This is independent of check_mignotte.py and imports no project modules.
Only Python's standard library and exact integer arithmetic are used.
"""

from math import isqrt


def prime_flags(bound):
    flags = bytearray(b"\x01") * (bound + 1)
    flags[0] = flags[1] = 0
    for divisor in range(2, isqrt(bound) + 1):
        if flags[divisor]:
            first = divisor * divisor
            flags[first::divisor] = bytes((bound - first) // divisor + 1)
    return flags


def verify():
    limit, maximum_k = 65000, 94
    prime = prime_flags(maximum_k * limit + 1)
    prime_count = certificate_count = largest_k = 0
    final_witness = None
    for p in range(5, limit):
        if not prime[p]:
            continue
        prime_count += 1
        for sign in (-1, 1):
            for k in range(2, maximum_k + 1, 2):
                q = k * p + 1
                if not prime[q]:
                    continue
                residue = (2 * pow(p - 2, p - 2, q) + sign) % q
                # F_q^* has order kp.  Its p-th powers are exactly
                # the roots of T^k-1; 0 is a p-th power separately.
                if residue != 0 and pow(residue, k, q) != 1:
                    certificate_count += 1
                    if k > largest_k:
                        largest_k = k
                        final_witness = (p, sign, q, residue)
                    break
            else:
                raise RuntimeError(f"No obstruction for p={p}, sign={sign}")
    if (prime_count, certificate_count, largest_k) != (6491, 12982, 94):
        raise RuntimeError("Unexpected coverage counts")
    print(f"Prime exponents checked: {prime_count}")
    print(f"Certified non-powers B-1 and B+1: {certificate_count}")
    print(f"Largest k: {largest_k}")
    print(f"First witness attaining the largest k (p, sign, q, residue): {final_witness}")
    print("All Mignotte pure-power checks passed.")


if __name__ == "__main__":
    verify()
