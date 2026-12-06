#!/usr/bin/env python3
"""Exact finite checks supplementary to the all-degree proof.

Checks normalizations and the discriminant endpoint/leading-coefficient
identities, without treating finite computations as proof of all degrees.
"""
import json
from pathlib import Path
import sympy as s
x, u = s.symbols("x u")

def heat(p):
    n = s.degree(p, x)
    return s.expand(sum((-1)**k*s.diff(p,x,2*k)/(4**k*s.factorial(k)) for k in range(n//2+1)))

def d(n):
    return s.Rational(1, 2**(n*(n-1)//2))*s.prod(j**j for j in range(1,n+1))

def C(m,n):
    N=m+n
    return s.Rational(s.factorial(N)*s.factorial(m//2)*s.factorial(n//2), s.factorial(N//2)*s.factorial(m)*s.factorial(n))

def square(q):
    a,b=s.fraction(q)
    return a >= 0 and s.integer_nthroot(int(a),2)[1] and s.integer_nthroot(int(b),2)[1]

rows=[]
for N in range(2,10):
    h=heat(x**N)
    assert s.discriminant(h,x)==d(N)
    for m in range(1,N//2+1):
        n=N-m
        p=heat(x**m*(x-u)**n)
        disc=s.Poly(s.discriminant(p,x),u)
        assert disc.degree()==2*m*n
        assert disc.LC()==d(m)*d(n)
        assert disc.eval(0)==d(N)
        ratio=d(N)/(d(m)*d(n))
        assert square(ratio/C(m,n))
        # The evenness here is independent of the geometric criterion.
        assert s.expand(disc.as_expr().subs(u,-u)-disc.as_expr())==0
        factors=s.factor_list(disc.as_expr(),u)[1]
        geometric_discriminant_square=all(e%2==0 for _,e in factors)
        if N%2 and not square(C(m,n)):
            assert not geometric_discriminant_square
        rows.append({"m":m,"n":n,"degree":N,"discriminant_degree":disc.degree(),
          "criterion":str(C(m,n)),"criterion_is_square":square(C(m,n)),
          "discriminant_is_constant_times_square":geometric_discriminant_square})
report={"status":"passed","scope":"All two-center splits with 2 <= total degree <= 9; finite checks only", "rows":rows}
Path(__file__).with_suffix(".json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({"status":"passed","checks":len(rows),"max_degree":9}))
