"""Check the degree-six norm comparison and lifted rational-root complements."""
from fractions import Fraction
from math import comb, isqrt
from flint import fmpz_poly
from sympy import Poly, expand, symbols

T, a, b, d, e, f, g = symbols("T a b d e f g")
U, V, W = T**2+d*T+g, b*T+f, a*T+e
Q = Poly(U**3+T*V**3+T**2*W**3-3*T*U*V*W, T)
assert expand(Q.nth(1)-f**3-3*g*(g*d-f*e)) == 0
A = [Q.nth(j).subs({b: 0, e: 0}) for j in (5, 4, 3)]
assert expand(A[0]-3*d-a**3) == 0
assert expand(A[1]-3*(g+d**2-a*f)) == 0
assert expand(A[2]-d*A[1]-d*(3*g-2*d**2)) == 0
assert 90 * Fraction(101, 100)**3 * 4 < 375
assert 15 * Fraction(101, 100)**4 < 16
pairs = 0
for h in (3, 5):
    for t in range(-6561, 6562):
        if t not in (0, 1):
            v = abs(1 - t**h)
            assert h * isqrt(v//h)**2 != v
            pairs += 1
    n = h + 1
    rho = Fraction(1, 6562**h)
    # Divide the circle estimate by rho to see monotonicity.
    assert n - sum(comb(n, j)*rho**(j-1) for j in range(2, n+1)) > 2 + rho
    assert 9 * h**6 < 6562**(h-2)
assert pairs == 26242
print("Residual trace obstruction,", pairs, "exact square tests and both tail estimates passed.")

X = fmpz_poly([0, 1])
checks = 0
for n in (4, 6):
    for eps in (-1, 1):
        for t in range(-18, 19):
            c = t**n + eps*t
            if c == 0:
                continue
            R, rem = divmod(X**n+eps*X-c, X-t)
            assert not rem and R.degree() == n-1
            for exponent in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15):
                factors = R(X**exponent).factor()[1]
                assert len(factors) == 1 and factors[0][1] == 1
                assert factors[0][0].degree() == (n-1)*exponent
                checks += 1
print("Norm identity, coefficient bounds and", checks, "checks of lifted complements passed.")
