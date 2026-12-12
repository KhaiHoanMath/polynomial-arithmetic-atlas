"""Exact finite-field polynomial arithmetic using Python integers only.

Kronecker multiplication packs nonnegative coefficients into sufficiently
wide binary digits. Newton division is unnecessary at these degrees: the
reciprocal series is constructed by its exact coefficient recurrence once.
No primality or polynomial factorization oracle is used.
"""
from math import isqrt

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a

def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))

def prime_divisors(n):
    out=[];q=2
    while q*q<=n:
        if n%q==0:
            out.append(q)
            while n%q==0:n//=q
        q+=1
    if n>1:out.append(n)
    return out

def mul(a,b,p):
    if a==[0] or b==[0]:return [0]
    width=(min(len(a),len(b))*(p-1)**2).bit_length()
    mask=(1<<width)-1
    A=sum(x<<(width*i) for i,x in enumerate(a))
    B=sum(x<<(width*i) for i,x in enumerate(b))
    C=A*B
    return trim([((C>>(width*i))&mask)%p for i in range(len(a)+len(b)-1)])

def mod_slow(a,b,p):
    a=trim(a[:]);b=trim(b[:]);inv=pow(b[-1],-1,p)
    while a!=[0] and len(a)>=len(b):
        q=a[-1]*inv%p;shift=len(a)-len(b)
        for i,x in enumerate(b):a[i+shift]=(a[i+shift]-q*x)%p
        trim(a)
    return a

def gcd(a,b,p):
    while b!=[0]:a,b=b,mod_slow(a,b,p)
    inv=pow(a[-1],-1,p)
    return [x*inv%p for x in a]

class Quotient:
    def __init__(self,f,p):
        assert f[-1]==1 and all(0<=x<p for x in f)
        self.f=f;self.p=p;self.d=len(f)-1
        rev=f[::-1]
        inv=[1]
        for k in range(1,self.d+1):
            inv.append(-sum(rev[i]*inv[k-i] for i in range(1,k+1))%p)
        self.inv=inv

    def mod(self,a):
        a=trim(a[:]);d=self.d;p=self.p
        if len(a)<=d:return a
        k=len(a)-d
        if k>len(self.inv):return mod_slow(a,self.f,p)
        top=a[::-1][:k]
        qrev=mul(top,self.inv[:k],p)[:k]
        qrev += [0]*(k-len(qrev))
        q=qrev[::-1]
        product=mul(q,self.f,p)
        product += [0]*(len(a)-len(product))
        diff=[(x-y)%p for x,y in zip(a,product)]
        assert all(x==0 for x in diff[d:])
        return trim(diff[:d] or [0])

    def power(self,a,e):
        p=self.p;out=[1];a=self.mod(a)
        while e:
            if e&1:out=self.mod(mul(out,a,p))
            e//=2
            if e:a=self.mod(mul(a,a,p))
        return out

def irreducible(f,p):
    d=len(f)-1
    if d<1 or f[-1]!=1:return False
    quotient=Quotient(f,p)
    x=quotient.mod([0,1]);cur=x
    ds=prime_divisors(d);needed={d}|{d//q for q in ds};values={}
    for j in range(1,d+1):
        cur=quotient.power(cur,p)
        if j in needed:values[j]=cur
    if values[d]!=x:return False
    for q in ds:
        v=values[d//q];diff=[0]*max(len(v),len(x))
        for i,c in enumerate(v):diff[i]=c
        for i,c in enumerate(x):diff[i]=(diff[i]-c)%p
        if gcd(trim(diff),f,p)!=[1]:return False
    return True

def self_check():
    # Two independent division implementations are compared exactly.
    from random import Random
    rng=Random(20261212)
    for p in (2,3,5,17,251,1009):
        for d in (1,2,3,8,17,61):
            f=[rng.randrange(p) for _ in range(d)]+[1]
            context=Quotient(f,p)
            for _ in range(4):
                a=[rng.randrange(p) for _ in range(d)]
                b=[rng.randrange(p) for _ in range(d)]
                slow=[0]*(2*d-1)
                for i,x in enumerate(a):
                    for j,y in enumerate(b):slow[i+j]=(slow[i+j]+x*y)%p
                fast=mul(a,b,p)
                assert fast==trim(slow)
                assert context.mod(fast)==mod_slow(fast,f,p)

if __name__=='__main__':
    self_check()
    print('Exact multiplication and remainder self-check passed.')
