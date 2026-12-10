"""Exact verification of two-block determinant bounds when 200<n<100000."""
from math import isqrt
from functools import lru_cache
from fractions import Fraction as F
if not __debug__:raise RuntimeError("Enable assertions.")
def factors(n):
    f={}
    i=2
    while i*i<=n:
        while n%i==0:
            n//=i
            f[i]=f.get(i,0)+1
        i+=1
    if n>1:f[n]=1
    return f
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
def cost(n,j,p,r):
    T=n-j
    Q=F(T-p*(T//p**r),p-1)
    L=max(F(n-3,2)+Q,2*Q) if j!=1 and T==p**r else 2*Q
    return (L+r+2)*up(p)/(n-3)
gaps=[]
for n in range(201,10**5,2):
    if n%8==1:continue
    t=factors(n)
    if len(t)>1: continue
    u=factors(n-2)
    if len(u)>1 and max(u)>5:continue
    if n in t and n-2 in u:continue
    d=n-3
    A=(n-1)*(n-2)//2; C=n*A
    M=up(1+2*n*n)/(n-2)
    disc=((d-1)*low(C)-up(A)+low(3))/d
    arch=up(d//2)+(d//2-1)*M
    loss=sum(cost(n,j,p,r) for j,tj in enumerate([t,factors(n-1),u]) for p,r in tj.items() if p>2)
    gaps.append(disc-arch-loss)
assert min(gaps)>0
print("Cases, minimum gap rounded down to thousandths:",len(gaps),int(min(gaps)*1000))
