#!/usr/bin/env python3
"""Exact identities and permutation checks for alternative q-Charlier at q=-1."""
from collections import deque
from itertools import product
from math import gcd
from pathlib import Path
import json
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

HERE = Path(__file__).resolve().parent
a, Y, v, A = sp.symbols("a Y v A")


def finite_sum_checks():
    gauss = [[1]]
    for n in range(1, 31):
        prev = gauss[-1]
        row = []
        for j in range(n+1):
            left = prev[j] if j < n else 0
            right = prev[j-1] if j else 0
            row.append(left + (-1)**(n-j)*right)
        gauss.append(row)
    for n in range(31):
        poly = 0
        for j in range(n+1):
            plus = sum((n+i) % 2 == 0 for i in range(j))
            minus = j-plus
            sign = (-1)**((j+j*(j-1)//2-(n-1)*j) % 2)
            poly += sign*gauss[n][j]*(1+a)**plus*(1-a)**minus*Y**j
        expected = (1-(1-a*a)*Y*Y)**(n//2)*(1-(1-a)*Y)**(n%2)
        assert sp.Poly(sp.expand(poly-expected), Y, a).is_zero, n
    return 31


def symbolic_checks():
    aa = (v*v-1)/(v*v+1)
    zz = (v*v+1)/(2*v)
    alpha0 = (v-1)**2/(2*A*v)
    alpha1 = -(v+1)**2/(2*A*v)
    rr = (v*v-1)/(2*A)
    checks = [
        zz*zz*(1-aa*aa)-1,
        alpha0-(zz-1)/A,
        alpha1-(-zz-1)/A,
        rr-aa/(A*(1-aa)),
        alpha0*alpha1+aa*aa*zz*zz/(A*A),
        alpha0/alpha1+((v-1)/(v+1))**2,
        (1+a)/(2*A*(1-a))*(1-a*a)-(1+a)**2/(2*A),
        (1+sp.I)**2-2*sp.I,
    ]
    for expression in checks:
        assert sp.cancel(expression) == 0
    matrix = sp.Matrix([[2,0,1],[0,2,1],[-1,-1,0]])
    form = smith_normal_form(matrix, domain=sp.ZZ)
    assert sorted(abs(form[i,i]) for i in range(3)) == [1,1,4]
    cases = []
    for d in range(1, 25):
        images = {((2*x+w) % d, (2*y+w) % d, (-x-y) % d)
                  for x,y,w in product(range(d), repeat=3)}
        assert len(images) == d**3//gcd(d,4)
        possible_k = {k for k in range(d) if any(
            (2*x-k) % d == (2*y-k) % d == (x+y) % d == 0
            for x,y in product(range(d), repeat=2))}
        expected = {0,d//2} if d % 4 == 0 else {0}
        assert possible_k == expected
        cases.append({"d":d,"kummer_degree":len(images),"intersection_degree":len(possible_k)})
    return {"rational_identities":len(checks),"smith_diagonal":[1,1,4],"modular_cases":cases}


def perm(d, v0=0, v1=0, b=0, w=0, u=1):
    vector = (v0,v1)
    return tuple(((j+b) % 2)*d + (u*r+vector[j]) % d
                 for j in range(2) for r in range(d)) + tuple(
        2*d+(u*r+w) % d for r in range(d))


def compose(p, other):
    return tuple(p[other[i]] for i in range(len(p)))


def generated(generators, expected):
    identity = tuple(range(len(generators[0])))
    seen, pending = {identity}, deque([identity])
    while pending:
        p = pending.popleft()
        for gen in generators:
            nxt = compose(gen,p)
            assert nxt in expected
            if nxt not in seen:
                seen.add(nxt)
                pending.append(nxt)
    assert seen == expected


def geometric_checks():
    cases = []
    for d in range(1,13):
        generic = {perm(d,x,y,b,w) for x,y,b,w in product(range(d),range(d),range(2),range(d))}
        assert len(generic) == 2*d**3
        generated([perm(d,1),perm(d,b=1),perm(d,w=1)],generic)
        cases.append({"d":d,"case":"generic","order":len(generic)})
        if d % 2 == 0:
            half = {perm(d,x,y,b,w) for x,y,b,w in product(range(d),range(d),range(2),range(d))
                    if (w-b) % 2 == 0}
            assert len(half) == d**3
            generated([perm(d,1),perm(d,b=1,w=1)],half)
            cases.append({"d":d,"case":"half","order":len(half)})
            ordinary = {perm(d,x,y,b,w) for x,y,b,w in product(range(d),range(d),range(2),range(d))
                        if (x+y-b) % 2 == 0}
            assert len(ordinary) == d**3
            generated([perm(d,1,-1),perm(d,1,0,1),perm(d,w=1)],ordinary)
            cases.append({"d":d,"case":"ordinary_exceptional","order":len(ordinary)})
        if d % 4 == 0:
            one = {perm(d,x,y,b,w) for x,y,b,w in product(range(d),range(d),range(2),range(d))
                   if (x-y+b-2*w) % 4 == 0}
            assert len(one) == d**3//2
            generated([perm(d,1,1),perm(d,2,0,w=1),perm(d,4),perm(d,-1,0,b=1)],one)
            cases.append({"d":d,"case":"one_four_divisibility","order":len(one)})
    return cases


def check_group(elements):
    for left,right in product(elements,repeat=2):
        assert compose(left,right) in elements


def arithmetic_examples():
    half = set()
    for sign in (0,1):
        subgroup = {perm(2,x,y,b,w) for x,y,b,w in product(range(2),repeat=4)
                    if (w-b) % 2 == sign}
        assert len(subgroup) == 8
        half |= subgroup
    assert len(half) == 16
    check_group(half)
    one_A1 = set()
    for u in (1,3):
        exponent = 0 if u == 1 else 3
        subset = {perm(4,x,y,b,w,u) for x,y,b,w in product(range(4),range(4),range(2),range(4))
                  if (x-y+b-2*w-exponent) % 4 == 0}
        assert len(subset) == 32
        one_A1 |= subset
    assert len(one_A1) == 64
    check_group(one_A1)
    one_A2 = set()
    for u in (1,3,5,7):
        exponent = (u-1)//2
        subset = {perm(4,x,y,b,w,u) for x,y,b,w in product(range(4),range(4),range(2),range(4))
                  if (x-y+b-2*w-exponent) % 4 == 0}
        assert len(subset) == 32
        one_A2 |= subset
    assert len(one_A2) == 128
    check_group(one_A2)
    return [{"B":"1/2","A":1,"d":2,"geometric_order":8,"arithmetic_order":16,"constants":"Q(sqrt(2))"},
            {"B":1,"A":1,"d":4,"geometric_order":32,"arithmetic_order":64,"constants":"Q(i)"},
            {"B":1,"A":2,"d":4,"geometric_order":32,"arithmetic_order":128,"constants":"Q(zeta_8)"}]


def main():
    result = {"status":"passed", "finite_sum_identities":finite_sum_checks(),
              "symbolic_checks":symbolic_checks(),"geometric_cases":geometric_checks(),
              "arithmetic_examples":arithmetic_examples(),
              "scope":"Exact normalization and group-action checks; infinite theorems proved in the report."}
    (HERE/"alternative_q_charlier_verification.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"status":result["status"],"finite_sum_identities":result["finite_sum_identities"],
                      "geometric_case_count":len(result["geometric_cases"]),
                      "arithmetic_examples":result["arithmetic_examples"]},indent=2))


if __name__ == "__main__":
    main()
