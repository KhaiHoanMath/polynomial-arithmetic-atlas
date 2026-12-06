"""Check the arithmetic count by direct finite-field polynomial tests.

Run with python-flint 0.9.0. The calculation builds each field and tests
each nonzero parameter without using the projective group description.
"""
import json
from itertools import product
from math import gcd
from pathlib import Path

from flint import fq_default_ctx, fq_default_poly_ctx


def phi(n):
    return sum(gcd(i, n) == 1 for i in range(1, n + 1))


def signed_terms(q, s):
    n = q + 1
    primes = [a for a in range(2, n + 1)
              if n % a == 0 and all(a % j for j in range(2, int(a**0.5) + 1))]
    return [eps for eps in (-1, 1)
            if all((eps*s - 1) % a == 0 for a in primes)
            and (n % 4 != 0 or (eps*s - 1) % 4 == 0)]


def closed_count(q, s):
    numerator = phi(q + 1) * sum(s - eps for eps in signed_terms(q, s))
    denominator = 2*(q + 1)
    assert numerator % denominator == 0
    return numerator // denominator


def count(p, k, h):
    field = fq_default_ctx(p, h, 'a')
    R = fq_default_poly_ctx(field)
    x = R.gen()
    q, s = p**k, p**h
    lead = x**(q + 1)
    successes = 0
    for digits in product(range(p), repeat=h):
        if not any(digits):
            continue
        b = field(list(digits))
        f = lead - x*b + R([b])
        successes += f.is_irreducible()
    assert successes == closed_count(q, s), (q, s, successes, closed_count(q, s))
    return dict(p=p, k=k, h=h, tested=s - 1, irreducible=successes)


if __name__ == '__main__':
    ranges = [(2, range(1, 9), range(1, 10)), (3, range(1, 6), range(1, 6)),
              (5, range(1, 4), range(1, 4)), (7, range(1, 4), range(1, 4)),
              (11, range(1, 3), range(1, 3)), (13, range(1, 3), range(1, 3))]
    data = [count(p, k, h) for p, ks, hs in ranges for k in ks for h in hs]
    Path(__file__).with_name('bluher-checks.json').write_text(json.dumps(data, indent=2)+'\n')
    print(f'{len(data)} fields/exponents, {sum(r["tested"] for r in data)} polynomials verified')
