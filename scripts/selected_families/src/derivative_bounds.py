"""Rational proof of the estimates for n>=10**6, k<50."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
if not __debug__: raise RuntimeError("Enable assertions.")
primes=[p for p in range(2,1000) if all(p%i for i in range(2,isqrt(p)+1))]
@lru_cache(None)
def logs(t):
    assert t>=1
    j=t.bit_length()-1
    def part(z):
        a=sum(2*z**i/i for i in range(1,31,2))
        return a,a+2*z**31/31/(1-z*z)
    a,b=part(F(1,3))
    c,d=part(F(t-2**j,t+2**j))
    return j*a+c,j*b+d
def low(t):return logs(t)[0]
def up(t):return logs(t)[1]
def sqr(t):
    return F(isqrt((t*10**20).__floor__())+1,10**10)
cases=[(2,3,5),(3,4,10),(4,6,15),(6,8,20),(8,12,30),
       (12,16,35),(16,22,50),(22,32,50)]
Z=F(0)
for t in range(1,323):
    for p in primes:
        if p*p>t:break
        q=p*p
        while q<t:q*=p
        if q==t: Z+=up(p)
    assert Z*Z<F(136,100)**2*t
margins=[]
for k in range(2,50):
    B=k*(low(10**6)-up(k)-F(1,1000))
    L=up(10**6)
    psi=theta=F(0)
    for p in primes:
        if p>k:break
        theta+=up(p)
        m=k
        while m>=p:
            m//=p
            psi+=up(p)
    # H >= 32
    beta=F(963,1000)-(1+L/B)/2-F(208,100)*F(161,100)*sqr(F(k-1,10**6))
    for b,c in [(B,F(68,100)),(max(B,100),F(104,100))]:
        assert beta>c*sqr(F(322,100)/b)/2
        margins.append((beta*b+low(16)-psi/2-theta-up(2)/2-c*sqr(F(322,100)*b))/b)
    for H,J,t in cases:
        l=F(t,100)
        assert J/l<primes[-1]
        R=(1-l)*(psi+theta+up(2))
        for p in primes:
            if p>=J/l:break
            A=-l if p>k else F(0)
            z=F(J,p)
            while z>l:
                A+=min(1,z)-l
                z/=p
            R+=max(0,A)*up(p)
        assert F(998,1000)-F(111,100*H)>(l+F(2,1000))*(1+L/B)
        U=(l+F(2,1000))*(B+L)+R
        margins.append(((F(998,1000)-F(111,100*H))*B+low(H)-up(2)-U)/B)
print("Band tests:",len(margins),"minimum margin scaled down to thousandths:",int(min(margins)*1000))
assert min(margins)>0
