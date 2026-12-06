"""Rebuild each reciprocal trace and validate all recorded Frobenius witnesses."""
from math import gcd
from pathlib import Path
import json
import sys

from flint import fmpz_poly, nmod_poly
from sympy import divisors, factorint, isprime

from modular_group import SymmetricCertificate


def residual(p, q):
    n = p*q
    orders = set(divisors(p-1)) | set(divisors(q-1)) | set(divisors(gcd(n+1, p+q)))
    orders -= {1, q}
    f = fmpz_poly([int(gcd(i, n) == 1) for i in range(n)]).right_shift(1)
    for order in sorted(orders):
        f, remainder = divmod(f, fmpz_poly.cyclotomic(int(order)))
        assert not remainder
    result = list(map(int, f.coeffs()))
    assert result == list(reversed(result)) and len(result)%2 == 1
    return result


def trace_mod(coefficients, prime):
    # Clenshaw recurrence for f(X)/X^m in X+X^(-1).
    m = (len(coefficients)-1)//2
    first = second = nmod_poly([], prime)
    for j in range(m, 0, -1):
        value = first.left_shift(1)-second+coefficients[m+j]
        second, first = first, value
    return first.left_shift(1)-2*second+coefficients[m]


def discriminant_class(p, q):
    if p % q == 1:
        return q if (p % 4, q % 4) == (3, 1) else -q
    return -1 if (p % 4, q % 4) == (1, 1) else 1


def verify_row(row):
    n, p, q = row['n'], row['p'], row['q']
    assert p > q > 2 and isprime(p) and isprime(q) and n == p*q
    f = residual(p, q)
    m = (len(f)-1)//2
    a = discriminant_class(p, q)
    assert m == row['m'] and a == row['squareclass']
    group = SymmetricCertificate(m)
    different_squareclasses = a == 1
    for prime, expected in row['primes']:
        assert isprime(prime) and prime > 2 and a % prime
        g = trace_mod(f, prime)
        assert g.degree() == m and g.gcd(g.derivative()).degree() == 0
        factors = g.factor()[1]
        assert all(e == 1 for h, e in factors)
        parts = sorted(h.degree() for h, e in factors)
        assert parts == expected
        group.update(parts)
        sign = (-1)**(m-len(parts))
        different_squareclasses |= (sign%prime != pow(a, (prime-1)//2, prime))
    assert group.complete() and different_squareclasses


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('fekete_groups.json')
    rows = json.loads(path.read_text())
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 10001
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else 11000
    expected = []
    for n in range(10001, 11001, 2):
        factors = factorint(n)
        if len(factors) == 2 and max(factors.values()) == 1:
            expected.append(n)
    assert sorted(r['n'] for r in rows) == expected
    for row in rows:
        if lo <= row['n'] <= hi:
            verify_row(row)
            print('verified Fekete n =', row['n'], flush=True)
