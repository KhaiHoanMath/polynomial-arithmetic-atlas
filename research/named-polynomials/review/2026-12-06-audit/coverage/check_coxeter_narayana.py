#!/usr/bin/env python3
"""Exact finite-field certificate verification using only Python's standard library.

Coefficients are ascending. No numerical root approximation or black-box
number-field Galois-group computation is used. The group deduction is proved
in new_review_proofs.md; this program checks every arithmetic hypothesis.
"""
from pathlib import Path
import json
from math import isqrt


def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a


def add(a,b,p=None):
    c=[0]*max(len(a),len(b))
    for i,v in enumerate(a): c[i]+=v
    for i,v in enumerate(b): c[i]+=v
    return trim([v%p for v in c] if p else c)


def mul(a,b,p=None):
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): c[i+j]+=u*v
    return trim([v%p for v in c] if p else c)


def rem(a,b,p):
    a=trim([v%p for v in a]); b=trim([v%p for v in b])
    assert b!=[0]
    while len(a)>=len(b) and a!=[0]:
        c=a[-1]*pow(b[-1],-1,p)%p
        j=len(a)-len(b)
        for i,v in enumerate(b): a[i+j]=(a[i+j]-c*v)%p
        a=trim(a)
    return a


def gcd(a,b,p):
    while b!=[0]: a,b=b,rem(a,b,p)
    inv=pow(a[-1],-1,p)
    return [(v*inv)%p for v in a]


def powmod(a,n,f,p):
    out=[1]
    while n:
        if n&1: out=rem(mul(out,a,p),f,p)
        a=rem(mul(a,a,p),f,p)
        n>>=1
    return out


def is_prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def irreducible(f,p):
    """Rabin criterion via all potential factor degrees <= floor(deg/2)."""
    f=trim([v%p for v in f]); d=len(f)-1
    assert d>=1 and f[-1]==1
    if d==1: return True
    x=[0,1]; h=x
    for k in range(1,d+1):
        h=powmod(h,p,f,p)
        if k<=d//2 and gcd(add(h,[0,-1],p),f,p)!=[1]:
            return False
    return h==x


def check_factorization(poly,cert):
    p=cert['p']; factors=cert['factors']
    assert is_prime(p), ('not prime',p)
    product=[1]
    for a in factors:
        assert irreducible(a,p), ('reducible factor',p,a)
        product=mul(product,a,p)
    assert product==trim([v%p for v in poly]), ('wrong product',p)
    derivative=[i*poly[i]%p for i in range(1,len(poly))]
    assert gcd(product,trim(derivative),p)==[1], ('ramified prime',p)
    return sorted(len(a)-1 for a in factors)


def evalpoly(a,t):
    out=0
    for v in reversed(a): out=out*t+v
    return out


def trace_lift(q):
    """Return X^m q(X+X^-1), using integer Laurent coefficients."""
    m=len(q)-1; out={}; power={0:1}
    for a in q:
        for k,v in power.items(): out[k+m]=out.get(k+m,0)+a*v
        next_power={}
        for k,v in power.items():
            next_power[k+1]=next_power.get(k+1,0)+v
            next_power[k-1]=next_power.get(k-1,0)+v
        power=next_power
    assert min(out)>=0 and max(out)<=2*m
    return trim([out.get(i,0) for i in range(2*m+1)])


def main():
    path=Path(__file__).with_name('coxeter_narayana_certificates.json')
    data=json.loads(path.read_text())
    for row in data['cases']:
        f=row['residual']; q=row['trace']; m=len(q)-1
        assert len(f)-1==2*m
        assert f==f[::-1]
        assert evalpoly(f,1)*evalpoly(f,-1)!=0
        assert trace_lift(q)==f
        product=f
        for a in row['forced']: product=mul(product,a)
        assert product==row['polynomial']
        patterns=[check_factorization(q,c) for c in row['pair_certificates']]
        if m==1: assert patterns==[]
        elif m==2: assert [2] in patterns
        elif m==3: assert [3] in patterns and [1,2] in patterns
        elif m==4: assert all(a in patterns for a in [[4],[1,3],[1,1,2]])
        else: raise AssertionError('group argument not implemented for this m')
        flip=check_factorization(f,row['flip_certificate'])
        assert flip==[1]*(2*m-2)+[2]
        print(f"{row['type']}: trace S_{m}; one inverse-pair flip; full C2 wr S_{m}; exact factorization verified")
    print(f"PASS: {len(data['cases'])} exceptional Coxeter–Narayana certificates")

if __name__=='__main__': main()
