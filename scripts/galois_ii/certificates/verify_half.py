"""Reproduce the finite checks for Half_integral.tex.

Run with ordinary Python 3.10 or later, SymPy and python-flint installed.
Do not use -O. All arithmetic and finite-field operations are exact.
The program is self-contained and does not access the network.
"""
if not __debug__:
    raise RuntimeError("Run without -O so that the assertions are active.")

from math import gcd, isqrt, prod, lcm
from fractions import Fraction
from sympy import primerange, factorint, isprime
from flint import nmod_poly
from bisect import bisect_right
from collections import Counter

def params(n,upper=10):
    """Both parameter ranges, excluding the known diagonal."""
    return [a for a in range(-39,0,2) if a!=-n]+[1]+list(primerange(3,upper*n+1))

def gd(a,n):
    return [j for j in range(1,n) if a+2*j>n and isprime(a+2*j)]

def powgd(a,n):
    out=[]
    for j in range(1,n):
        if abs(a+2*j)<=n:continue
        for q,e in factorint(abs(a+2*j)).items():
            if q>n:out.append(j*e//gcd(n,j))
    return gcd(*out)

def gt(a,n,gg):
    return any(1<j<n-1 and gcd(j,n)==1 for j in gg)

def seed(a,n):
    c=Fraction(1)
    for i in range(n):c*=Fraction(a+2*i,2*i+2)
    L=(-1)**n/c
    D=(-1)**(n*(n-1)//2)*Fraction(a,2)*Fraction(a+2*n,2)**(n-1)/c**n
    return L,D

def sf(t):
    m=t.numerator*t.denominator
    return (1 if m>0 else -1)*prod(p for p,e in factorint(abs(m)).items() if e%2)

def phases(a,n,q):
    """Finite-field factor degrees and root products at a good prime."""
    if q==2 or n>=q: return
    coeff=[1]
    for i in range(n):
        coeff.append((a+2*i)*coeff[-1]*pow(2*i+2,-1,q)%q)
    if not coeff[-1]:return
    f=nmod_poly(coeff,q)
    if not f.gcd(f.derivative()).is_one():return
    return [(h.degree(),(-1)**h.degree()*int(h[0])%q) for h,e in f.factor()[1]]

def frob(a,n):
    primitive=jordan=False
    for q in primerange(n+1,25000):
        y=phases(a,n,q)
        if not y:continue
        t=sorted(r for r,R in y)
        if n==4:
            if t==[1,3]:return q
        elif n>=5:
            if len(t)==2 and t[0]>1 and gcd(*t)==1:return q
            if len(t)==2 and t[0]==1:primitive=True
            if any(isprime(k) and k<=n-3 and sum(j%k==0 for j in t)==1 for k in t): jordan=True
            if primitive and jordan:return q
    raise ValueError(a,n,'group')

def testp(a,n,p):
    for q in range(p+1,2000000,p):
        if not isprime(q):continue
        y=phases(a,n,q)
        if not y:continue
        D=lcm(*(r for r,R in y))
        if len({pow(R,((q-1)//p)*(D//r),q) for r,R in y})>1:return q
    raise ValueError(a,n,p)

def tset(a,n):
    """Prime exponents remaining after local valuation tests."""
    g=powgd(a,n)
    if g:return list(factorint(g))
    l,d=seed(a,n)
    T=list(primerange(2,n+1))
    if n&(n-1):
        k=n&(-n)
        return sorted(set(T+list(factorint(n-k*n.bit_count()))))
    for q,e in factorint(l.denominator).items():
        if a%q:
            return sorted(set(T+list(factorint(e))))
    assert n==4
    return list(primerange(2,201))


def check_small():
    cases=Counter(); maxima=Counter()
    for n in range(2,141):
      for a in params(n):
        if a in (-1,1,1-2*n):continue
        L,d=seed(a,n)
        if n==2:
            assert all(sf(z) not in [1,-1] for z in [d,L,d*L]) and sf(d)!=-3
        if n==3:
            assert sf(d) not in [1,-3]
            assert any(e%3 for e in factorint(abs(L.numerator)*L.denominator).values())
        if n==4:assert sf(d)!=-3 and ((sf(d)==1)==(a==-9))
        y=gd(a,n)
        if n>=4 and not gt(a,n,y):
            w=frob(a,n)
            cases['group']+=1;maxima['group']=max(maxima['group'],w)
        if gcd(*y)!=1:
            for p in tset(a,n):
                if n==2 and p==2:continue
                w=testp(a,n,p)
                cases['radical']+=1;maxima['radical']=max(maxima['radical'],w)
    assert cases == {'radical':1161,'group':521}
    assert maxima == {'radical':4729,'group':739}
    print(cases,maxima)

def check_lucas():
    from sympy import symbols,ground_roots
    W=symbols('W')
    for v in [-4,-2,-1,1,2,4]:
        x,y=2,v
        for i in range(2,14):
            x,y=y,(v*y-W*W*x).expand()
            if isprime(i) and i!=2:
                assert not ground_roots(y+4)
    print("Lucas trace check passed.")

def bridge(limit=1000000,T=141):
  from sympy import sieve; P=list(sieve.primerange(2,12*limit+100));B=Counter()
  while T<limit:
    W=max(1,T//12); N=min(T+W,limit-1)
    A=-39
    while A<=10*N:
        lo=N+max(0,A+W)
        hi=A+2*(T-isqrt(T)-1)
        J=bisect_right(P,lo);K=bisect_right(P,hi)
        R=(hi-lo)//(2*isqrt(T))+1
        ok=True
        for m in P:
            if m*m>N or (hi-lo)//(2*m)+1+R<K-J:break
            if max(Counter(q%(2*m) for q in P[J:K]).values(),default=K-J)+R>=K-J:
                ok=False;break
        if not ok:
            B['expanded']+=1
            for n in range(T,N+1):
                for a in params(n):
                    if A<=a<=A+W:
                        y=gd(a,n)
                        assert gt(a,n,y) and gcd(*y)==1,(n,a)
                        B['direct']+=1
        B['boxes']+=1
        A+=W+1
    T=N+1
  assert B == {'boxes':14418,'direct':3289,'expanded':134}
  print(B)
if __name__=='__main__':
    check_lucas()
    check_small()
    bridge()
