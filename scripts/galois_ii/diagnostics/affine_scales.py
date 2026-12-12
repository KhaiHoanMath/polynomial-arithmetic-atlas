"""Reproduce the short certificates in the affine and Al-Salam–Chihara notes."""
from math import comb

from sympy import Poly, Rational, discriminant, expand, ff, symbols


def charlier_discriminants():
    y, B = symbols("Y B")
    expected = {
        3: ([3, 4, 1, 4], [3, 2, 0]),
        4: ([5, 4, 6, 2, 3, 5, 4], [6, 5, 1, 0]),
        6: ([1, 2, 0, 3, 1, 3, 0, 1, 3, 2, 5, 1, 6, 2, 5, 1],
            [15, 14, 12, 11, 9, 8, 7, 6, 3, 2, 1, 0]),
    }
    for n, (coefficients, degrees) in expected.items():
        f = sum(comb(n, j) * ff(y, j) * (-B)**(n-j) for j in range(n+1))
        D = Poly(discriminant(f, y), B, modulus=7)
        assert D.degree() == comb(n, 2)
        assert [int(a) % 7 for a in D.all_coeffs()] == coefficients
        a, b = D, D.diff()
        actual = []
        while not a.is_zero:
            actual.append(a.degree())
            if b.is_zero:
                break
            a, b = b, a % b
        assert actual == degrees
        print("Charlier discriminant modulo 7", n, coefficients, degrees)


def low_degree_factors():
    # Put c = h^2 and W = X^(d/2) to check every even d simultaneously.
    y, s, h, w = symbols("Y s h W")
    for F, B, shift in [
        ((y-s)**2-y, 0, 0),
        ((y-s-2)**2-(s+2), -Rational(1, 4), -Rational(7, 4)),
    ]:
        u = h**2*w**2-s+shift
        assert expand(F.subs(y, B+h**2*w**2) - (u+h*w)*(u-h*w)) == 0
    print("Quadratic factors under all even powers verified")


def zero_base():
    x, y, a, b = symbols("X Y a b")
    Q1 = y-a-b
    Q2 = y*Q1-(1-a*b)
    Q3 = y*Q2-Q1
    assert discriminant(x**3-3*x-2*y, x) == 108*(1-y**2)
    product = -108**3*Q3.subs(y, 1)*Q3.subs(y, -1)
    assert expand(product-3*(648*(a*b-1))**2) == 0
    print("Al-Salam–Chihara cubic fiber product has square class 3")


if __name__ == "__main__":
    charlier_discriminants()
    low_degree_factors()
    zero_base()
