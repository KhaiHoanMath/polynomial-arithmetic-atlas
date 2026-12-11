#!/usr/bin/env python3
"""Exact normalization and exceptional-locus checks for six q-families."""
import json
import sympy as sp
q,B,p,Y,T=sp.symbols("q B p Y T")
checks=[]


def qp(a,k,base=q):
    return sp.prod(1-a*base**j for j in range(k))


def qb(n,k,base=q):
    return sp.cancel(qp(base,n,base)/(qp(base,k,base)*qp(base,n-k,base)))


def check(name,expr):
    value=sp.cancel(expr)
    if value!=0:
        raise AssertionError((name,sp.factor(value)))
    checks.append(name)


for n in range(1,8):
    for k in range(n+1):
        original=qp(q**(-n),k)/qp(q,k)*(-q**(n+1))**k
        # Convert (Y;q)_k to its monic Newton product.
        original*=(-1)**k*q**(k*(k-1)//2)/qp(B*q,k)
        predicted=(-1)**k*qb(n,k)*q**(k*k)/qp(B*q,k)
        check(f"qMeixner_coefficient_n{n}_k{k}",original-predicted)

        original_quantum=qp(q**(-n),k)/qp(q,k)*q**((n+1)*k)
        original_quantum*=(-1)**k*q**(k*(k-1)//2)
        check(f"quantum_coefficient_n{n}_k{k}",original_quantum-qb(n,k)*q**(k*k))

g1=-q*(q+1)/(1-B*q)
g2=q**4/((1-B*q)*(1-B*q*q))
factored=-q*q*(q-1)*(3*q+1+B*q*q*(q-1))/((1-B*q)**2*(1-B*q*q))
check("qMeixner_degree2_exception_locus",g1*g1-4*g2-factored)
exception=(3*q+1)/(q*q*(1-q))
check("qMeixner_degree2_exception_solution",(g1*g1-4*g2).subs(B,exception))


def affine_cleared(n,N):
    return sum(qp(q**(-n),k)*qp(Y,k)*q**k*
               qp(p*q**(k+1),n-k)/(qp(q**(-N),k)*qp(q,k))
               for k in range(n+1))


def quantum_newton(n,N,y,prob,base):
    return sum(qb(n,k,base)*base**(k*k)*
               sp.prod(y-base**(-j) for j in range(k))*prob**(n-k)
               /qp(base**(-N),k,base) for k in range(n+1))


for n in range(1,5):
    for N in [n,n+1,n+2]:
        rhs=(-1)**n*q**(n*(n+1)//2)*quantum_newton(n,N,q**N*Y,p,1/q)
        check(f"affine_quantum_transformation_n{n}_N{N}",affine_cleared(n,N)-rhs)

for N in range(2,9):
    gm1=q*(q+1)/(1-q**(-N))
    gm2=q**4/((1-q**(-N))*(1-q**(-N+1)))
    polynomial=(3*q+1)*q**(N-1)-(1-q)
    # Its only nontrivial zero condition is the displayed exceptional equation.
    ratio=sp.factor(sp.cancel((gm1*gm1-4*gm2)/polynomial))
    ratio_numerator=sp.factor(sp.together(ratio).as_numer_denom()[0])
    factors=sp.factor_list(ratio_numerator,q)[1]
    for factor,mult in factors:
        assert sp.degree(factor,q)==1 and factor in [q,q-1,q+1], (N,factor)
    checks.append(f"quantum_degree2_locus_N{N}")
    check(f"affine_degree2_locus_N{N}",
          sp.expand(q**N*polynomial.subs(q,1/q))-
          ((q+3)-(q-1)*q**(N-1)))

check("ASC_degree2_nondegeneracy",(q+1)**2-4*q-(q-1)**2)
print(json.dumps({"status":"PASS","exact_check_count":len(checks),
                  "checks":checks,"sympy_version":sp.__version__},indent=2))
