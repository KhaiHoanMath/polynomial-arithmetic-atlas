"""Exact diagnostic identities for the complete fixed-sum CDH theorem."""

import json
from pathlib import Path

import sympy as s


checks = []


def check(name, expression):
    reduced = s.factor(expression)
    assert reduced == 0, (name, reduced)
    checks.append(name)


j, sigma, delta, b, Y, t, mu = s.symbols("j sigma delta b Y t mu")
a = (sigma + delta) / 2
c = (sigma - delta) / 2
theta = (1 + delta) / 2
mj = j + (sigma - 1) / 2
kappa = t - sigma * (sigma - 1) / 2

check("pencil diagonal", mj * (2*j+sigma) + kappa
      - (2*j*j + (2*sigma-1)*j + t))
check("pencil upper", theta*mj + (1-theta)*(mj-1) - (a+j-1))
check("pencil lower", theta*(mj-1) + (1-theta)*mj - (c+j-1))
check("recurrence product", (b+a+j-1)*(b+c+j-1)
      - (b*b+(sigma+2*j-2)*b + (sigma*sigma-delta*delta)/4
         + (j-1)*sigma+(j-1)**2))

li, lj, mij = s.symbols("li lj mij")
check("eigenbasis positive product",
      (theta*li+(1-theta)*lj)*(theta*lj+(1-theta)*li)*mij*mij
      - ((li+lj)**2-delta*delta*(li-lj)**2)*mij*mij/4)


def monic_cdh(n, sig, product):
    if n == 0:
        return s.Integer(1)
    previous, current = s.Integer(1), Y-sig*b-product
    for index in range(1, n):
        diagonal = b*(2*index+sig)+2*index**2+(2*sig-1)*index+product
        lower = index*(index+sig-1)*(b*b+(sig+2*index-2)*b
                    + product+(index-1)*sig+(index-1)**2)
        previous, current = current, s.expand((Y-diagonal)*current-lower*previous)
    return current


f2 = monic_cdh(2, sigma, (sigma*sigma-delta*delta)/4)
disc = s.discriminant(f2, Y)
check("quadratic leading discriminant", s.Poly(disc, b).LC()-4*(sigma+1))
check("quadratic discriminant in b", s.discriminant(disc, b)
      -16*sigma*(sigma+1)*(delta*delta-sigma-1))

special_sigma = s.Rational(23, 2)
f3 = monic_cdh(3, special_sigma, t)
Z = s.symbols("Z")
top = s.Poly(f3, b, Y)
leading = s.expand(sum(coeff*b**ib*Y**iy for (ib, iy), coeff in top.terms()
                       if ib+iy == 3).subs({b:1, Y:Z}))
check("exceptional cubic slope polynomial", leading
      -(2*Z-15)*(4*Z*Z-132*Z+1035)/8)
substituted = s.expand(f3.subs(Y, s.Rational(15,2)*b+mu))
check("exceptional cubic intercept", s.Poly(substituted,b).coeff_monomial(b*b)
      -s.Rational(135,2)*(mu-t+s.Rational(44,3)))
remainder = substituted.subs(mu,t-s.Rational(44,3))
check("exceptional cubic product remainder", remainder
      -s.Rational(2,27)*(2592*b*t-76923*b+15300*t-448525))
check("exceptional cubic delta remainder",
      remainder.subs(t,(special_sigma**2-delta**2)/4)
      -((35100-2592*delta**2)*b+229325-15300*delta**2)/54)

result = {"status":"PASS", "checks":len(checks), "identities":checks}
target = Path(__file__).with_name("positive_pencil_fixed_sum_hahn_verification.json")
target.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
