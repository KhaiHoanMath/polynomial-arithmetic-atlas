#!/usr/bin/env python3
"""Exact boundary checks and independent checks of the cyclotomic recipe."""
from fractions import Fraction
import json
from flint import fmpz_poly, nmod_poly
from common import collision_pairs, core_coefficients, known_cyclotomic_degree
from cyclotomic import cyclotomic_orders, phi

pairs = collision_pairs()
assert len(pairs) == 53
assert sum(q < 67 for p,q in pairs) == 35
assert sum(67 <= q < 131 for p,q in pairs) == 18

# The only pair outside the strict derivative-dominance inequality.
P70 = nmod_poly([0]+core_coefficients(7,5),11)
assert P70.degree() == 70 and P70.gcd(P70.derivative()).degree() == 0

# Enumerate the ranks/types, not any finite approximation to the infinite primes.
for r in range(7):
    for t in range(1,r+2):
        assert t*2**(r-t+1) <= 64
for r in range(6):
    for t in range(r+2):
        if t == 0:
            assert 4*(r+1)*2**r <= 768
        else:
            slope = t*Fraction(2)**(r-t+1)
            intercept = 2*slope+4*(r+1-t)*Fraction(2)**(r-t)
            assert slope <= 32 and intercept <= 384
assert 2*71*(67-64)+31 == 457 > 384
assert 2*71*67-1 == 9513 > 768

# Diagnostics of the formula's implementation. The all-parameter proof is Mann's
# theorem and the exact Ramanujan trace identity in the manuscript.
examples = [(7,5),(11,5),(13,7),(19,13),(47,23),(61,59),
            (71,67),(131,127),(137,131)]
degrees = []
for p,q in examples:
    orders = cyclotomic_orders(p,q)
    C = fmpz_poly([1])
    for m in orders:
        C *= fmpz_poly.cyclotomic(m)
    F = fmpz_poly(core_coefficients(p,q))
    quotient,remainder = divmod(F,C)
    assert remainder == 0
    assert C.degree() == sum(phi(m) for m in orders)
    assert C.degree() == known_cyclotomic_degree(p,q)
    assert F.gcd(fmpz_poly(list(reversed(F.coeffs())))) == C
    assert quotient[0] == 1 and quotient.degree() % 2 == 1
    degrees.append({'p':p,'q':q,'cyclotomic_orders':orders,
                    'residual_degree':quotient.degree()})
print(json.dumps({'finite_collision_pairs':53,'finite_seeds':35,
                  'uniform_seeds':18,'P70_squarefree_modulo':11,
                  'circuit_bounds_verified':True,'cyclotomic_examples':degrees},indent=2))
