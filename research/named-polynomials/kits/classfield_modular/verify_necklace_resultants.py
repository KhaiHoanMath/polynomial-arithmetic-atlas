"""Independent FLINT verification of reciprocal-pair elimination for necklace cores.

The resultant uses divided-difference monomials directly. The power sums are
traces computed in the monomial basis of the quotient by each irreducible factor.
"""
from flint import fmpz_mpoly_ctx, fmpz_poly
import sys


def check(q):
    context = fmpz_mpoly_ctx.get(('u', 'v'))
    u, v = context.gens()
    x = fmpz_poly([0, 1])
    n = 2*q-1
    h = sum(sign*u**i*v**(k-i)
            for k, sign in ((n, 1), (q-1, -1), (1, -1), (0, 1))
            for i in range(k+1))
    reversed_h = sum(c*u**(n-i)*v**(n-j) for (i, j), c in h.to_dict().items())
    coefficients = [0]*(2*n*n+1)
    for (i, j), coefficient in h.resultant(reversed_h, 'v').to_dict().items():
        assert j == 0
        coefficients[i] = coefficient
    polynomial = fmpz_poly(coefficients)
    assert polynomial.degree() == 2*n*n
    results = []
    for factor, multiplicity in polynomial.factor()[1]:
        degree = factor.degree()
        assert factor.leading_coefficient() == 1
        order = factor.is_cyclotomic()
        if order:
            results.append(('cyclotomic', int(order), multiplicity))
            continue
        for exponent in range(1, 160):
            image = x**exponent % factor
            trace = 0
            for j in range(degree):
                trace += image[j]
                image = (x*image) % factor
            if abs(trace)**(7*q) > degree**(7*q) * 7**exponent:
                results.append(('noncyclotomic', degree, multiplicity, exponent, int(trace)))
                break
        else:
            raise ValueError(f'No separating power sum for q={q}, degree {degree}.')
    print(q, sorted(results), flush=True)


if __name__ == '__main__':
    for q in map(int, sys.argv[1:]):
        check(q)
