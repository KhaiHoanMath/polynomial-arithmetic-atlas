#!/usr/bin/env python3
"""Exact finite-series audits for big q-Laguerre and q-Laguerre transfers."""
import json
import sympy as sp
q,a,b,Y,t=sp.symbols("q a b Y t")
checks=[]


def qp(x,n,base=q):
    return sp.prod(1-x*base**j for j in range(n))


def qb(n,k):
    return sp.cancel(qp(q,n)/(qp(q,k)*qp(q,n-k)))


def check(name,expr):
    value=sp.cancel(expr)
    if value!=0:
        raise AssertionError((name,sp.factor(value)))
    checks.append(name)


for n in range(1,6):
    # Both sides are multiplied by (aq,bq;q)_n.
    bigclear=sum(sp.cancel(qp(q**(-n),k)*q**k/qp(q,k))*qp(Y,k)
                 *qp(a*q**(k+1),n-k)*qp(b*q**(k+1),n-k)
                 for k in range(n+1))
    newton=sum(qb(n,k)*(-a)**(n-k)*q**((n-k)*(n-k+1)//2)
               *sp.prod(Y-b*q**j for j in range(1,k+1))
               *qp(b*q**(k+1),n-k) for k in range(n+1))
    check(f"big_q_Laguerre_finite_Newton_identity_n{n}",bigclear-newton)
    check(f"inverse_q_admissibility_n{n}",qp(1/(b*q),n,1/q)
          -(-1)**n*b**(-n)*q**(-n*(n+1)//2)*qp(b*q,n))
    check(f"zero_fixed_shape_factorization_n{n}",bigclear.subs(b,0)
          -sp.prod(Y-a*q**j for j in range(1,n+1)))

    # The transformed q-Meixner series, after the same scalar clearing.
    transformed=0
    for k in range(n+1):
        scalar=sp.cancel(qp(q**n,k,1/q)/qp(1/q,k,1/q))
        term=(-1)**n*a**(n-k)*q**(n*(n+1)//2-k*(n+1))*scalar
        term*=sp.prod(Y-b*q**j for j in range(1,k+1))*qp(b*q**(k+1),n-k)
        transformed+=term
    check(f"big_q_Laguerre_inverse_q_Meixner_transfer_n{n}",bigclear-transformed)

for n in range(1,8):
    # Normalized first 1phi1 expression in KS(3.21.1).
    laguerre=sum((-1)**n*sp.cancel(qp(q**(-n),k)/qp(q,k))
                 *q**(k*(k-1)//2+(n+1)*k)*Y**k
                 *sp.prod(t-q**j for j in range(k+1,n+1))
                 for k in range(n+1))
    charlier=sum(qb(n,k)*q**(k*(k+1)//2)*qp(-Y,k)*(-t)**(n-k)
                 for k in range(n+1))
    check(f"q_Laguerre_q_Charlier_transfer_n{n}",laguerre-charlier)

# Big-q degree-two degeneracy under inverse q and inverse fixed shape.
Bcrit=(3/q+1)/((1/q)**2*(1-1/q))
check("big_q_quadratic_degenerate_shape_equation",Bcrit-q*q*(q+3)/(q-1))
print(json.dumps({"status":"PASS","exact_check_count":len(checks),
                  "checks":checks,"sympy_version":sp.__version__},indent=2))
