"""Finite certificates in Galois groups of factorial sections.

Python 3.9+ using the standard library only. Coefficients are ascending.
"""
from itertools import product
from math import factorial, isqrt

if not __debug__:
    raise SystemExit("Use Python without -O or -OO")


def primes(B):
    return [q for q in range(2,B+1)
            if all(q%j for j in range(2,isqrt(q)+1))]


def trim(f):
    while f and f[-1]==0:
        f.pop()
    return f


def reduce(f,p):
    return trim([x%p for x in f])


def rem(f,g,p):
    a=reduce(f,p)
    while len(a)>=len(g):
        i=len(a)-len(g)
        c=a[-1]*pow(g[-1],-1,p)%p
        for j,x in enumerate(g):
            a[i+j]=(a[i+j]-c*x)%p
        trim(a)
    return a


def gcd(f,g,p):
    a,b=reduce(f,p),reduce(g,p)
    while b:
        a,b=b,rem(a,b,p)
    return reduce([x*pow(a[-1],-1,p) for x in a],p)


def mul(f,g):
    out=[0]*(len(f)+len(g))
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            out[i+j]+=x*y
    return trim(out)


def power(f,n,g,p):
    out=[1]
    while n:
        if n%2:
            out=rem(mul(out,f),g,p)
        n//=2
        f=rem(mul(f,f),g,p)
    return out


def subtractX(f):
    a=f+[0,0]
    a[1]-=1
    return trim(a)


def types(f,p):
    f=reduce(f,p)
    if gcd(f,[j*a for j,a in enumerate(f)][1:],p)!=[1]:
        return ()
    result=[]
    y=[0,1]
    for i in range(1,len(f)):
        y=power(y,p,f,p)
        deg=len(gcd(f,subtractX(y),p))-1
        remdeg=deg-sum(j for j in result if i%j==0)
        assert remdeg>=0 and remdeg%i==0
        result+=[i]*(remdeg//i)
        if sum(result)==len(f)-1:
            return tuple(result)
    raise AssertionError


def septics():
    cases=0
    cert=[]
    for s,e in product((-1,1),repeat=2):
        for a,b,c in product(range(-2,3),repeat=3):
            if 3*a+2*b+c!=-3-s:
                continue
            ft=[1,a,b,c,2*s,(3*s+e)//2,-2*e,e]
            f=[e*factorial(8)//factorial(i+1)*v for i,v in enumerate(ft)]
            h=[1]
            for i in range(6,0,-1):
                h.append(f[i]+2*h[-1])
            h=h[::-1]
            assert mul(h,[-2,1])==f
            assert all(v%7==0 for v in h[:-1]) and h[0]%49
            assert not h[0]%5 and h[0]%25
            assert all(v%5==0 for v in h[:4]) and h[4]%5
            p5=p2=0
            for p in primes(700):
                if p<=7:
                    continue
                L=types(h,p)
                if L==(1,5) and not p5:
                    p5=p
                if L in [(1,1,1,1,2),(1,2,3)] and not p2:
                    p2=p
                if p2 and p5:
                    break
            assert p2 and p5,(s,e,a,b,c,h)
            cases+=1
            cert.append((p5,p2))
    assert cases==30
    print("Septic witnesses", cert)
    print("All 30 septic representatives passed, largest prime",max(max(x) for x in cert))


def tail_square(a,p):
    r=len(a)-1
    assert not r%2
    b=[1]
    c=[(x*factorial(r)*pow(a[-1]*factorial(j),-1,p))%p
       for j,x in enumerate(a)][::-1]
    for i in range(1,r//2+1):
        b.append(((c[i]-sum(b[j]*b[i-j] for j in range(1,i)))*((p+1)//2))%p)
    return reduce(mul(b,b),p)==c


def gaps():
    p=primes(74)
    gaps=[n for n in range(7,74)
          if all(not(n+1<3*q and 2*q<=n+1) for q in p)]
    assert gaps==[8,20]
    gaps=[n for n in range(14,74,2)
          if all(not(n+1<3*q and 2*q<=n-6) for q in p)]
    assert gaps==[14,16,18,20,22,24,26,38]
    for n,qs,counts in [(14,[13,11],[2,0]),(16,[13],[0]),
                        (18,[17,13,11],[2,2,0]),(22,[19],[0]),
                        (24,[23,19],[2,0]),(26,[23],[0]),(38,[37,31],[2,0])]:
        choices=[(1,)]
        for q,count in zip(qs,counts):
            assert q in p and n//2+1<q<=n
            choices=[v+u for u in choices
                     for v in product((-2,-1,1,2),repeat=n+2-q-len(u))
                     if tail_square(v+u,q)]
            assert len(choices)==count
        assert not choices
    print("Prime intervals and all seven tail tests passed.")


if __name__=="__main__":
    septics()
    gaps()
