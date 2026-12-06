"""Exact finite checks for the Hermite sign-kernel proof; Python standard library."""
from fractions import Fraction
from math import factorial, isqrt
from itertools import count

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))

def squarefree(n):
    out=1
    i=2
    while i*i<=n:
        odd=False
        while n%i==0:
            n//=i
            odd=not odd
        if odd: out*=i
        i+=1
    return out*n

def q(m,d):
    N=2*m+d
    return [(-1)**(m-j)*factorial(N)//(factorial(m-j)*factorial(2*j+d)) for j in range(m+1)]

def evaluate(f,x,p):
    v=0
    for a in reversed(f):
        v=(v*x+a)%p
    return v

def cover(delta,start):
    m=start
    primes=[]
    while m<106706:
        p=next(p for p in range(2*m-2+2*delta,m,-1) if p%4==1+2*delta and prime(p))
        k=(p+1-2*delta)//2
        assert 0<k<m<p and k%2==1
        primes.append(p)
        m=p
    return primes

if __name__=='__main__':
    for d,start in [(0,8),(1,4)]: print('Cover',d,cover(d,start))
    for m,d,p,roots in [(1,0,3,[2]),(2,0,5,[3,4]),(3,0,23,[4,12,14]),(1,1,7,[6]),(3,1,241,[145,166,213])]:
        assert prime(p) and [u for u in range(p) if evaluate(q(m,d),u,p)==0]==roots
        assert sum(pow(u,(p-1)//2,p)==p-1 for u in roots)==1
        if m>=2: assert sum(pow(2*u,(p-1)//2,p)==p-1 for u in roots)==1
        print('Frobenius',m,d,p,roots)
    for m,d,p in [(4,0,5),(2,1,3)]:
        k=(p+1-2*d)//2
        assert m<p<=2*m+d and 0<k<m and k%2
    for m,p,s,D in [(5,7,210,35),(6,7,1155,770),(7,11,30030,110)]:
        assert prime(p) and m<p<=2*m and 0<(p+1)//2<m
        norm=factorial(2*m)//factorial(m)
        disc=Fraction(1)
        for j in range(1,m+1):
            disc*=j**j*(Fraction(2*j-1,2))**(j-1)
        assert squarefree(norm)==s and squarefree(disc.numerator*disc.denominator)==D
        assert squarefree(norm*2**m) not in (1,D)
        print('Norm and discriminant square classes',m,s,D)
