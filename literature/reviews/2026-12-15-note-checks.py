"""Finite checks for the proof notes. Python 3 with SymPy 1.14.

The uniform arguments remain in the notes. These assertions check the
small examples, exceptional character relations and counterexamples.
"""
from math import comb, factorial

import sympy as S

X, Y, A, D, Z, q = S.symbols("X Y A D Z q")

# A quadratic character can disagree with the total permutation sign.
roots = (S.sqrt(2), -S.sqrt(2), 2*S.sqrt(2), -2*S.sqrt(2))
assert [roots.index(-r) for r in roots] == [1, 0, 3, 2]
assert S.kronecker_symbol(8, 3) == -1
assert 2*S.cos(3*S.pi/4) == -S.sqrt(2)

# A nonconstant interior law is essential in the random comparison.
# For n>=4, (n-1)! > n-1 >= phi(n), by induction. Check small instances.
for n in range(4, 16):
    assert S.Poly(X**n-2, X).is_irreducible
    assert n*S.totient(n) < factorial(n)

# Counterexample to a reciprocal denominator template without the
# specialization condition. The degree-2 polynomial degenerates at A=1/q.
W0, W1 = 1-Z+D, 1-q*Z+D*q**2
a = (1-A)*(1-A*q)
P1 = 2*(1-A)*Y
P2 = a*((q-1)*(1-D*q)*Y+q*Y**2)
assert S.degree(P2, Y) == 2 and P2.subs(A, 1/q) == 0
assert S.expand(a*W0*W1+P1*(1-A*q)*W1+P2 - a*(W0+Y)*(W1+q*Y)) == 0

# The three integral exceptions for the quartic and the square pullback.
def quartic(t):
    return (X**2+1)**2-t*X**3


for sign in (-1, 1):
    cubic = X**3-3*sign*X**2-X-sign
    assert S.expand(quartic(4*sign)-(X-sign)*cubic) == 0
    assert S.Poly(cubic, X).is_irreducible
assert S.expand(quartic(A**2).subs(X, X**2)-(X**4+1-A*X**3)*(X**4+1+A*X**3)) == 0

# Jacobi and Zernike examples, computed from two expressions for F.
def endpoint(n, order):
    polynomial = sum((-1)**j * comb(n+order, j+order) * comb(n+j+order, j) * Y**j
                     for j in range(n+1))
    assert S.expand(polynomial-S.jacobi(n, order, 0, 1-2*Y)) == 0
    return S.Poly(polynomial, Y)


def product(f):
    return S.Rational((-1)**f.degree()*f.TC(), f.LC())


def square(x):
    return S.sqrt(x).is_Rational is True


f = endpoint(3, 4)
assert f.as_expr() == 35-168*Y+252*Y**2-120*Y**3
assert f.is_irreducible and f.discriminant() == 504**2
assert endpoint(2, 6).as_expr() == S.expand((3*Y-2)*(15*Y-14))
for n, order in [(2, 2), (4, 6), (10, 6)]:
    f = endpoint(n, order)
    assert f.is_irreducible and not square(product(f))
    assert square(f.discriminant()/product(f))
f = endpoint(2, 2)
assert f.discriminant() == 40 and product(f) == S.Rational(2, 5)
assert S.Poly(f.as_expr().subs(Y, X**2), X).is_irreducible
# A Frobenius element flipping one pair at order 9.
f = endpoint(3, 9).as_expr().subs(Y, X**2)
factors = S.Poly(f, X, modulus=73).factor_list()[1]
assert sorted((g.degree(), m) for g, m in factors) == [(1, 1)]*4 + [(2, 1)]

# Joint characters and valuations in the cubic radical example.
f = Y**3-15*Y**2+39*Y-23
assert S.Poly(f, Y).is_irreducible and S.discriminant(f, Y) == 18**2*69
assert S.count_roots(f, 0, S.oo) == 3
assert S.Poly(f-Y*(Y+4)**2, Y, modulus=23).is_zero
assert S.Poly(f-(Y-5)*(Y-11)*(Y-12), Y, modulus=13).is_zero
assert [S.legendre_symbol(r, 13) for r in (5, 11, 12)] == [-1, -1, 1]

# Newton polygon of the translated Taylor polynomial.
s = S.Rational(1, 2)
t = S.Poly(sum(S.rf(s, j)*X**j/factorial(j) for j in range(6)), X).shift(1)
assert [S.factorint(int(c.p)).get(7, 0)-S.factorint(int(c.q)).get(7, 0)
        for c in reversed(t.all_coeffs())] == [1, 1, 1, 0, 1, 1]

print("Checked field characters, the two counterexamples, quartic identities, "
      "Jacobi and Zernike exceptions, cubic reductions and the Taylor polygon.")
