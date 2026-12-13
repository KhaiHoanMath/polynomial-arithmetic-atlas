#!/usr/bin/env python3
"""Exact identity diagnostics for the uniform-matroid proof; not its proof."""
from time import perf_counter
import sympy as sp

start = perf_counter()
X, Y = sp.symbols('X Y')
identities = 0
discriminants = 0
for N in range(2, 21):
    for r in range(1, N):
        s = N-r
        B = sp.binomial(N, r)
        f = sp.Poly(sum(sp.binomial(N, i)*(X-1)**(r-i)
                        for i in range(r+1)), X)
        h = sp.Poly(sum(sp.binomial(N, i)*(Y-1)**(s-i)
                        for i in range(s+1)), Y)
        ode_f = X*(X-1)*f.diff().as_expr()-(r*X-N)*f.as_expr()-s*B
        ode_h = Y*(Y-1)*h.diff().as_expr()-(s*Y-N)*h.as_expr()-r*B
        assert sp.Poly(ode_f, X).is_zero
        assert sp.Poly(ode_h, Y).is_zero
        assert f.eval(0) == sp.binomial(N-1, r)
        assert f.eval(1) == B
        assert f.diff().eval(0) == sp.binomial(N-2, r-1)
        assert f.diff().eval(1) == sp.binomial(N, r-1)
        # Avoid rational simplification: multiply by (X-1)^s first.
        lhs = (X-1)**s*(f.as_expr()-B)
        lhs += sum(sp.binomial(N, i)*(X-1)**i for i in range(s+1))
        assert sp.Poly(lhs-X**N, X).is_zero
        if N <= 10:
            T = f.as_expr()+h.as_expr()-B
            disc = sp.Poly(sp.discriminant(T, X), Y)
            assert disc.degree() == s*(r-1)
            assert sp.gcd(disc, disc.diff()).degree() == 0
            discriminants += 1
        identities += 1

r, s, a, b = sp.symbols('r s a b')
N = r+s
collision = s*(N-s*b)+r*(N-r*a)-(N-r*a)*(N-s*b)
assert sp.expand(collision-r*s*(a+b-a*b)) == 0
print('VERIFIED', identities, 'uniform matroid parameter pairs: both ODEs,')
print('the four endpoint identities, and the exact hyperbola identity;')
print(discriminants, 'direct discriminants have the asserted degree and are squarefree;')
print('the critical-value collision identity holds symbolically in r,s,a,b.')
print('Elapsed seconds:', round(perf_counter()-start, 3))
