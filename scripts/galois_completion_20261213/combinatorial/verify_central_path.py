#!/usr/bin/env python3
"""Exact diagnostics; the infinite theorem is the accompanying written proof."""
from math import factorial, gcd
import json
from pathlib import Path
import time
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

X, T = sp.symbols("X T")


def chebyshev_list(n):
    values = [sp.Integer(1), X]
    while len(values) <= n:
        values.append(sp.expand(X * values[-1] - values[-2]))
    return values


def check_identities():
    p = chebyshev_list(50)
    counts = dict(central_path_determinants=0, doubling_identities=0,
                  differential_identities=0, endpoint_derivatives=0,
                  simple_coprime_zero_fibers=0, block_norms=0)
    for r in range(1, 26):
        assert sp.expand(p[2*r] - p[r]**2 + p[r-1]**2) == 0
        counts['doubling_identities'] += 1
        # Independent tridiagonal determinant recurrence, potential at vertex r.
        previous, current = sp.Integer(1), X - (T if r == 1 else 0)
        for vertex in range(2, 2*r+1):
            following = sp.expand((X - (T if vertex == r else 0))*current-previous)
            previous, current = current, following
        assert sp.expand(current - p[2*r] + T*p[r]*p[r-1]) == 0
        counts['central_path_determinants'] += 1
        h = p[r] - T*p[r-1]
        linear = 2*(r+1)+2*r*T**2-(2*r+1)*T*X
        assert sp.expand((4-X**2)*sp.diff(h,X)-r*(2*T-X)*h-linear*p[r-1]) == 0
        counts['differential_identities'] += 1
        t_endpoint = sp.Rational(r+1,r)
        assert h.subs({X:2,T:t_endpoint}) == 0
        assert sp.diff(h,X).subs({X:2,T:t_endpoint}) == sp.Rational((r+1)*(2*r+1),6)
        assert sp.diff(h,X).subs({X:-2,T:-t_endpoint}) != 0
        counts['endpoint_derivatives'] += 2
        assert sp.gcd(p[r],p[r-1]) == 1
        assert sp.gcd(p[2*r],sp.diff(p[2*r],X)) == 1
        assert p[2*r].subs(X,0) == (-1)**r
        assert sp.diff(p[r]*p[r-1],X).subs(X,0) != 0
        counts['simple_coprime_zero_fibers'] += 1
        norm = sp.expand((-1)**r*h.subs(X,0))
        if r%2:
            assert norm == (-1)**((r-1)//2)*T
        else:
            assert norm == (-1)**(r//2)
        counts['block_norms'] += 1
    u,v,r = sp.symbols('u v r',real=True)
    b = u+sp.I*v
    z = (2*r*b+2*(r+1)/b)/(2*r+1)
    expected = v*(2*r-2*(r+1)/(u**2+v**2))/(2*r+1)
    assert sp.simplify(sp.im(sp.expand_complex(z))-expected) == 0
    assert sp.expand(p[6]-p[3]*p[2]-(X**2+X-1)*(X**4-2*X**3-2*X**2+3*X+1)) == 0
    return counts


def check_branch_discriminants():
    p = chebyshev_list(12)
    checked=[]
    for r in range(2,13):
        d=sp.Poly(sp.discriminant(p[r]-T*p[r-1],X),T)
        degree=d.degree()
        assert degree == 2*r-2
        assert d.gcd(d.diff()).degree() == 0
        assert d.eval(0) != 0
        reciprocal=sp.Poly(sum(coefficient*(-1)**exponent[0]*T**(degree-exponent[0])
                              for exponent,coefficient in d.terms()),T)
        assert d.gcd(reciprocal).degree() == 0
        assert sp.simplify(d.eval(sp.I)) != 0
        assert sp.simplify(d.eval(-sp.I)) != 0
        checked.append(dict(r=r,degree=degree))
    return checked


def make_permutation(r,a,sigma,c,rotations):
    return Permutation([a*sigma[k]+(c*j+rotations[k])%a
                        for k in range(2*r) for j in range(a)])


def groups_from_generators(r,a):
    identity=list(range(2*r)); zero=[0]*(2*r); generators=[]
    # Adjacent permutations in one block and the block swap generate W_r.
    for i in range(r-1):
        sigma=identity.copy(); sigma[i],sigma[i+1]=sigma[i+1],sigma[i]
        generators.append(make_permutation(r,a,sigma,1,zero))
    swap=list(range(r,2*r))+list(range(r))
    generators.append(make_permutation(r,a,swap,1,zero))
    supports=[list(range(2*r))] if r%2 else [list(range(r)),list(range(r,2*r))]
    for support in supports:
        for k in support[:-1]:
            rotations=zero.copy(); rotations[k],rotations[support[-1]]=1,-1
            generators.append(make_permutation(r,a,identity,1,rotations))
    geometric=PermutationGroup(generators)
    modulus=a if r%4 == 0 else 2*a
    arithmetic_generators=generators.copy()
    for c in range(1,modulus+1):
        if gcd(c,modulus) != 1: continue
        rotations=zero.copy()
        if r%4:
            for support in supports: rotations[support[0]]=(c-1)//2
        arithmetic_generators.append(make_permutation(r,a,identity,c,rotations))
    return geometric,PermutationGroup(arithmetic_generators),modulus


def check_permutation_groups():
    checked=[]
    for r in range(1,7):
        for a in range(1,7):
            geometric,arithmetic,modulus=groups_from_generators(r,a)
            relations=1 if r%2 else 2
            geom_order=2*factorial(r)**2*a**(2*r-relations)
            arith_order=geom_order*int(sp.totient(modulus))
            assert geometric.order() == geom_order
            assert arithmetic.order() == arith_order
            assert geometric.is_transitive() and arithmetic.is_transitive()
            if r==1 and a==2:
                assert geometric.is_abelian
                assert all(g.order()<=2 for g in geometric.generate_schreier_sims())
                assert not arithmetic.is_abelian
            checked.append(dict(r=r,a=a,geometric_order=geom_order,
                                arithmetic_order=arith_order,cyclotomic_modulus=modulus,
                                geometrically_transitive=True))
    return checked


def main():
    started=time.monotonic()
    result=dict(scope='Finite exact diagnostics; the infinite theorem is the written proof.',
                identities=check_identities(),branch_discriminants=check_branch_discriminants(),
                permutation_groups=check_permutation_groups())
    result['elapsed_seconds']=round(time.monotonic()-started,3)
    Path(__file__).with_name('central_path_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(passed=True,identities=result['identities'],
                          branch_discriminants=len(result['branch_discriminants']),
                          permutation_groups=len(result['permutation_groups']),
                          elapsed_seconds=result['elapsed_seconds']),indent=2))


if __name__ == '__main__': main()
