"""Exact replay of Filaseta--Trifonov's finite case 2 <= n <= 2479.

All comparisons involving logarithms in the paper are replaced by equivalent
integer-power comparisons. No floating-point or probable-prime calculations.
This verifies the finite portion, not the separate infinite-range estimates.
"""

from math import isqrt
from pathlib import Path
import csv
import json


BOUND = 2479


def primes_to(bound):
    sieve = bytearray(b"\x01") * (bound + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            sieve[p * p:bound + 1:p] = b"\x00" * ((bound - p * p) // p + 1)
    return [p for p in range(2, bound + 1) if sieve[p]]


PRIMES = primes_to(2 * BOUND + 10)


def factors(n):
    out = {}
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            r = 0
            while n % p == 0:
                n //= p
                r += 1
            out[p] = r
    if n > 1:
        out[n] = 1
    return out


FACTORS = {n: factors(n) for n in range(1, 2 * BOUND + 5)}


def largest_prime_factor(n):
    return max(FACTORS[n], default=1)


def lemma4_strict(n, p, k):
    # (p-2k+1) log(p) > k log(2n), with p >= 2k+1.
    return p > 2 * k and p ** (p - 2 * k + 1) > (2 * n) ** k


def exact_power_leq(a, b, p, r):
    """Decide a**b <= p**r, avoiding giant unnecessary intermediate powers."""
    h, ph = 0, 1
    while ph < a:
        h += 1
        ph *= p
    if h * b <= r:
        return True
    if (h - 1) * b >= r:
        return False
    return a ** b <= p ** r


def least_t(n, p):
    # Strict condition equivalent to p**(p+1) > (2*n*p*p)**k.
    numerator = p ** (p + 1)
    denominator_base = 2 * n * p * p
    lo, hi = 1, p // 2 + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if numerator > denominator_base ** mid:
            lo = mid + 1
        else:
            hi = mid
    return lo


def main():
    records = []
    failures = []
    p3_cases = []
    linear_counts = {"lemma2": 0, "lemma3": 0, "eisenstein3": 0}
    for n in range(2, BOUND + 1):
        p1 = next(p for p in PRIMES if p >= n)
        lam = p1 - n
        p2 = max(largest_prime_factor(n + j) for j in [-1, 0, 1, 2])
        t = least_t(n, p2)

        p3 = 0
        if t <= lam:
            p3 = max(largest_prime_factor(n + j) for j in range(-t + 1, t + 1))
            if not lemma4_strict(n, p3, lam):
                failures.append({"n": n, "kind": "higher_factor", "p3": p3,
                                 "lambda": lam, "t": t})
            p3_cases.append(n)

        if n in [2, 3]:
            linear_method = "eisenstein3"
            linear_prime = 3
        else:
            pp = largest_prime_factor(n)
            rr = FACTORS[n][pp]
            # Lemma 2, k=1, ell=0.
            if exact_power_leq(2 * n, pp - 1, pp, (pp ** rr) * (pp - 2)):
                linear_method = "lemma2"
                linear_prime = pp
            else:
                pp = largest_prime_factor(n + 1)
                rr = FACTORS[n + 1][pp]
                # Lemma 3, k=1, ell=-1: the other max term is <=1
                # exactly when 2/(pp-1)<=1, i.e. pp>=3.
                if pp >= 3 and exact_power_leq(2 * n, pp - 1, pp,
                                               (pp ** rr - 1) * (pp - 2)):
                    linear_method = "lemma3"
                    linear_prime = pp
                else:
                    failures.append({"n": n, "kind": "linear_factor"})
                    linear_method = "failed"
                    linear_prime = 0
        if linear_method in linear_counts:
            linear_counts[linear_method] += 1
        records.append({"n": n, "p1": p1, "lambda": lam, "p2": p2,
                        "t": t, "p3": p3, "linear_method": linear_method,
                        "linear_prime": linear_prime})

    out = Path(__file__).parent
    with (out / "bessel_finite_witnesses.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    summary = {"range": [2, BOUND], "degrees_checked": len(records),
               "failures": failures, "p3_cases": p3_cases,
               "linear_methods": linear_counts,
               "maximum_lambda": max(r["lambda"] for r in records)}
    (out / "bessel_finite_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    assert not failures


if __name__ == "__main__":
    main()
