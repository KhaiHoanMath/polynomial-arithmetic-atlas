#!/usr/bin/env python3
"""Exact symbolic audit of identities in the rational-composition chapters.

The proofs cover arbitrary degree. These checks independently audit the
normalizations and exceptional formulas at bounded degrees; they are not
substitutes for the uniform proofs. Requires SymPy.
"""
import json
import sympy as sp

Y, p, c, a, s, H, z = sp.symbols("Y p c a s H z")


def fall(x, n):
    return sp.prod(x-j for j in range(n))


def Q(n, y=Y, prob=p, shape=a):
    return sp.expand(sum(sp.binomial(n,k)*fall(y,k)*sp.rf(shape+k,n-k)
                         *prob**(n-k) for k in range(n+1)))


def M(n, y=Y, nat=c, shape=a):
    return sp.expand(sum(sp.binomial(n,k)*fall(y,k)*sp.rf(shape+k,n-k)
                         *nat**(n-k)*(nat-1)**k for k in range(n+1)))


checks = []


def check(name, expression):
    residual = sp.factor(sp.cancel(expression))
    if residual != 0:
        raise AssertionError((name, residual))
    checks.append(name)


for n in range(1,7):
    check(f"reflection_n{n}", Q(n)-(-1)**n*Q(n,-a-Y,1-p,a))
    check(f"natural_coordinate_n{n}", M(n)-(c-1)**n*Q(n,Y,c/(c-1),a))
    check(f"split_fiber_0_n{n}", Q(n,0)-sp.rf(a,n)*p**n)
    check(f"split_fiber_1_n{n}", Q(n,1)-sp.rf(a+1,n-1)*p**(n-1)*(a*p+n))
    check(f"primitive_fiber_c1_n{n}", M(n,Y,1)-sp.rf(a,n))
    check(f"primitive_fiber_c0_n{n}", M(n,Y,0)-(-1)**n*fall(Y,n))
    for j in range(n):
        check(f"singular_recursion_n{n}_j{j}",
              Q(n,Y,p,-j)-fall(Y,j+1)*Q(n-j-1,Y-j-1,p,j+2))
        check(f"singular_natural_recursion_n{n}_j{j}",
              M(n,Y,c,-j)-(c-1)**(j+1)*fall(Y,j+1)
              *M(n-j-1,Y-j-1,c,j+2))

check("quadratic_discriminant", sp.discriminant(Q(2),p)-4*(a+1)*Y*(Y+a))
check("quadratic_natural_expansion", M(2)-((Y+a)*(Y+a+1)*c**2
      -2*Y*(Y+a)*c+Y*(Y-1)))

shape = s**2-1
spectral = shape*H**2/(1-H**2)
rootplus = H*(s*H+1)/(s+H)
rootminus = H*(s*H-1)/(s-H)
check("split_quadratic_root_plus", M(2,spectral,rootplus,shape))
check("split_quadratic_root_minus", M(2,spectral,rootminus,shape))
check("split_quadratic_factorization", M(2,spectral,c,shape)
      -(spectral+shape)*(spectral+shape+1)*(c-rootplus)*(c-rootminus))

T = sp.symbols("T")
nodes = [sp.Integer(1),sp.Integer(0),sp.Rational(27,26),sp.Rational(3,2)]
gammas = [1,12,12,104,52]
F = sum(gammas[k]*sp.prod(Y-nodes[j] for j in range(k))*T**(4-k)
        for k in range(5))
f = z**4-4*z**3
G = f/(f+1)
R = z*(z-3)*(z-1)/(f+1)
check("quartic_newton_rational_root", F.subs({T:R,Y:G}))
check("quartic_newton_discriminant", sp.discriminant(F,T)
      +256*Y**2*(Y-1)**3*(26*Y-27)
       *(1072*Y**3-2880*Y**2+2538*Y-729)**2)
assert sp.gcd(f,f+1)==1
assert sp.gcd(z*(z-3)*(z-1),f+1)==1

print(json.dumps({"status":"PASS","exact_identity_count":len(checks),
                  "checks":checks,"sympy_version":sp.__version__},indent=2))
