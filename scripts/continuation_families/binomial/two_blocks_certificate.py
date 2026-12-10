"""Exact logarithmic inequalities excluding two blocks for every even n>=152.
The universal analytic bound applies for n>=300.  This script checks its
endpoint, its prime-sum constant, and every even 152<=n<300 using rational
upper and lower logarithm bounds.  Only the Python standard library is used.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import prod
if not __debug__:raise RuntimeError('Run without -O')

@lru_cache(None)
def log_interval(x):
    x=Q(x)
    assert x>0
    e=0
    while x>=2:x/=2;e+=1
    while x<1:x*=2;e-=1
    def unit(u):
        t=(u-1)/(u+1); z=t; a=Q(0); M=24
        for k in range(M):
            a+=2*z/(2*k+1)
            z*=t*t
        err=2*z/((2*M+1)*(1-t*t))
        return a,a+err
    lo,hi=unit(x)
    a,b=unit(Q(2))
    return (lo+e*a,hi+e*b) if e>=0 else (lo+e*b,hi+e*a)

def lower(terms):
    out=Q(0)
    for c,x in terms:
        a,b=log_interval(Q(x));out+=Q(c)*(a if c>=0 else b)
    return out

def vp(n,p):
    r=0
    while n%p==0:n//=p;r+=1
    return r

def factor(n):
    out=[];p=2
    while p*p<=n:
        if n%p==0:
            r=0
            while n%p==0:n//=p;r+=1
            out.append((p,r))
        p+=1
    if n>1:out.append((n,1))
    return out

def cost_coefficients(n):
    d=n-4
    j=0 if n%4==0 else 2
    T=n-j;r=vp(T,2)
    L2=Q(3*d,2)+2*T*(1-Q(2)**(2-r))+(r+1 if j else 0)
    if n%3:
        j=n%3;T=n-j;r=vp(T,3)
        L3=Q(0) if r==1 else T*(1-Q(3)**(2-r))+(r-1 if j==2 else 0)
    elif n%9==6:
        L3=Q(d-1)
    else:
        j=0 if n%9==0 else 3;T=n-j;r=vp(T,3)
        L3=T*(1-Q(3)**(2-r))+4+(2*r+1 if j==3 else 0)
    terms=[(L2,2),(L3,3)]
    for j in range(4):
        T=n-j
        for p,r in factor(T):
            if p<5:continue
            B=Q(T,p-1)*(1-Q(p)**(1-r))
            terms.append((2*r+4+2*B,p))
    return terms

def surplus(n):
    d=n-4;A=(n-1)*(n-2)*(n-3)//6;C=n*A
    terms=[(Q(d-1,d),C),(-Q(1,d),A),(Q(1,d),4),(-1,Q(d,2)),
           (-Q(d-2,2*(n-3)),Q(4,3)),(-Q(3*(d-2),2*(n-3)),n)]
    terms.extend((-Q(c,d),p) for c,p in cost_coefficients(n))
    return lower(terms)

# Maxima of 2(1-p^(1-r))/(p-1)-r/20 for p>=5.
Kterms=[(Q(33,100),5),(Q(13,70),7),(Q(9,110),11),
        (Q(7,130),13),(Q(3,170),17),(Q(1,190),19)]
Kupper=-lower([(-c,p) for c,p in Kterms])
assert Kupper<Q(13,10)
# Lower bound at n=300 for the monotone analytic surplus.
n=300;d=n-4
analytic=lower([(Q(13,10)-Q(174,5*d),n),(-Q(1,2),12),
                (-Q(7,2),2),(-1,3),(-Q(9,d),6)])-Q(13,10)-Q(6,n-3)-Q(26,5*d)
assert analytic>Q(1,2)
vals=[(surplus(n),n) for n in range(152,300,2)]
assert all(a>2 for a,n in vals)
print('Prime-sum constant is strictly less than 13/10.')
print('Analytic surplus at n=300 is greater than 1/2; the bound increases thereafter.')
a,n=min(vals)
print('Verified',len(vals),'finite even parameters; every surplus is >2.')
print('Smallest certified surplus occurs at n=',n,'and exceeds',float(a))
