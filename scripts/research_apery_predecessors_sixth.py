#!/usr/bin/env python3
"""Exact certificates for the Apéry factor-degree-four theorem.

Standard library only. The infinite bridge is weighted continuity and the
binary Newton-polygon tail bound supplied in the written proof.
"""

from fractions import Fraction
from math import comb, factorial, isqrt, prod


def v2(a):
    if isinstance(a,Fraction):
        return v2(a.numerator)-v2(a.denominator) if a else 10**9
    return (abs(a)&-abs(a)).bit_length()-1 if a else 10**9


def trim(a):
    while len(a)>1 and not a[-1]:
        a.pop()
    return a


def divide(a,b):
    assert b[-1]==1
    if len(a)<len(b):
        return [0],a[:]
    r=a[:]
    q=[0]*(len(a)-len(b)+1)
    for k in range(len(q)-1,-1,-1):
        q[k]=r[k+len(b)-1]
        for j,c in enumerate(b):
            r[k+j]-=q[k]*c
    assert not any(r[len(b)-1:])
    return trim(q),trim(r[:len(b)-1])


def expansion(a,phi):
    out=[]
    while len(a)>1:
        a,r=divide(a,phi)
        out.append(r)
    if a!=[0]:
        out.append(a)
    return out


def weighted(a):
    assert len(a)<=2
    return min((2*v2(c)+i for i,c in enumerate(a) if c),default=10**9)


def reciprocal(n):
    return [comb(n,n-i)**2*comb(2*n-i,n-i)**2 for i in range(n+1)]


def ratio(n,i):
    h=(i+1)//2
    numerator=prod(n-j for j in range(i))*prod(n-j for j in range(h,i))
    denominator=2**h*factorial(i)*prod(2*n-2*j-1 for j in range(i//2))
    return Fraction(numerator,denominator)**2


def vp_factorial(n,p):
    value=0
    while n:
        n//=p
        value+=n
    return value


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def main():
    counts={}
    values=[]
    for i in range(16):
        h=(i+1)//2
        a=sum(min(v2(4-j),3) for j in range(i))
        a+=sum(min(v2(4-j),3) for j in range(h,i))
        b=2*a-2*h-2*v2(factorial(i))
        values.append(2*b+i)
    assert values==[0,5,2,7,0,17,14,19,8,9,6,11,4,21,18,23]
    assert min(values)==0
    counts['weighted continuity bounds']=16

    for n in (4,12,20,28):
        phi=[2 if n%16==4 else 6,0,1]
        p=reciprocal(n)
        hs=expansion(p,phi)
        weights=[weighted(h)-2*v2(p[0]) for h in hs]
        assert weights[:3]==([5,5,-4] if n%16==4 else [5,2,-4])
        assert all(weights[j]+2*j>0 for j in range(3,len(hs)))
        for i in range(16):
            expected=Fraction(p[i],p[0]) if i<=n else Fraction(0)
            assert ratio(n,i)==expected
    counts['exact residue-class division certificates']=4
    counts['independent rational coefficient identities']=64

    for t in (*range(16),127,1024,12345):
        n,n0=4+8*t,4+8*(t%4)
        for i in range(16):
            d=ratio(n,i)-ratio(n0,i)
            assert not d or 2*v2(d)+i>=6
    counts['independent coefficient continuity checks']=19*16

    for n in range(4,513,8):
        p=reciprocal(n)
        phi=[2 if n%16==4 else 6,0,1]
        hs=expansion(p,phi)
        weights=[weighted(h)-2*v2(p[0]) for h in hs]
        assert weights[0]==5 and weights[1]>=2 and weights[2]==-4
        assert all(weights[j]+2*j>0 for j in range(3,len(hs)))
    counts['additional complete local certificates through degree508']=64

    polygons=0
    coefficients=0
    for p in range(3,62,2):
        if not prime(p):
            continue
        for r in range(5):
            n=(p-1)*p**r
            if n>2500:
                break
            vals=[]
            for j in range(n+1):
                b=vp_factorial(n+j,p)-vp_factorial(n-j,p)-2*vp_factorial(j,p)
                vals.append(2*b)
            assert vals[0]==0 and vals[-1]==2
            assert all(v>=2 for v in vals[1:])
            assert all(n*v>=2*j for j,v in enumerate(vals))
            if p%8==5:
                assert n%8==4 and (n//2)%4==2
            polygons+=1
            coefficients+=n+1
    counts['predecessor Newton polygons']=polygons
    counts['predecessor coefficient valuations']=coefficients
    print('PASS: all Apéry quartic-block and predecessor certificates')
    for name,count in counts.items():
        print(f'{count:7d}  {name}')


if __name__=='__main__':
    main()
