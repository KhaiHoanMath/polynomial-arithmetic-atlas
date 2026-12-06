"""Exact checks for first-order Reed–Muller and dual weight enumerators (python-flint)."""
from math import comb
from flint import fmpz_poly


X = fmpz_poly([0, 1])


def dual_enumerator(w):
    n = 2 * w
    # MacWilliams transform of the three distinct weight terms.
    coefficients = [0] * (n + 1)
    for k in range(0, n + 1, 2):
        half = k // 2
        numerator = 2 * comb(n, k) + (4*w-2) * (-1)**half * comb(w, half)
        coefficient, remainder = divmod(numerator, 4*w)
        assert remainder == 0
        coefficients[k] = coefficient
    return fmpz_poly(coefficients)


def factor_degrees(f):
    factors = f.factor()[1]
    assert all(multiplicity == 1 for _, multiplicity in factors)
    return sorted(g.degree() for g, _ in factors)


for m in range(2, 10):
    w = 2**(m-1)
    f = X**(2*w) + (4*w-2)*X**w + 1
    expected = [w, w] if m in (3, 7) else [2*w]
    assert factor_degrees(f) == expected
    dual = dual_enumerator(w)
    assert dual.degree() == 2*w and dual(0) == 1 and dual(1) == 2**(2*w-m-1)
    if m <= 7:
        assert factor_degrees(dual) == expected
    if m == 3:
        a, b = (X**2 + 1)**2, 2*X*(X**2-1)
        assert f == (a-b)*(a+b)
    if m == 7:
        t = X**16
        a, b = t**4 + 18*t**2 + 1, 6*t*(t**2+1)
        assert f == (a-b)*(a+b)
print('Verified first-order Reed–Muller factorizations for m=2..9, dual factorizations for m=2..7, and both exceptional products.')
