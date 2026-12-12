#!/usr/bin/env python3
"""Exact finite checks for both shifted powers of the 13 positive
half-integral Gegenbauer residuals. Only the standard library is used."""
if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

from fractions import Fraction
from math import comb, gcd, isqrt, prod

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

def monic(r,n):
    f=[Fraction(1)]
    for k in range(1,n//2+1):
        f.append(-f[-1]*Fraction((n-2*k+1)*(n-2*k+2),2*k*(2*r+1+2*(n-k))))
    return f[::-1]

def valuation_gcd(x):
    g=0
    for n in (x.numerator,x.denominator):
        p=2
        while p*p<=n:
            e=0
            while n%p==0:
                n//=p
                e+=1
            g=gcd(g,e)
            p+=1
        if n>1:return 1
    return g

def discriminant(r,n):
    m=n//2
    eps=n%2
    h=Fraction(2*eps-1,2)
    a=prod((2*m+r+h-k)/(k+1) for k in range(m))
    return a**(2-2*m)*prod(Fraction(j)**(j-2*m+2)*(j+r)**(j-1)*(j+h)**(j-1)
                               *(m+j+r+h)**(m-j) for j in range(1,m+1))

def square(x):
    return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator

def multiply(a,b,f,q):
    m=len(f)-1
    c=[0]*(2*m-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                c[i+j]+=x*y
    for j in range(2*m-2,m-1,-1):
        x=c[j]%q
        if x:
            for k in range(m):
                c[j-m+k]-=x*f[k]
    return [x%q for x in c[:m]]

def power(a,n,f,q):
    y=[1]+[0]*(len(f)-2)
    while n:
        if n%2:y=multiply(a,y,f,q)
        n//=2
        if n:a=multiply(a,a,f,q)
    return y

# For the uncovered indices n of each r in increasing order these are
# the prime q and extension degree d. Both identities below are verified
# in the full polynomial quotient, without relying on a factorizer.
WITNESSES={
    1: ((29, 6), (13, 1), (53, 6)),
    2: ((31, 4), (163, 6), (7, 5), (43, 4)),
    3: ((7, 6), (13, 6), (17, 6), (19, 4), (23, 10), (11, 10)),
    4: ((29, 3), (7, 6), (37, 2), (19, 4), (41, 2), (41, 6), (7, 12), (7, 12)),
    5: ((59, 4), (37, 4), (43, 5), (11, 6), (43, 6), (19, 12), (11, 6), (53, 10), (3, 8), (31, 9), (11, 30)),
    6: ((19, 6), (23, 4), (11, 4), (11, 5), (11, 12), (13, 10), (107, 10), (13, 10), (179, 7), (53, 12), (13, 18), (13, 42), (41, 6), (113, 56)),
    7: ((47, 2), (37, 6), (11, 6), (11, 4), (11, 10), (11, 4), (11, 6), (53, 6), (29, 6), (59, 10), (17, 4), (23, 12), (17, 10), (19, 12), (89, 12), (43, 13), (17, 8)),
    8: ((41, 2), (41, 4), (23, 6), (47, 4), (47, 10), (5, 10), (191, 12), (19, 6), (13, 15), (73, 8), (61, 14), (13, 9), (17, 28), (17, 24), (73, 2), (11, 30), (29, 24), (17, 18), (101, 8)),
    9: ((23, 4), (29, 4), (7, 5), (23, 3), (59, 10), (5, 4), (61, 12), (29, 10), (13, 4), (23, 6), (37, 8), (5, 30), (17, 12), (79, 8), (71, 8), (17, 12), (13, 30), (17, 8), (17, 6), (31, 42), (17, 26)),
    10: ((29, 4), (7, 6), (11, 2), (107, 4), (31, 6), (31, 3), (13, 4), (31, 4), (101, 12), (17, 4), (71, 2), (19, 21), (19, 20), (37, 6), (37, 18), (29, 42), (41, 22), (31, 36), (19, 36), (7, 12), (109, 18), (131, 14), (53, 34)),
    11: ((17, 4), (61, 6), (29, 2), (29, 6), (89, 12), (3, 4), (79, 6), (67, 6), (31, 6), (37, 12), (37, 6), (17, 4), (17, 10), (31, 10), (37, 11), (19, 9), (23, 11), (13, 30), (7, 30), (31, 13), (37, 60), (7, 16), (7, 3), (17, 84)),
    12: ((53, 4), (59, 2), (31, 5), (13, 3), (13, 2), (29, 12), (61, 2), (79, 7), (71, 20), (37, 6), (29, 8), (17, 8), (43, 14), (19, 30), (29, 8), (29, 24), (43, 28), (19, 30), (5, 18), (7, 36), (19, 24), (5, 10), (23, 55), (43, 78), (23, 120), (29, 30)),
    13: ((103, 6), (31, 2), (23, 6), (181, 4), (83, 6), (29, 4), (23, 10), (31, 3), (67, 14), (17, 6), (17, 12), (37, 9), (109, 20), (37, 2), (29, 10), (31, 9), (5, 30), (19, 36), (23, 8), (53, 20), (5, 56), (11, 24), (23, 55), (97, 12), (17, 30), (17, 17), (43, 18), (5, 90)),
}
def signs(f,q,d):
    assert prime(q) and q%2 and d>0
    g=[(x.numerator*pow(x.denominator,-1,q))%q for x in f]
    assert g[0] and sum(g)%q
    m=len(g)-1
    one=[1]+[0]*(m-1)
    y=[0,1]+[0]*(m-2)
    z=[1,q-1]+[0]*(m-2)
    a=(q**d-1)//2
    assert power(y,a,g,q)==one
    v=power(z,a,g,q)
    assert multiply(v,v,g,q)==one
    assert v[1:]!=[0]*(m-1)

def check():
    q1=[73,89,113,157,257,457,857,1657]
    q3=[79,103,151,239,419,751,1447]
    for res,qs in ((1,q1),(3,q3)):
        assert all(prime(q) and q%4==res for q in qs)
        assert all(any(n+28<q<2*n+2 for q in qs) for n in range(39,887))
    assert all(any(2*(n+13)<3*p and p<n-1+n%2 for p in (37,41,43,47))
               for n in range(39,58))
    fallback=[]
    no_odd=[]
    for r in range(1,14):
        for n in range(2,39):
            m,e=divmod(n,2)
            f=monic(r,n)
            rho=sum(f)/4**m
            lam=(-1)**m*f[0]
            assert rho==Fraction(2**e*comb(n+r,n),comb(2*n+2*r,n))
            assert lam/rho==Fraction((2*m+1)**e*comb(2*m,m),comb(m+r,m))
            if n<10:
                assert valuation_gcd(rho)==1
                continue
            js=[(2*n+2*r+1-q)//2 for q in range(n+2*r+2+e,2*n+2*r+1) if prime(q)]
            assert js and all(0<j<m for j in js)
            if not any(j%2 for j in js):
                no_odd.append((r,n))
                assert not square(lam*discriminant(r,n))
            if not any(prime(p) and p>m+r for p in range((2*n+2*r)//3+1,n-1+e)):
                fallback.append((r,n))
    print('No odd cycle length:',no_odd)
    print('Finite-field cases:',len(fallback))
    assert no_odd==[(2,11),(3,10),(9,11),(10,10)]
    assert len(fallback)==204
    for r in range(1,14):
        ns=[n for rr,n in fallback if r==rr]
        assert len(ns)==len(WITNESSES[r])
        for n,(q,d) in zip(ns,WITNESSES[r]):
            signs(monic(r,n),q,d)
    print('Gegenbauer shifts: all low norms, prime intervals, discriminants and signs verified.')

if __name__=='__main__':
    check()
