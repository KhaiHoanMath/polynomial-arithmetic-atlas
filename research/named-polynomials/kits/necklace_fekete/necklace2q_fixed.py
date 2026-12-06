"""Exact resultant and house checks at q=5,7,11. No numerical roots are used."""
from itertools import combinations
import sys
import sympy as sp

u,v = sp.symbols('u v')
DATA = {
    5: ([(1,6),(2,6),(4,5),(6,5)],[(14,21,65),(116,7,-332)]),
    7: ([(1,6),(2,6),(3,5),(6,5)],[(22,35,-133),(284,9,-876)]),
    11: ([(1,12),(2,12),(5,11),(6,11),(10,11)],[(32,55,-210),(716,10,-984)]),
}


def power_sum(f, power):
    d = f.degree()
    coeff = f.all_coeffs()
    moments = [d]
    for j in range(1,power+1):
        value = -sum(coeff[i]*moments[j-i] for i in range(1,min(j,d+1)))
        if j <= d:
            value -= j*coeff[j]
        moments.append(value)
    return moments[-1]


def check(q):
    def P(x):
        return x**(2*q)-x**q-x**2+x
    H, remainder = sp.div(P(u)-P(v),u-v,v)
    assert not remainder
    reciprocal = sp.expand((u*v)**(2*q-1)*H.subs({u:1/u,v:1/v},simultaneous=True))
    resultant = sp.Poly(sp.resultant(H,reciprocal,v),u)
    assert resultant.degree() == 2*(2*q-1)**2
    known, noncyclo = DATA[q]
    for order, multiplicity in known:
        cyclo = sp.Poly(sp.cyclotomic_poly(order,u),u)
        quotient, remainder = divmod(resultant,cyclo**multiplicity)
        assert not remainder
        resultant = quotient
        for r in range(1,order+1):
            if sp.gcd(r,order)!=1:
                continue
            value = sp.Poly(H.subs(v,u**r),u)%cyclo
            assert value.is_zero == (r%order!=1%order)
            assert not (sp.Poly(sp.diff(P(u),u),u)%cyclo).is_zero
    _, factors = resultant.factor_list()
    assert all(e==1 for _,e in factors) and len(factors)==len(noncyclo)
    for factor, (degree,power,value) in zip(sorted((h for h,_ in factors),key=lambda h:h.degree()), noncyclo):
        assert factor.degree() == degree and factor.LC() == 1 and factor.is_irreducible
        assert power_sum(factor,power) == value
        # If every conjugate obeyed |z|^(qp) <= 7 at p≥7, the sum would be smaller.
        assert abs(value)**(7*q) > degree**(7*q)*7**power
    bad=[]
    for p in sp.primerange(q+1,4*q+1):
        marks=sp.divisors(2*q*p)
        if len({y-x for x,y in combinations(marks,2)}) != 28:
            bad.append(p)
    print('q',q,'fixed resultant and all power sums verified. Non-Golomb primes:',bad,flush=True)


if __name__ == '__main__':
    for q in (map(int,sys.argv[1:]) if sys.argv[1:] else DATA):
        check(q)
