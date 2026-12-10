#!/usr/bin/env python3
"""Exact finite certificates for the all-order Gould--Hopper quintic theorem.

Only the Python standard library is used. The uniform tail is proved by
Nagura's theorem in the accompanying text; this checks its finite complement.
"""
from pathlib import Path
from math import factorial, isqrt
import json

if not __debug__:
    raise RuntimeError('Run without Python optimization (-O).')

DATA = json.loads(Path(__file__).with_name('gh5_certificates.json').read_text())
EXCEPTIONS = {(2,0),(2,1),(3,0),(3,1),(5,1),(5,3),(9,1)}


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))


def valuation(a, p):
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def core(d, r):
    n = 5*d+r
    return [factorial(n)//(factorial(5-i)*factorial(d*i+r)) for i in range(6)]


def trim(a):
    a = list(a)
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a


def mul(a,b,p):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]=(z[i+j]+x*y)%p
    return trim(z)


def sub(a,b,p):
    z=[0]*max(len(a),len(b))
    for i,x in enumerate(a):z[i]+=x
    for i,x in enumerate(b):z[i]-=x
    return trim([x%p for x in z])


def remainder(a,b,p):
    a=trim([x%p for x in a]);b=trim([x%p for x in b])
    assert b!=[0]
    inv=pow(b[-1],-1,p)
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b);c=a[-1]*inv%p
        for i,x in enumerate(b):a[k+i]=(a[k+i]-c*x)%p
        a=trim(a)
    return a


def gcd_poly(a,b,p):
    while b!=[0]:a,b=b,remainder(a,b,p)
    inv=pow(a[-1],-1,p)
    return [(x*inv)%p for x in a]


def pow_mod(a,n,f,p):
    z=[1];a=remainder(a,f,p)
    while n:
        if n&1:z=remainder(mul(z,a,p),f,p)
        n>>=1
        if n:a=remainder(mul(a,a,p),f,p)
    return z


def irreducible(f,p):
    degree=len(f)-1
    assert degree>=1 and f[-1]==1
    x=remainder([0,1],f,p);z=x
    checkpoints={degree//q for q in range(2,degree+1)
                 if prime(q) and degree%q==0}
    for i in range(1,degree+1):
        z=pow_mod(z,p,f,p)
        if i in checkpoints:
            assert gcd_poly(f,sub(z,x,p),p)==[1]
    assert z==x


def determinant(a):
    """Integer Bareiss determinant, including exact division checks."""
    a=[row[:] for row in a];n=len(a);sign=1;previous=1
    for k in range(n-1):
        if a[k][k]==0:
            j=next((j for j in range(k+1,n) if a[j][k]),None)
            if j is None:return 0
            a[k],a[j]=a[j],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator=a[i][j]*pivot-a[i][k]*a[k][j]
                assert numerator%previous==0
                a[i][j]=numerator//previous
            a[i][k]=0
        previous=pivot
    return sign*a[-1][-1]


def discriminant(a):
    m=len(a)-1;b=[i*a[i] for i in range(1,len(a))];n=len(b)-1
    ad=a[::-1];bd=b[::-1];matrix=[]
    for k in range(n):matrix.append([0]*k+ad+[0]*(n-1-k))
    for k in range(m):matrix.append([0]*k+bd+[0]*(m-1-k))
    return (-1)**(m*(m-1)//2)*determinant(matrix)


def finite_rectangle():
    gaps=set();count=0
    for d in range(2,11):
        for r in range(d):
            n=5*d+r;a=core(d,r)
            choices=[
                [q for q in range(n//2+1,3*d+r+1) if prime(q)],
                [q for q in range(3*d+r+1,4*d+r+1) if prime(q)],
                [q for q in range(4*d+r+1,n+1) if prime(q)],
            ]
            if any(not row for row in choices):gaps.add((d,r))
            for k,row in zip((3,4,5),choices):
                for q in row:
                    assert q>5 and q>d and 2*q>n
                    assert [valuation(x,q) for x in a]==[1]*k+[0]*(6-k)
            count+=1
    assert count==54 and gaps==EXCEPTIONS
    print('PASS: all54 finite order/residue pairs and the exact seven gap cases.')


def frobenius_certificates():
    seen=set()
    for row in DATA['factor_certificates']:
        d,r,p,kind=row['d'],row['r'],row['prime'],row['type']
        assert (d,r) in EXCEPTIONS and prime(p)
        fs=row['factors'];product=[1]
        for i,f in enumerate(fs):
            assert all(0<=x<p for x in f)
            irreducible(f,p)
            for g in fs[:i]:assert gcd_poly(f,g,p)==[1]
            product=mul(product,f,p)
        assert product==[x%p for x in core(d,r)]
        degrees=sorted(len(f)-1 for f in fs)
        assert ((kind=='five' and degrees==[5]) or
                (kind=='three' and 3 in degrees) or
                (kind=='four' and degrees==[1,4]))
        assert (d,r,kind) not in seen
        seen.add((d,r,kind))
    assert seen=={(d,r,k) for d,r in EXCEPTIONS for k in ('five','three','four')}
    print('PASS: all21 exact Frobenius factorizations, including irreducibility checks.')


def exceptional_kummer():
    for d,r,q in [(3,0,11),(3,1,11),(5,1,17),(5,3,19),(9,1,29)]:
        assert prime(q) and q>d and d%2==1
        assert [valuation(a,q) for a in core(d,r)]==[1,1,1,1,0,0]
    a=core(2,0)
    assert a==[30240,75600,25200,2520,90,1]
    assert [valuation(x,7) for x in a]==[1,1,1,1,0,0]
    delta=discriminant(a)
    assert delta==2**40*3**12*5**7*7**3
    assert delta//35==(2**20*3**6*5**3*7)**2
    assert a[0]//210==12**2
    a=core(2,1)
    assert [x%7 for x in a]==[0,0,0,5,5,1]
    assert valuation(a[0],7)==1 and (5*5-4*5)%7==5
    print('PASS: exceptional local vectors and the exact quadratic norm obstruction.')


if __name__=='__main__':
    finite_rectangle();frobenius_certificates();exceptional_kummer()
    print('All folded-degree-five certificates passed exactly.')
