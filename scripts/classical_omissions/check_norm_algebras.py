#!/usr/bin/env python3
"""Exact integer and characteristic-two identities accompanying the proofs.

These certificates check formulas and smoothness witnesses. They do not infer
any infinite-family irreducibility or Galois theorem from finite examples.
Run: python check_norm_algebras.py --output /path/to/report.json
"""
import argparse
import json
from pathlib import Path
import sympy as s

checks = []

def equal(name, left, right=0):
    difference = s.expand(left-right)
    assert difference == 0, (name, difference)
    checks.append({"name": name, "passed": True})

def true(name, condition):
    assert condition, name
    checks.append({"name": name, "passed": True})

def dot(v, w):
    return sum(a*b for a, b in zip(v, w))

def cross(v, w):
    return (v[1]*w[2]-v[2]*w[1],
            v[2]*w[0]-v[0]*w[2],
            v[0]*w[1]-v[1]*w[0])

def zorn(prefix):
    t = s.symbols(prefix+"0:8")
    return (t[0], t[1:4], t[4:7], t[7])

def norm(x):
    a, v, w, b = x
    return a*b+dot(v, w)

def trace(x):
    return x[0]+x[3]

def mul(x, y):
    a, u, v, b = x
    c, w, z, d = y
    vz, uw = cross(v, z), cross(u, w)
    return (a*c-dot(u, z),
            tuple(a*w[i]+d*u[i]+vz[i] for i in range(3)),
            tuple(c*v[i]+b*z[i]+uw[i] for i in range(3)),
            b*d-dot(v, w))

def scale(c, x):
    return (c*x[0], tuple(c*v for v in x[1]),
            tuple(c*v for v in x[2]), c*x[3])

def translate(T, x):
    return (T-x[0], tuple(-v for v in x[1]),
            tuple(-v for v in x[2]), T-x[3])

zero = (s.Integer(0), (0,0,0), (0,0,0), s.Integer(0))
one = (s.Integer(1), (0,0,0), (0,0,0), s.Integer(1))
x, y, z = zorn("x"), zorn("y"), zorn("z")
a, b, c, T, t, Y, X = s.symbols("a b c T t Y X")

equal("Zorn plus-sign norm is multiplicative over the integers", norm(mul(x,y)), norm(x)*norm(y))
equal("Octonion triple trace reassociates over the integers", trace(mul(mul(x,y),z)), trace(mul(x,mul(y,z))))
equal("Normalized octonion norm", norm(one), 1)
equal("Octonion characteristic quadratic", norm(translate(T,x)), T**2-trace(x)*T+norm(x))
true("Characteristic-two octonion trace is a nonzero polynomial", trace(x) != 0)
equal("Octonion norm-cone smoothness witness", s.diff(norm(x), x[3]).subs({x[0]:1}), 1)

def albert(a,b,c,x,y,z):
    return a*b*c-a*norm(x)-b*norm(y)-c*norm(z)+trace(mul(mul(x,y),z))

N = s.expand(albert(a,b,c,x,y,z))
A = b*c-norm(x)
B = -b*norm(y)-c*norm(z)+trace(mul(mul(x,y),z))
equal("Albert Gauss decomposition", N, a*A+B)
equal("Albert leading coefficient in first diagonal coordinate", s.diff(N,a), A)
equal("Albert nondivisibility witness: A vanishes", A.subs({b:0, **{v:0 for v in s.flatten(x)}}), 0)
equal("Albert nondivisibility witness: B is minus c times n(z)", B.subs({b:0, **{v:0 for v in s.flatten(x)}}), -c*norm(z))
true("Albert nondivisibility witness is nonzero", s.expand(-c*norm(z)) != 0)

C = s.expand(albert(T-a,T-b,T-c,scale(-1,x),scale(-1,y),scale(-1,z)))
tr = a+b+c
S = a*b+b*c+c*a-norm(x)-norm(y)-norm(z)
equal("Albert cubic characteristic identity", C, T**3-tr*T**2+S*T-N)
equal("Albert diagonal characteristic specialization", albert(T-a,T-b,T-c,zero,zero,zero), (T-a)*(T-b)*(T-c))
section = s.expand(albert(T,T-1,T-c,zero,zero,scale(-t,one)))
equal("Albert transposition specialization", section, (T-c)*(T**2-T-t**2))
equal("Albert transposition-section discriminant", s.discriminant(section,T), (1+4*t**2)*(c**2-c-t**2)**2)
equal("Albert norm-cone smoothness witness", s.diff(albert(a,b,c,zero,zero,zero),c).subs({a:1,b:1,c:0}), 1)

as_shift = s.Poly(((Y+t)**2-(Y+t)-t**2)-(Y**2+Y+t),Y,t, modulus=2)
true("Characteristic-two quadratic shift is Artin-Schreier Y^2+Y+t", as_shift.is_zero)
for p in (2,3,5):
    true(f"Transposition-section discriminant remains nonzero modulo {p}",
         not s.Poly(s.discriminant(section,T),c,t,modulus=p).is_zero)

qtr, qn, qs = s.symbols("qtr qn qs")
R = X**2+X
oct_as = s.Poly(R**2-qtr*R+qn,X,qtr,qn,modulus=2)
equal("Characteristic-two octonion Artin-Schreier pullback identity",
      oct_as.as_expr(), X**4+(1+qtr)*X**2+qtr*X+qn)
albert_as = s.Poly(R**3-qtr*R**2+qs*R-qn,X,qtr,qn,qs,modulus=2)
true("Albert Artin-Schreier pullback has degree six", albert_as.degree(X)==6)
true("Octonion Artin-Schreier pullback has degree four", oct_as.degree(X)==4)

report = {
    "description": "Exact checks of classical Zorn/Albert norm identities, characteristic polynomials, the transposition section, smoothness witnesses, and separable characteristic-two pullbacks.",
    "scope": "Identity certificates only. The HTML supplies proofs of all-characteristic and all-form irreducibility, exact Galois groups, regularity, and rational pullback statements.",
    "sympy_version": s.__version__,
    "checks_passed": len(checks),
    "checks": checks,
    "displayed_identities": {
        "octonion_norm": "ab + v dot w",
        "Albert_characteristic": "T^3-(a+b+c)T^2+(ab+bc+ca-n(x)-n(y)-n(z))T-N",
        "Albert_section": str(s.factor(section)),
        "section_discriminant": str(s.factor(s.discriminant(section,T))),
        "char2_quartic": str(oct_as.as_expr()),
        "char2_sextic": str(albert_as.as_expr())
    }
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path,
                    default=Path(__file__).with_name("norm_algebra_certificate.json"),
                    help="JSON report destination; use a temporary path in validation runners")
output = parser.parse_args().output
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({"checks_passed": len(checks), "output": str(output)}))
