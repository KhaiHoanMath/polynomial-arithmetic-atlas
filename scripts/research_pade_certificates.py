#!/usr/bin/env python3
"""Exact finite checks accompanying the 7 December 2026 Padé/Gould–Hopper proofs.

The universal arguments are in content/named-updates/2026-12-07/pade.html.
These finite calculations validate the listed witnesses and representative
coefficient identities; they do not replace those arguments.
"""
from math import comb, factorial, gcd
from fractions import Fraction
import sympy as s

import warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore', category=SymPyDeprecationWarning)
X=s.symbols('X')
def polynomial(n,v):
    return s.Poly.from_list([comb(n,j)*factorial(v+n-j)//factorial(v) for j in range(n,-1,-1)],X)
def valuation(n,p):
    assert n
    n=abs(int(n));a=0
    while n%p==0:n//=p;a+=1
    return a

def check_factors(n,v,p,expressions):
    f=s.Poly(polynomial(n,v),X,modulus=p)
    fs=[s.Poly(e,X,modulus=p) for e in expressions]
    product=s.Poly(1,X,modulus=p)
    for g in fs:
        assert g.is_irreducible
        product*=g
    assert product==f
    assert s.gcd(f,f.diff()).degree()==0
    print('Squarefree factor certificate:',n,v,p,[g.degree() for g in fs])

check_factors(4,3,7,[X,X**3+2*X**2+X-3])
check_factors(8,7,43,[X-9,X**2+21*X-15,X**5+9*X**4+5*X**3-7*X**2+19*X-8])

for n,q in [(16,11),(32,23),(64,47),(128,89),(256,173)]:
    coeff=polynomial(n,n-1).all_coeffs()[::-1]
    vals=[valuation(c,q) for c in coeff]
    assert vals[0]==1 and all(z>=1 for z in vals[1:q]) and all(z==0 for z in vals[q:])
    print('Large prime Newton edge:',n,q)

checked=0
for p,a in [(2,j) for j in range(1,9)]+[(3,j) for j in range(1,5)]+[(5,1),(5,2),(7,1),(7,2)]:
    n=p**a;h=(n-1)//(p-1)
    for k in [1,2,p,p*p,p+1]:
        if k*n>5000:continue
        v=k*n-1;b=valuation(k,p);height=h+b
        coeff=polynomial(n,v).all_coeffs()[::-1]
        assert valuation(coeff[0],p)==height and coeff[n]==1
        for j in range(1,n):
            actual=valuation(coeff[j],p)
            expected=height+a-valuation(j,p)-valuation(factorial(j),p)
            assert actual==expected
            assert actual*n>height*(n-j)
        checked+=1
print('Exact coefficient profiles:',checked)

# Check genuine parameter progression examples, independently over Q.
for n,v in [(2,5),(4,59),(8,695)]:
    f=polynomial(n,v)
    assert f.is_irreducible
    d=int(s.discriminant(f))
    assert valuation(d,2)%2==1
    print('Full-group progression sample:',n,v)
second=0
for p,a in [(2,j) for j in range(1,8)]+[(3,j) for j in range(1,4)]+[(5,1),(5,2),(7,1),(7,2)]:
    n=p**a;h=(n-1)//(p-1)
    for k in [0,1,2,p,p+1]:
        if (k+1)%p==0:continue
        v=k*n+1;coeff=polynomial(n,v).all_coeffs()[::-1]
        assert valuation(coeff[0],p)==h
        assert valuation(coeff[1],p)==h+a
        for j in range(2,n+1):
            assert valuation(coeff[j],p)==h-valuation(factorial(j),p)+valuation(j-1,p)
        second+=1
print('Second congruence-family exact profiles:',second)
patterns = {
5:[(13,[2,3])],7:[(13,[1,1,2,3])],
9:[(17,[1,1,7]),(19,[2,3,4])],11:[(31,[2,2,7])],
13:[(29,[3,5,5])],17:[(37,[1,1,1,3,4,7])],19:[(41,[7,12])],
23:[(47,[1,1,3,8,10])],25:[(61,[1,1,23]),(67,[1,3,6,7,8])],
27:[(239,[4,23])],29:[(61,[5,24])],31:[(67,[2,7,22])],
37:[(83,[1,2,10,11,13])]
}
for n, cases in patterns.items():
    f=polynomial(n,n-1)
    for p,expected in cases:
        fp=s.Poly(f,X,modulus=p)
        assert s.gcd(fp,fp.diff()).degree()==0
        factors=s.factor_list(fp)[1]
        assert all(e==1 and g.is_irreducible for g,e in factors)
        assert sorted(g.degree() for g,e in factors)==expected
print('Odd prime-power squarefree patterns:',sum(map(len,patterns.values())))

# Compare the discriminant squareclass with an independent exact resultant.
for n in [2,3,4,5,8,9,16,25]:
    f=polynomial(n,n-1)
    d=int(s.discriminant(f))
    target=(-1)**((n-1)//2)*n if n%2 else (-1)**(n//2)*2
    quotient=s.Rational(d,target)
    assert quotient>0
    assert s.integer_nthroot(int(quotient.p),2)[1]
    assert s.integer_nthroot(int(quotient.q),2)[1]
print('Independent discriminant squareclasses: 8')

count=0
for n in range(2,101):
    for d in range(2,n+1):
        pp=[p for p in s.primerange(2,n+1) if 2*p>n and p>n-d]
        if not pp:continue
        m,r=divmod(n,d);p=pp[-1]
        for j in range(1,m+1):
            z=factorial(n)//(factorial(j)*factorial(n-d*j))
            assert z%p==0 and z%(p*p)!=0
        count+=1
print('Gould-Hopper coefficient profiles through n=100:',count)
print('All Padé and Gould-Hopper certificates passed.')
