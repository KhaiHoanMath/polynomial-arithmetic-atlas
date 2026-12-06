#!/usr/bin/env python3
"""Exact rational-identity checks for the generic little -1 Jacobi proof.

This guards against transcription errors; the all-degree proof is in the note.
Requires SymPy. Set SYMPY_GROUND_TYPES=python for backend-independent output.
"""
from math import prod
import sympy as S

x, a, b, t = S.symbols('x a b t')
s = a + b

def xi(j):
    return -2*j if j % 2 == 0 else 2*(s+j+1)

def eta(j):
    return 2*j if j % 2 == 0 else -2*(j+a)

def coeff(n, k):
    return S.cancel(prod(eta(j) for j in range(k+1,n+1)) /
                    prod(xi(n)-xi(j) for j in range(k,n)))

def recurrence_b(j):
    if j == 0:
        return (a+1)/(s+2)
    return (-1)**j*((2*j+1)*a+a*b+a*a+(-1)**j*b)/((2*j+s)*(2*j+s+2))

def recurrence_u(j):
    theta = (1+(-1)**j)//2
    return (j+(1-theta)*a)*(j+b+theta*a)/(2*j+s)**2

for n in range(1,7):
    # Coefficient formula must satisfy the published monic recurrence.
    prev = [coeff(n-1,k) for k in range(n)]
    prev2 = [coeff(n-2,k) for k in range(n-1)] if n >= 2 else []
    for k in range(n):
        want = (prev[k-1] if k else 0) - recurrence_b(n-1)*(prev[k] if k<n else 0)
        if n>=2 and k<n-1:
            want -= recurrence_u(n-1)*prev2[k]
        assert S.cancel(coeff(n,k)-want) == 0, (n,k,'recurrence')
    # Odd collapse: all lower coefficients vanish, and constant vanishes simply.
    if n % 2:
        for k in range(n):
            assert S.cancel(coeff(n,k).subs(a,-n)) == 0
        assert S.cancel(S.diff(coeff(n,0),a).subs(a,-n)) != 0
    # Even pole: exactly coefficients 0,1 have simple poles on s=-n-2.
    elif n>=4:
        for k in range(n):
            f = S.cancel(coeff(n,k).subs(b,t-n-2-a))
            numerator,denominator=S.fraction(f)
            vn = next((j for j in range(S.degree(numerator,t)+1) if S.expand(numerator).coeff(t,j)!=0),999)
            vd = next((j for j in range(S.degree(denominator,t)+1) if S.expand(denominator).coeff(t,j)!=0),999)
            assert vn-vd == (-1 if k<=1 else 0),(n,k,'pole order',vn-vd)

for j in range(9):
    theta=(1+(-1)**j)//2
    assert S.limit(recurrence_b(j).subs(b,2/t**2)/t,t,0)==0
    if j:
        assert S.limit(recurrence_u(j).subs(b,2/t**2)/t**2,t,0)==(j+(1-theta)*a)/2

print('Passed: degrees 1..6 recurrence/eigenvector agreement; odd collapse and even pole orders; Hermite recurrence limit through j=8.')
