"""Exact finite bridge for two primes in (x, 6x/5), x >= 100.

This verifies every integer 100 <= x <= 396738 by an elementary sieve.
For larger real x, Dusart's Proposition 6.8 (arXiv:1002.0442, p. 8),
applied at x and then at the first prime, gives the analytic tail.
No floating-point, probabilistic primality, or external data are used.
"""
from math import isqrt

if not __debug__:
    raise RuntimeError("Run without Python -O: assertions are proof checks.")


def verify():
    limit = 500000
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            count = (limit - p*p) // p + 1
            sieve[p*p:limit+1:p] = bytes(count)
    primes = [p for p in range(2, limit + 1) if sieve[p]]
    index = 0
    worst_numerator, worst_denominator = 0, 1
    worst = None
    count = 0
    for x in range(100, 396739):
        while index < len(primes) and primes[index] <= x:
            index += 1
        assert index + 1 < len(primes)
        p1, p2 = primes[index], primes[index + 1]
        assert x < p1 < p2 and 5*p2 < 6*x
        if p2*worst_denominator > worst_numerator*x:
            worst_numerator, worst_denominator = p2, x
            worst = [x, p1, p2]
        count += 1
    assert count == 396639
    # 26^2/25^2 < 6/5 is the exact numerical comparison in the
    # analytic tail; log(x)>1 there gives each ratio <26/25.
    assert 5*26**2 < 6*25**2
    return {"two_prime_interval_verified": True,
            "finite_range": [100, 396738], "integers_checked": count,
            "sieve_limit": limit, "largest_ratio_witness": worst,
            "floating_point_used": False}


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), indent=2))
