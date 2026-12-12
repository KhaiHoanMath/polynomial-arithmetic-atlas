"""Exact finite steps for the Legendre powers and a Laguerre exception.

This checks the short prime intervals, the four exceptional square-class
tables and the low degrees from the defining polynomials. The infinite
arguments are in the corresponding family chapters.
"""
from math import lcm
from sympy import Poly, Rational, assoc_laguerre, factorint, isprime, legendre, symbols

X, Y = symbols("X Y")


def square_class(value):
    value = Rational(value)
    assert value > 0
    result = 1
    for p, e in factorint(int(value.p * value.q)).items():
        if e % 2:
            result *= p
    return result


def folded(n):
    p = Poly(legendre(n, X), X)
    assert p.eval(1) == 1
    assert all(p.nth(i) == 0 for i in range(1 - n % 2, n + 1, 2))
    return Poly(sum(p.nth(2*j + n % 2)*Y**j for j in range(n//2 + 1)), Y).monic()


def prime_intervals():
    upper = [(4, 4, 7), (6, 8, 11), (9, 14, 17), (12, 20, 23), (15, 23, 29)]
    lower = [(7, 7, 5), (9, 10, 7), (13, 16, 11), (17, 19, 13),
             (20, 25, 17), (26, 28, 19), (29, 34, 23), (35, 37, 29)]
    for table, start, stop, omitted in ((upper, 4, 24, {5}), (lower, 6, 38, set(TABLE))):
        covered = set()
        for a, b, q in table:
            assert isprime(q)
            for n in range(a, b + 1):
                if table is upper:
                    assert n + n % 2 + 1 < q < 2*n
                    assert 0 < (2*n + 1 - q)//2 < n//2
                else:
                    assert 2*n < 3*q and q < n - 1 + n % 2
                    assert 0 < (q + 1)//2 - n % 2 < n//2
                covered.add(n)
        assert covered == set(range(start, stop)) - omitted


# n -> prime, monic irreducible factors, character of 1-w in the splitting field
TABLE = {
    6: (59, [Y+19, Y**2-15*Y+28], [1, -1]),
    8: (109, [Y-45, Y**3-15*Y**2+22*Y+21], [-1, 1]),
    11: (53, [Y**2+24*Y-17, Y**3-14*Y**2+6*Y-24], [-1, 1]),
    12: (31, [Y-9, Y**2+Y+10, Y**3-7*Y**2+10*Y-12], [1, -1, 1]),
}


def check_reductions():
    for n, (q, factors, signs) in TABLE.items():
        assert isprime(q) and set(signs) == {-1, 1}
        den, f = folded(n).clear_denoms(convert=True)
        assert den % q
        f = f.set_modulus(q)
        assert f.gcd(f.diff()).degree() == 0
        gs = [Poly(g, Y, modulus=q) for g in factors]
        degree = lcm(*(g.degree() for g in gs))
        product = Poly(1, Y, modulus=q)
        for g, sign in zip(gs, signs, strict=True):
            assert g.is_irreducible
            product *= g
            e = g.degree()
            power = (q - 1)*degree//(2*e)
            assert pow(int((-1)**e * g.eval(0)), power, q) == 1
            assert pow(int(g.eval(1)), power, q) == sign % q
        assert product == f.monic()


def small_degrees():
    for n, expected in [(2, (3, 1, 6)), (3, (15, 1, 10)),
                        (4, (105, 30, 70)), (5, (105, 70, 14))]:
        f = folded(n)
        m = n//2
        data = ((-1)**m * f.eval(0), f.discriminant(), f.eval(1)/4**m)
        assert tuple(map(square_class, data)) == expected
    assert pow(15, 2, 31) == 70 % 31
    ratio = (43 + 4*15)*pow(27, -1, 31) % 31
    assert ratio and pow(ratio, 10, 31) != 1
    f = Poly(assoc_laguerre(3, Rational(-2, 3), X), X, domain="QQ").monic()
    assert f.is_irreducible and f.discriminant() == 784


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    prime_intervals()
    check_reductions()
    small_degrees()
    print("PASS: Legendre prime ranges, residue square classes and low degrees, Laguerre cyclic cubic")
