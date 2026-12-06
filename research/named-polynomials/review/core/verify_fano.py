"""Exact Fano incidence certificate for the two arithmetically equivalent septics.
Run with python-flint installed: python verify_fano.py
"""
from itertools import combinations
from flint import fmpz_mat, fmpz_poly, nmod_poly

f = fmpz_poly([3, -7, 0, 0, 0, 0, 0, 1])
g = fmpz_poly([9, -21, -42, 0, 14, 0, 0, 1])
triples = list(combinations(range(7), 3))
index = {triple: i for i, triple in enumerate(triples)}
compound = fmpz_mat(35, 35)
for col, triple in enumerate(triples):
    for pos, a in enumerate(triple):
        # Multiplication by X on Q[X]/(f), in the ascending power basis.
        images = [(a + 1, 1)] if a < 6 else [(0, -3), (1, 7)]
        for b, coefficient in images:
            term = list(triple)
            term[pos] = b
            if len(set(term)) == 3:
                swaps = sum(i > j for i, j in combinations(term, 2))
                compound[index[tuple(sorted(term))], col] += coefficient * (-1)**swaps
P = compound.charpoly()
assert divmod(P, g)[1] == 0
for prime, expected in [(2, [7]), (13, [1, 2, 4]), (17, [1, 3, 3])]:
    factors = nmod_poly(f.coeffs(), prime).factor()[1]
    assert all(exp == 1 for _, exp in factors)
    assert sorted(h.degree() for h, _ in factors) == expected
prime = 1879
roots = [194, 508, 968, 996, 1472, 1581, 1797]
assert all(f(a) % prime == 0 for a in roots)
sums = [sum(roots[i] for i in t) % prime for t in triples]
assert len(set(sums)) == 35
lines = [t for t, value in zip(triples, sums) if g(value) % prime == 0]
assert lines == [(0,1,3),(0,2,4),(0,5,6),(1,2,6),(1,4,5),(2,3,5),(3,4,6)]
assert len({p for line in lines for p in combinations(line, 2)}) == 21
print("Fano-plane incidence, additive compound and three Frobenius types verified.")
