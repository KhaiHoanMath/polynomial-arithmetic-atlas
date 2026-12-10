#!/usr/bin/env python3
"""Exact finite certificates for the all-order Gould--Hopper sextic theorem.

Only the Python standard library is used. The uniform tail is proved by
Dusart's theorem in the accompanying text; this checks its finite complement.
"""
from pathlib import Path
from math import factorial, isqrt
import json

if not __debug__:
    raise RuntimeError('Run without Python optimization (-O).')

DATA = json.loads(Path(__file__).with_name('gh6_certificates.json').read_text())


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
    n = 6*d+r
    return [factorial(n)//(factorial(6-i)*factorial(d*i+r)) for i in range(7)]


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
SMALL=[p for p in PRIMES if p<=777]


def factorial_valuation(n,p):
    s=0
    while n:
        n//=p;s+=n
    return s


def coefficient_valuations(d,r,p):
    n=6*d+r;v=factorial_valuation(n,p)
    return [v-factorial_valuation(6-i,p)-factorial_valuation(d*i+r,p)
            for i in range(7)]


def newton_vertices(v):
    hull=[]
    for point in enumerate(v):
        while len(hull)>=2:
            x0,y0=hull[-2];x1,y1=hull[-1];x2,y2=point
            if (y1-y0)*(x2-x1)<(y2-y1)*(x1-x0):break
            hull.pop()
        hull.append(point)
    return hull


def extra_witness(d,r):
    n=6*d+r
    for p in SMALL:
        if p>n:return None
        if p<=6 or p*p<=n:continue
        v=coefficient_valuations(d,r,p)
        if v==[4,4,3,2,1,1,0]:
            assert newton_vertices(v)==[(0,4),(4,1),(6,0)]
            return p,'four_two'
        if v==[2,2,1,1,1,0,0]:
            assert newton_vertices(v)==[(0,2),(2,1),(5,0),(6,0)]
            return p,'three'
    return None


def prime_interval_bridge():
    assert 15*149<=16*140
    for p,q in zip(PRIMES,PRIMES[1:]):
        if 149<=p<=89693:assert 15*q<=16*p
    assert PRIMES[-1]>89693
    # For x>=89693, log(x)>3, so 1/log(x)^3<1/27<1/15.
    assert 3**3>15 and 89693>3**3
    print('PASS: the exact prime-gap bridge for (x,16x/15], x>=140.')


def factor_certificates():
    seen={}
    for row in DATA['factor_certificates']:
        d,r,p,kind=row['d'],row['r'],row['prime'],row['type']
        assert 2<=d<=111 and 0<=r<d and prime(p)
        fs=row['factors'];product=[1]
        for i,f in enumerate(fs):
            assert all(0<=x<p for x in f)
            irreducible(f,p)
            for g in fs[:i]:assert gcd_poly(f,g,p)==[1]
            product=mul(product,f,p)
        assert product==[x%p for x in core(d,r)]
        degrees=sorted(len(f)-1 for f in fs)
        assert ((kind=='irreducible' and degrees==[6]) or
                (kind=='five' and degrees==[1,5]) or
                (kind=='extra' and degrees in ([1,1,1,3],[1,2,3],[2,4])))
        key=(d,r,kind)
        assert key not in seen
        seen[key]=p
    assert len(seen)==182
    assert max(seen.values())==683
    print('PASS: all182 complete modular factorizations and Rabin certificates.')
    return seen


def finite_rectangle(seen):
    used=set();gaps=set();nt=0;nq=0;ne=0;count=0
    terminal_gaps=set();penultimate_gaps=set()
    for d in range(2,112):
        for r in range(d):
            n=6*d+r
            ts=[p for p in SMALL if n-d<p<=n]
            qs=[p for p in SMALL if n-2*d<p<=n-d]
            for k,choices in [(6,ts),(5,qs)]:
                if choices:
                    p=choices[0]
                    assert p>6 and p>d and 2*p>n
                    assert coefficient_valuations(d,r,p)==[1]*k+[0]*(7-k)
            if not ts:
                terminal_gaps.add((d,r));nt+=1
                used.add((d,r,'irreducible'));gaps.add((d,r))
            if not qs:
                penultimate_gaps.add((d,r));nq+=1
                used.add((d,r,'five'));gaps.add((d,r))
            if extra_witness(d,r) is None:
                ne+=1;used.add((d,r,'extra'));gaps.add((d,r))
            count+=1
    assert count==6215 and (nt,nq,ne)==(1,3,178)
    assert terminal_gaps=={(4,3)}
    assert penultimate_gaps=={(2,0),(3,1),(5,3)}
    assert len(gaps)==181 and used==set(seen)
    print('PASS: all6215 bounded pairs, including every gap and local Newton polygon.')


def exceptional_kummer():
    for d,r,p,k,b in [
        (2,0,7,4,[4,6,1]),
        (3,1,11,4,[4,6,1]),
        (5,3,17,3,[14,7,16,1]),
        (4,3,17,4,[12,8,1]),
        (4,3,23,5,[1,1]),
    ]:
        a=core(d,r)
        assert prime(p) and p>6 and d%p!=0
        assert coefficient_valuations(d,r,p)==[1]*k+[0]*(7-k)
        assert [x%p for x in a]==[0]*k+b
        deriv=[i*b[i]%p for i in range(1,len(b))]
        assert b[0] and gcd_poly(b,deriv,p)==[1]
    a=core(2,0)
    assert a==[665280,1995840,831600,110880,5940,132,1]
    delta=discriminant(a)
    assert delta==2**61*3**18*5**7*7**3*11**5
    assert valuation(a[0],3)==3 and valuation(delta,3)==18
    assert a[0]==1155*24**2
    assert delta==770*(2**30*3**9*5**3*7*11**2)**2
    print('PASS: all exceptional Kummer vectors, sign ramification and norm obstruction.')


if __name__=='__main__':
    prime_interval_bridge()
    seen=factor_certificates()
    finite_rectangle(seen)
    exceptional_kummer()
    print('All folded-degree-six certificates passed exactly.')


