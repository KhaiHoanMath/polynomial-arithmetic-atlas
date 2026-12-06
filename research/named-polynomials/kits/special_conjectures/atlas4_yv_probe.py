from flint import fmpz_poly, nmod_poly
from math import isqrt
import sys
import sympy as sp

X = fmpz_poly([0, 1])


def polys(nmax):
    a, b = fmpz_poly([1]), X
    for n in range(1, nmax + 1):
        r = int(n % 3 == 1)
        assert all(not t for i, t in enumerate(b.coeffs()) if i % 3 != r)
        c = fmpz_poly(b.coeffs()[r::3])
        yield n, b, c
        d = b.derivative()
        num = X * b * b - 4 * (b * d.derivative() - d * d)
        q, rem = divmod(num, a)
        assert not rem
        a, b = b, q


def sq(s):
    return s >= 0 and isqrt(s) ** 2 == s


def cube(s):
    return sp.integer_nthroot(abs(s), 3)[1]


if __name__ == "__main__":
    for n, b, R in polys(int(sys.argv[1])):
        if n < 2:
            continue
        d = R.degree()
        N = (-1) ** d * int(R[0])
        # Discriminant pass at lower n for exact classification.
        D = int(R.discriminant())
        print(
            n,
            d,
            "square",
            sq(D),
            "minus3",
            D < 0 and sq(-3 * D),
            "cube",
            cube(N),
            "squareclass",
            sp.factorint(D) if n <= 4 else "",
            flush=True,
        )
