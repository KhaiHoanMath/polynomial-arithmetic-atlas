"""Exact diagnostics for the complete cyclic-cover appendix.

The proof is symbolic and unbounded. These checks independently factor
selected binomials over cyclotomic number fields, test all character
formulas on a finite grid, and verify the three polynomial examples.
"""
from fractions import Fraction
from math import gcd
from functools import reduce
from pathlib import Path
import json
import sympy as S


def divisors(n):
    return [h for h in range(1,n+1) if n % h == 0]


def classify(d, h, epsilon):
    assert d % h == 0
    epsilon = Fraction(epsilon)
    assert epsilon
    if abs(epsilon) == 1:
        k = 2 if epsilon < 0 and h % 2 == 0 and (d//h) % 2 else 1
        return dict(k=k, s=h//k, a=None, m=None, Delta=None,
                    epsilon=epsilon)
    values = dict(S.factorint(abs(epsilon.numerator)))
    for p,e in S.factorint(epsilon.denominator).items():
        values[p] = values.get(p,0)-e
    values = {int(p):int(e) for p,e in values.items() if e}
    g = reduce(gcd, map(abs,values.values()))
    a, m = gcd(g,h), h//gcd(g,h)
    D = 1
    for p,e in values.items():
        if (e//g) % 2:
            D *= p
    assert D > 1
    Delta = D if D % 4 == 1 else 4*D
    if m % 2:
        k = (2*m if epsilon < 0 and h % 2 == 0 and (d//h) % 2
             else m)
    else:
        if epsilon > 0 or m % 4 == 0 or (d//h) % 2 == 0:
            half = d % Delta == 0
        else:
            half = (2*d) % Delta == 0 and d % Delta != 0
        k = m//2 if half else m
    assert h % k == 0
    return dict(k=k,s=h//k,a=a,m=m,Delta=Delta,epsilon=epsilon)


def character(data, u):
    assert u % 2
    e, s = data['epsilon'], data['s']
    value = 0 if e > 0 else (u-1)//2
    if data['m'] is not None and 2*data['k'] == data['m']:
        chi = int(S.kronecker_symbol(data['Delta'],u))
        assert chi in (-1,1)
        value += data['a']*((1-chi)//2)
    return value % s


def check_character_grid():
    cases = cocycles = lifts = 0
    bases = [Fraction(2),Fraction(3),Fraction(5),Fraction(6),
             Fraction(7),Fraction(10),Fraction(2,3)]
    for d in range(1,33):
        units = [u for u in range(1,2*d+1,2) if gcd(u,d)==1]
        representatives = {}
        for u in units:
            representatives.setdefault(u % d,u)
        units = list(representatives.values())
        for h in divisors(d):
            epsilons = {Fraction(1),Fraction(-1)}
            for q in bases:
                for g in range(1,7):
                    epsilons.update((q**g,-q**g))
            for epsilon in epsilons:
                data = classify(d,h,epsilon)
                s = data['s']
                assert h % s == 0 and d % s == 0
                for u in units:
                    # The next odd lift of the same residue class.
                    step = d if d % 2 == 0 else 2*d
                    assert character(data,u) == character(data,u+step)
                    lifts += 1
                    for v in units:
                        assert (character(data,u*v)-u*character(data,v)
                                -character(data,u)) % s == 0
                        cocycles += 1
                cases += 1
    return dict(cases=cases,odd_lift_checks=lifts,cocycle_checks=cocycles)


def check_number_field_factors():
    X = S.Symbol('X')
    zeta = {
        1:None,2:None,3:(-1+S.sqrt(3)*S.I)/2,4:S.I,
        6:(1+S.sqrt(3)*S.I)/2,8:(1+S.I)/S.sqrt(2),
        12:(S.sqrt(3)+S.I)/2}
    cases = [
        (1,1,2),(2,2,2),(2,2,-1),(2,2,-4),
        (3,3,-8),(3,3,2),(4,2,-4),(4,4,-1),
        (4,4,-2),(4,4,2),(4,4,4),(4,4,-4),
        (4,4,-16),(4,4,16),(6,3,-8),(6,6,-27),
        (6,6,27),(8,4,4),(8,4,-1),(8,8,2),
        (8,8,-4),(8,8,-16),(8,8,-64),(12,4,-9),
        (12,4,-36),(12,4,Fraction(-4,9)),(12,6,3),
        (12,6,-27)]
    output = []
    for d,h,epsilon in cases:
        data = classify(d,h,epsilon)
        epsilon = Fraction(epsilon)
        polynomial = X**h-S.Rational(epsilon.numerator,epsilon.denominator)
        kwargs = {} if zeta[d] is None else {'extension':zeta[d]}
        coefficient,factors = S.factor_list(polynomial,X,**kwargs)
        degrees = [S.degree(f,X) for f,e in factors]
        assert all(e == 1 for f,e in factors)
        assert degrees == [data['k']]*data['s'], (d,h,epsilon,degrees,data)
        assert S.simplify(coefficient*S.prod(f**e for f,e in factors)
                          -polynomial) == 0
        output.append(dict(d=d,h=h,epsilon=str(epsilon),
                           relative_degree=data['k'],factor_count=data['s']))
    return output


def check_examples():
    expected = [(4,4,-4,1,4),(4,4,-2,4,1),(8,8,2,4,2)]
    for d,h,e,k,s in expected:
        data = classify(d,h,e)
        assert (data['k'],data['s']) == (k,s)
    data = classify(4,4,-4)
    assert [character(data,u) for u in (1,3)] == [0,3]
    X,t = S.symbols('X t')
    for B,d in [(4,4),(2,4),(-2,8)]:
        T = S.Rational(B*B-1,B)+t**d
        polynomial = S.expand((B+X**d)**2-T*(B+X**d)-1)
        assert polynomial.coeff(X,0) == -B*t**d
    return 3


def main():
    factors = check_number_field_factors()
    result = dict(status='passed',number_field_factorizations=factors,
                  character_grid=check_character_grid(),
                  explicit_examples=check_examples(),
                  scope='Diagnostics only; the appendix proves all degrees.')
    path = Path(__file__).with_name('zero_base_cyclic_cover_checks.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:(len(v) if k=='number_field_factorizations' else v)
                      for k,v in result.items()},indent=2))


if __name__ == '__main__':
    main()
