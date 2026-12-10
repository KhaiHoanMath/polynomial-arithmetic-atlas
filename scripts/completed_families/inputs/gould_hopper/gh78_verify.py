#!/usr/bin/env python3
"""Exact finite certificates for the all-order Gould--Hopper septic and octic theorems.

Only the Python standard library is used. The uniform tail is proved by
Dusart's theorem in the accompanying text; this checks its finite complement.
"""
from pathlib import Path
from math import factorial, isqrt
import json

if not __debug__:
    raise RuntimeError('Run without Python optimization (-O).')

DATA = json.loads(Path(__file__).with_name('gh78_certificates.json').read_text())


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))


def valuation(a, p):
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def core(m, d, r):
    n = m*d+r
    return [factorial(n)//(factorial(m-i)*factorial(d*i+r)) for i in range(m+1)]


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


def sieve(n):
    flags=bytearray(b'\1')*(n+1);flags[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if flags[p]:flags[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    return [p for p,b in enumerate(flags) if b]


PRIMES=sieve(90000)


def factorial_valuation(n,p):
    s=0
    while n:
        n//=p;s+=n
    return s


def coefficient_valuations(m,d,r,p):
    n=m*d+r;v=factorial_valuation(n,p)
    return [v-factorial_valuation(m-i,p)-factorial_valuation(d*i+r,p)
            for i in range(m+1)]


def prime_interval_bridge():
    assert 8*53<=9*48 and PRIMES[-1]>89693
    for p,q in zip(PRIMES,PRIMES[1:]):
        if 53<=p<=89693:assert 8*q<=9*p
    print('PASS: the exact prime-gap bridge for (x,9x/8], x>=48.')


def factor_certificates():
    seen={}
    for row in DATA['factor_certificates']:
        m,d,r,p,kind=(row[k] for k in ('m','d','r','prime','type'))
        assert m in [7,8] and 2<=d<=11 and 0<=r<d and prime(p)
        fs=row['factors'];product=[1]
        for i,f in enumerate(fs):
            assert all(0<=x<p for x in f)
            irreducible(f,p)
            for g in fs[:i]:assert gcd_poly(f,g,p)==[1]
            product=mul(product,f,p)
        assert product==[x%p for x in core(m,d,r)]
        degrees=sorted(len(f)-1 for f in fs)
        assert ((kind=='irreducible' and degrees==[m]) or
                (kind=='five' and 5 in degrees))
        key=(m,d,r,kind)
        assert key not in seen
        seen[key]=p
    assert len(seen)==13 and max(seen.values())==103
    print('PASS: all13 complete modular factorizations and Rabin certificates.')
    return seen


def finite_rectangles(seen):
    used=set();count=0;gaps_t={};gaps_q={};gaps_s={}
    for m in [7,8]:
        gaps_t[m]=set();gaps_q[m]=set();gaps_s[m]=set()
        for d in range(2,12):
            for r in range(d):
                n=m*d+r
                rows=[(m,n-d,n),(m-1,n-2*d,n-d),(5,4*d+r,5*d+r)]
                for k,lo,hi in rows:
                    choices=[p for p in PRIMES if lo<p<=hi]
                    if choices:
                        p=choices[0]
                        assert p>m and p>d and 2*p>n
                        assert coefficient_valuations(m,d,r,p)==[1]*k+[0]*(m+1-k)
                    elif k==m:
                        gaps_t[m].add((d,r));used.add((m,d,r,'irreducible'))
                    elif k==m-1:gaps_q[m].add((d,r))
                    else:
                        gaps_s[m].add((d,r));used.add((m,d,r,'five'))
                count+=1
    assert count==130 and used==set(seen)
    assert gaps_t[7]=={(2,1),(3,1),(4,0),(5,1)}
    assert gaps_q[7]=={(4,3)}
    assert gaps_t[8]=={(2,0),(3,2),(4,3)}
    assert gaps_q[8]=={(2,1),(3,1),(4,0),(5,1)}
    assert gaps_s[7]==gaps_s[8]=={(2,0),(3,1),(5,3)}
    print('PASS: all130 bounded parameters and the complete local-prime gap lists.')


def cluster(m,d,r,p,k,b):
    assert prime(p) and p>m and d%p!=0 and 1<=k<m
    a=core(m,d,r)
    assert coefficient_valuations(m,d,r,p)==[1]*k+[0]*(m+1-k)
    assert [x%p for x in a]==[0]*k+b
    deriv=[i*b[i]%p for i in range(1,len(b))]
    assert b[0] and gcd_poly(b,deriv,p)==[1]


def exceptional_kummer_and_sign():
    from math import gcd
    # Every row except the last has a cluster coprime to its order.
    for m,d,r,p,k,b in [
        (7,2,1,11,5,[1,1,1]),
        (7,3,1,13,4,[4,2,10,1]),
        (7,4,0,17,5,[10,15,1]),
        (7,5,1,19,4,[8,2,2,1]),
        (7,4,3,23,5,[12,1,1]),
        (8,2,0,13,7,[6,1]),
        (8,2,1,11,5,[10,4,8,1]),
        (8,3,1,13,4,[7,9,9,7,1]),
        (8,3,2,17,5,[11,14,11,1]),
        (8,4,3,23,5,[2,6,12,1]),
        (8,5,1,29,6,[4,7,1]),
    ]:
        cluster(m,d,r,p,k,b)
        assert gcd(k,d)==1
    cluster(8,4,0,23,6,[16,11,1])
    a=core(8,4,0);delta=discriminant(a)
    assert delta!=0 and valuation(a[0],7)==3 and valuation(delta,7)==22
    # The exceptional odd inertia needed for cyclotomic disjointness.
    cluster(7,4,3,17,4,[12,12,3,1])
    cluster(8,3,2,19,6,[12,1,1])
    cluster(8,4,3,19,4,[17,6,7,18,1])
    print('PASS: all exceptional specialized Kummer vectors and sign ramification.')
    print('PASS: the exact octic norm/discriminant obstruction at prime7.')


if __name__=='__main__':
    prime_interval_bridge()
    seen=factor_certificates()
    finite_rectangles(seen)
    exceptional_kummer_and_sign()
    print('All folded-degree-seven and -eight certificates passed exactly.')


