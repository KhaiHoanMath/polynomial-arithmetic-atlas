"""Exact finite checks for irreducibility of Gutkin's polynomial.
Python 3 standard library only. Every decimal used in the proof is rational.
"""
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt
if not __debug__:
    raise SystemExit('Enable assertions')

@cache
def interval(n):
    assert n>=1
    # log n = t log 2 + log(n/2^t), use 14 terms of the atanh series.
    t=n.bit_length()-1
    def logpart(x):
        z=(x-1)/(x+1)
        s=sum(2*z**(2*i+1)/(2*i+1) for i in range(14))
        return s,s+2*z**29/(29*(1-z*z))
    l,u=logpart(F(n,1<<t))
    a,b=logpart(F(2))
    D=10**10
    return F(int((l+t*a)*D),D),F(int((u+t*b)*D)+1,D)
def lo(n):return interval(n)[0]
def hi(n):return interval(n)[1]
def factor(n):
    p=2
    while p*p<=n:
        e=0
        while n%p==0:
            n//=p
            e+=1
        if e:yield p,e
        p+=1
    if n>1:yield n,1
def prime(p):return list(factor(p))==[(p,1)]

def small():
    cases=[]
    for n in range(4,1000):
        eps=n%2
        A,B=(n-1)//(1+eps),(n+1)//(1+eps)
        D=n-2-eps
        b=1 if eps else n//2
        cap=n*(n*n-1)//(6*(1+eps)*2**eps)
        cap*=A*(n+1)//4 if eps else b
        for a in range(2,isqrt(A)+1):
            if A%a or gcd(a,A//a)>1:continue
            d=D-2
            while d>=2 and (A*B)**(d//2)>a**n*b:d-=2
            if d<2:continue
            e=D-d
            # y = e/n. Bound for the complementary factor increases with y.
            low=e*(2*lo(a)+lo(n)-hi(e))-hi(cap)
            up=F(0)
            for p,r in factor(n*(n*n-1)):
                if p==2:
                    if a==2:continue
                    r-=eps
                T=n if n%p==0 else n+1 if (n+1)%p==0 else n-1
                correction=int(p!=2 and T==n and eps==0)
                up+=hi(p)*sum(min(d,F(T,p**j)+correction)
                              for j in range(1,r+int(p==2)))
            assert up<low,(n,a,d,up,low)
            cases.append(((low-up)/n,n,a,d))
    print('Indices 4 through 999, candidates',len(cases),'least margin >',
          int(1000*min(cases)[0]),'/ 1000 at',min(cases)[1:])

def tail():
    assert lo(2)>F('.693') and lo(3)>F('1.098')
    assert lo(1000)>F('6.9') and hi(1000)<7
    assert hi(2)+F(1,10**6)<F('.7')
    # x <= 1/50 and c = 1/2
    small=F('.030')
    assert hi(100)<F('4.7')
    for p in range(2,101):
        if not prime(p):continue
        j=1 if p==2 else 2
        while p**j<50:
            small+=hi(p)/100
            j+=1
        small+=hi(p)*F(1,2*p**(j-1)*(p-1))
    assert small<F('.237')
    print('Small x, extra cost <',int(1000*small)+1,'/ 1000')
    def check(l,u,m,c,H):
        y=1-u-F('.003')
        m=max(m,F('6.2')*l-F('.007'))
        assert 2*y>F('3.003')*c
        lower=y*(2*m+l+l*l/2)-F('.035')
        upper=F('1.001')*(3*c*(m+F('.7')*u+F('.007'))+H)+F('.007')
        assert lower>upper,(l,u,m,c,lower,upper)
        return lower-upper
    check(F(0),F('.02'),F('.693'),F('.5'),F('.237'))
    for special,xmax,m,c in [(True,F('.114'),F('.693'),F('.4')),
                             (False,F('.51'),F('1.098'),F('.22'))]:
        l=F('.02')
        gaps=[]
        while l<xmax:
            u=min(xmax,l*F(9,8))
            H=F(0)
            for p in range(3 if special else 2,int(1/(c*l))+1):
                if not prime(p):continue
                s=-c*l if p>2 else F(0)
                j=1
                while p**j*c*l<1:
                    w=F(1,p**j)
                    s+=min((1-c)*u,w-c*l,(1-c)*w)
                    j+=1
                H+=max(s,0)*hi(p)
            gaps.append(check(l,u,m,c,H))
            l=u
        print('a = 2' if special else 'a >= 3','intervals',len(gaps),
              'margin >',int(1000*min(gaps)),'/ 1000')
if __name__=='__main__':
    tail()
    small()
    print("Gutkin irreducibility checks passed.")
