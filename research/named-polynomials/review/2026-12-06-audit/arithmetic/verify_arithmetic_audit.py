"""Exact supporting checks for the 2026-12-06 arithmetic audit.

Run with Python 3 and SymPy. The all-index proof is in audit.md and the
discriminant replacement; this script is a finite independent check.
"""

from bisect import bisect_right
from math import isqrt

import sympy as sp


def adler_moser_signed_resultants():
    x = sp.Symbol("x")
    # Complete homogeneous functions for exp(x*z + sum t_j*z**j).
    # Their odd-index Wronskians give Adler–Moser polynomials, up to
    # nonzero scalar and invertible rational reparametrization.
    times = {3: 1, 5: 2, 7: 3, 9: 5, 11: 7}
    h = [sp.Integer(1)]
    for k in range(1, 12):
        h.append(
            sp.expand(
                (x * h[k - 1]
                 + sum(j * a * h[k - j] for j, a in times.items() if j <= k))
                / k
            )
        )
    a = [sp.Integer(1)]
    for n in range(1, 7):
        w = sp.wronskian([h[2 * j - 1] for j in range(1, n + 1)], x)
        a.append(sp.Poly(w, x).monic().as_expr())

    def disc(f):
        # SymPy uses 0 for a constant polynomial; the empty-root product
        # convention needed in this identity is disc(1) = 1.
        return sp.Integer(1) if sp.degree(f, x) == 0 else sp.discriminant(f, x)

    for j in range(1, 6):
        f, b, c = a[j + 1], a[j - 1], a[j]
        assert sp.expand(sp.diff(f, x) * b - f * sp.diff(b, x)
                         - (2 * j + 1) * c**2) == 0
        assert disc(f) != 0
        quotient = sp.cancel(disc(f) / disc(b))
        expected = ((-1)**j * (2 * j + 1)**(2 * j + 1)
                    * (sp.resultant(f, c, x) / sp.resultant(b, c, x))**2)
        assert quotient == expected
    print("Verified the signed discriminant recurrence for j=1,...,5.")


def small_prime_interval_check():
    # Cullinan–Hajir Theorem 1/Table 1 handles every n >= 887 for q=4.
    # Check the small integer cases independently using Eratosthenes.
    bound = 2 * 887
    sieve = bytearray(b"\x01") * (bound + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            sieve[p*p:bound+1:p] = b"\x00" * ((bound - p*p) // p + 1)
    pools = {r: [p for p in range(2, bound + 1) if sieve[p] and p % 4 == r]
             for r in (1, 3)}
    exceptions = []
    for n in range(3, 887):
        options = pools[(2 * n - 1) % 4]
        i = bisect_right(options, n)
        if i == len(options) or options[i] >= 2*n:
            exceptions.append(n)
    assert exceptions == [5]
    print("Verified the modulo-4 prime interval through n=886; sole exception n=5.")


def reed_muller_exceptional_products():
    x, t = sp.symbols("x t")
    q = (x*x + 1)**2
    assert sp.expand((q + 2*x*(x*x-1)) * (q - 2*x*(x*x-1))) == x**8 + 14*x**4 + 1
    q = t**4 + 18*t*t + 1
    assert sp.expand((q + 6*t*(t*t+1)) * (q - 6*t*(t*t+1))) == t**8 + 254*t**4 + 1
    print("Verified the Reed–Muller exceptional products at m=3 and m=7.")


def brioschi_slide_discrepancy():
    x = sp.Symbol("x")
    f = x**5 - 10*x**3 + 45*x - 1
    assert sp.Poly(f - (x*x+x+1)*(x**3+x*x+1), x, modulus=2).is_zero
    assert sp.Poly(x*x+x+1, x, modulus=2).is_irreducible
    assert sp.Poly(x**3+x*x+1, x, modulus=2).is_irreducible
    q = sp.Poly(f, x, modulus=19)
    r = sp.Poly(x, x, modulus=19)
    for j in range(1, 6):
        r = (r**19).rem(q)
        if j == 1:
            assert q.gcd(r-sp.Poly(x, x, modulus=19)).degree() == 0
    assert (r-sp.Poly(x, x, modulus=19)).is_zero
    print("Verified Brioschi c=1: types (2,3) mod 2 and (5) mod 19 force S5.")


if __name__ == "__main__":
    adler_moser_signed_resultants()
    small_prime_interval_check()
    reed_muller_exceptional_products()
    brioschi_slide_discrepancy()
