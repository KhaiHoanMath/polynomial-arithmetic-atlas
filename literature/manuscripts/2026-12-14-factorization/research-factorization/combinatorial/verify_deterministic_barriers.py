"""Exact, small symbolic checks for deterministic_completion_barriers.md.

These checks certify displayed identities and the explicit counterexample to
the single off-circle pair premise. They do not claim all-parameter
irreducibility or solve a rational-point problem.
"""
import sympy as s

z, u, a, c, y, x = s.symbols("z u a c y x")
F = [s.Integer(1)]
for n in range(1, 5):
    F.append(s.expand((z + 1)**n - sum(
        s.binomial(n, k) * (1-u)**(k-1) * F[n-k]
        for k in range(1, n+1))))
assert F[1] == z
assert F[2] == z*z + u
assert s.expand(F[3]-(z**3 + 3*u*z - u*(u+1))) == 0
quartic = z**4 + 6*u*z*z - 4*u*(u+1)*z + u*(u*u+7*u+1)
assert s.expand(F[4] - quartic) == 0

b = (6*u+a*a+4*u*(u+1)/a)/2
d = (6*u+a*a-4*u*(u+1)/a)/2
R = a**6 + 12*u*a**4 - 4*u*(u-1)**2*a*a - 16*u*u*(u+1)**2
assert s.factor((z*z+a*z+b)*(z*z-a*z+d)-quartic) == s.factor(R/(4*a*a))
N = c**3+12*c*c+8*c-32
assert s.expand(R.subs(a*a, c*u)/u**2 - (u*N-4*(c+4)*(u*u+1))) == 0
D = c*(c*c+12*c+16)*(c**3+12*c*c-64)
assert s.expand(N*N-64*(c+4)**2-D) == 0
assert s.discriminant(D, c) == 2**60 * 3**4 * 5
assert N.subs(c, -4) == 64

Q = y**7-7*y**5+14*y**3-8*y-1
LT = x**14-x**8-x**7-x**6+1
assert s.expand(x**7*Q.subs(y, x+1/x)-LT) == 0
displayed_sturm = [
    Q, 7*y**6-35*y**4+42*y*y-8,
    14*y**5-56*y**3+48*y+7,
    14*y**4-36*y*y+7*y+16,
    20*y**3+7*y*y-32*y-7,
    2377*y*y-812*y-2857,
    91423*y-271922, s.Integer(-1),
]
actual_sturm = s.sturm(Q, y)
assert len(actual_sturm) == len(displayed_sturm)
for given, exact in zip(displayed_sturm, actual_sturm):
    ratio = s.cancel(given/exact)
    assert not ratio.free_symbols and ratio > 0

def variations(endpoint):
    signs = []
    for poly in displayed_sturm:
        if endpoint == s.oo:
            sign = s.sign(s.LC(s.Poly(poly, y)))
        elif endpoint == -s.oo:
            sign = s.sign(s.LC(s.Poly(poly, y))) * (-1)**s.degree(poly, y)
        else:
            sign = s.sign(poly.subs(y, endpoint))
        if sign:
            signs.append(int(sign))
    return sum(left != right for left, right in zip(signs, signs[1:]))

assert [variations(t) for t in [-s.oo, -2, 2, s.oo]] == [6, 6, 2, 1]
print("Exact Frobenius–Euler identities, genus-two discriminant, and LT Sturm certificate verified.")
