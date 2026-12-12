"""Standard-library-only replay of the nine-shape Hahn group certificates."""
from __future__ import annotations
from math import comb,prod,isqrt
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]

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

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a

def add(a,b,p):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]=(c[i]+x)%p
    for i,x in enumerate(b):c[i]=(c[i]+x)%p
    return trim(c)

def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def mod(a,b,p):
    a=trim(a[:]); b=trim(b[:]); inv=pow(b[-1],-1,p)
    while a!=[0] and len(a)>=len(b):
        q=a[-1]*inv%p; shift=len(a)-len(b)
        for i,x in enumerate(b):a[i+shift]=(a[i+shift]-q*x)%p
        trim(a)
    return a

def gcd(a,b,p):
    while b!=[0]:a,b=b,mod(a,b,p)
    inv=pow(a[-1],-1,p)
    return [x*inv%p for x in a]

def powmod(a,e,f,p):
    out=[1];a=mod(a,f,p)
    while e:
        if e&1:out=mod(mul(out,a,p),f,p)
        a=mod(mul(a,a,p),f,p);e//=2
    return out

def irreducible(f,p):
    d=len(f)-1
    if d<1 or f[-1]!=1:return False
    x=mod([0,1],f,p)
    values={0:x};cur=x
    needed={d}|{d//q for q in prime_divisors(d)}
    for j in range(1,d+1):
        cur=powmod(cur,p,f,p)
        if j in needed:values[j]=cur
    if values[d]!=x:return False
    for q in prime_divisors(d):
        diff=add(values[d//q],[(-v)%p for v in x],p)
        if gcd(diff,f,p)!=[1]:return False
    return True

def central(a,delta,n):
    s=(a-delta)//2
    return sum((-1)**i*comb(a,delta+2*i)
        *prod(n-delta-2*v for v in range(i))
        *prod(n+delta+2*i+2+2*v for v in range(s-i))
        for i in range(s+1))

def hahn_direct(n,a,N,p):
    # Independent direct integer formula, not the generator's coefficient ratio.
    out=[0]*(n+1);fall=[1]
    for j in range(n+1):
        coefficient=(comb(n,j)*prod(n+a+1+i for i in range(j))
            *prod(a+j+1+i for i in range(n-j))
            *prod(-N+j+i for i in range(n-j)))%p
        for h,v in enumerate(fall):out[h]=(out[h]+coefficient*v)%p
        fall=mul(fall,[(-j)%p,1],p)
    inv=pow(out[-1],-1,p)
    return [v*inv%p for v in out]

def main():
    data=json.loads((ROOT/'computations/arithmetic_hahn_certificates.json').read_text())
    assert data['cutoff']==1024 and data['shapes']==list(range(1,10))
    seen=set();total_factors=0;total_modular=0
    for r in data['wild_prime_witnesses']:
        a,n,p=r['a'],r['n'],r['p']
        assert (a,n) not in seen;seen.add((a,n))
        assert prime(p) and p>=5 and p>a and 3*p>2*n+a and p<=n-3
        assert p*p>2*n+a and central(a,0,n)*central(a,1,n)%p
    for r in data['small_cases']:
        a,n=r['a'],r['n']
        assert (a,n) not in seen;seen.add((a,n))
        if n==2:
            assert not r['witnesses']
            continue
        have=set()
        for w in r['witnesses']:
            p,N=w['p'],w['N']
            assert prime(p) and p>2*n+a and n<=N<p
            f=hahn_direct(n,a,N,p)
            assert f==w['monic'] and len(f)==n+1
            factors=w['factors']
            assert len({tuple(g) for g in factors})==len(factors)
            product=[1]
            for g in factors:
                assert all(isinstance(v,int) and 0<=v<p for v in g)
                assert irreducible(g,p)
                product=mul(product,g,p)
            assert product==f
            degrees=sorted(len(g)-1 for g in factors)
            assert degrees==w['degrees']
            if degrees.count(2)==1 and all(d==2 or d%2 for d in degrees):
                have.add('transposition')
            if degrees==[1,n-1]:have.add('n_minus_one_cycle')
            assert set(w['supplies'])<=have
            total_factors+=len(factors);total_modular+=1
        assert 'transposition' in have
        assert n==3 or 'n_minus_one_cycle' in have
    expected={(a,n) for a in range(1,10) for n in range(2,1024)}
    assert seen==expected
    # Rational checks used at the start of the infinite prime interval.
    from fractions import Fraction as Q
    assert Q(1021,7)-Q(62753,50000)*Q(4114,39)>12
    assert 65**7>1021*24**7
    assert 49**13*9<2057**2*18**13
    assert Q(121,144)>Q(62753,75000)
    report=dict(status='passed',covered_pairs=len(seen),
        wild_pairs=len(data['wild_prime_witnesses']),
        small_pairs=len(data['small_cases']),
        modular_factorizations=total_modular,
        irreducible_factors=total_factors,
        maximum_small_degree=max(r['n'] for r in data['small_cases']),
        dependencies='Python standard library only')
    (ROOT/'computations/arithmetic_hahn_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
