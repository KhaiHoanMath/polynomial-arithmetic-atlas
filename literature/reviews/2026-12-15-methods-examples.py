"""Exact checks on the nine worked examples. Run with Python 3 and SymPy 1.14.

These small instances supplement the uniform arguments on the Methods page.
They do not certify the family papers.
"""
from itertools import product
from math import comb

import sympy as s

X, t, u, z, a, x, y = s.symbols('X t u z a x y')

# A tame cubic with nonsquare discriminant.
assert s.discriminant(X**3 - 2, X) == -108
assert s.Poly(X**3 - 2, X).galois_group()[0].order() == 6

# For X^n-X the critical values are distinct, including n = 2.
for n in range(2, 15):
    f = X**n - X
    assert s.rem(f + s.Rational(n - 1, n) * X, s.diff(f, X), X) == 0
    branch = s.Poly(s.discriminant(f - t, X), t)
    assert branch.degree() == n - 1 and branch.is_sqf

# The parameter pullback can split even when variable composition does not.
for m in range(1, 13):
    assert len(s.factor_list(X**2 - u**m, X, u)[1]) == (2 if m % 2 == 0 else 1)
    assert s.Poly(X**(2*m) - t, X, t).is_irreducible

# A primitive rotation and inversion act on the two reciprocal packets.
for d in range(2, 17):
    f = X**(2*d) - (z**d + z**(-d)) * X**d + 1
    assert s.cancel(f.subs(X, z)) == s.cancel(f.subs(X, 1/z)) == 0
    rotation = s.combinatorics.Permutation(
        [(j+1) % d for j in range(d)] + [d + (j-1) % d for j in range(d)])
    inversion = s.combinatorics.Permutation([(j+d) % (2*d) for j in range(2*d)])
    group = s.combinatorics.PermutationGroup(rotation, inversion)
    assert group.order() == 2*d and group.is_transitive()
    assert inversion * rotation * inversion == ~rotation

# Al-Salam–Carlitz I with q = -1.
q = -1
U = [1, X - a - 1]
for j in range(1, 20):
    U.append(s.expand((X - (a+1)*q**j)*U[j] + a*q**(j-1)*(1-q**j)*U[j-1]))
    m, r = divmod(j+1, 2)
    assert s.expand(U[-1] - (X**2-a**2-1)**m * U[r]) == 0
assert s.Poly(a**2+1, a).is_sqf

# Enumerate the edge covers directly.
edges = [({0, 1}, x), ({1, 2}, y), ({2, 0}, z)]
covers = sum(s.prod(w for _, w in chosen)
             for flags in product((0, 1), repeat=3)
             for chosen in [[e for e, bit in zip(edges, flags) if bit]]
             if len(set().union(*(v for v, _ in chosen))) == 3)
assert covers == x*y + x*z + y*z + x*y*z
assert s.factor(covers.subs({x:X, y:X, z:X})) == X**2*(X+3)

# The Moore identity in five characteristics and at nonprime field sizes.
for p in (2, 3, 5, 7, 11):
    for q in (p, p*p):
        f = x*X**q - x**q*X - 1
        diff = f.subs(X, X + t*x) - f - (t**q-t)*x**(q+1)
        assert s.Poly(diff, X, t, x, modulus=p).is_zero
        assert s.cancel(f.subs(X, 1/X)*X**q + X**q + x**q*X**(q-1) - x) == 0

# Three square roots in one biquadratic field.
assert s.minpoly(s.sqrt(2)+s.sqrt(3), X) == X**4 - 10*X**2 + 1
assert s.sqrt(2)*s.sqrt(3) == s.sqrt(6)

# Count the fair-sign strings with a root at one without sampling.
for n in range(2, 16):
    count = sum(sum(signs) == 0 for signs in product((-1, 1), repeat=n+1))
    assert count == (comb(n+1, (n+1)//2) if n % 2 else 0)
print('Exact checks passed for all nine worked examples.')
