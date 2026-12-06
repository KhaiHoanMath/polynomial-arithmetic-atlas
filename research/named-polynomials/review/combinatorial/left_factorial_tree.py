"""Accumulating remainder tree for sum(k!, 0<=k<p) mod p, for all odd primes p<=N.

The product of the affine pairs (i,1) for 1<=i<=p is (p!, sum(k!, k<p)).
Every right child inherits its parent's prefix times the left sibling's product.
Requires python-flint; run with assertions enabled.
"""
from math import isqrt
from pathlib import Path
import sys
from flint import fmpz

def compose(u,v):
    a,b=u
    c,d=v
    return a*c,a*d+b

def run(n, width=256):
    sieve=bytearray(b'\1')*(n+1)
    sieve[0:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if sieve[p]:sieve[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    sieve[2]=0
    blocks=(n+width-1)//width
    depth=(blocks-1).bit_length()
    size=1<<depth
    ma=[None]*(2*size);mods=[fmpz(1)]*(2*size)
    for j in range(size):
        a,b=fmpz(1),fmpz(0);m=fmpz(1)
        for i in range(j*width+1,min((j+1)*width,n)+1):
            a,b=a*i,b+a
            if sieve[i]:m*=i
        ma[size+j]=(a,b);mods[size+j]=m
    for i in range(size-1,0,-1):
        mods[i]=mods[2*i]*mods[2*i+1]
        if i!=1:ma[i]=compose(ma[2*i],ma[2*i+1])
    exceptions=[]
    def descend(i,a,b):
        if mods[i]==1:return
        if i>=size:
            j=i-size
            for v in range(j*width+1,min((j+1)*width,n)+1):
                a,b=(a*v)%mods[i],(b+a)%mods[i]
                if sieve[v] and b%v==1:exceptions.append(v)
            return
        ml,mr=mods[2*i],mods[2*i+1]
        aa,bb=ma[2*i]
        descend(2*i,a%ml,b%ml)
        if mr>1:descend(2*i+1,a*(aa%mr)%mr,(a*(bb%mr)+b)%mr)
    descend(1,fmpz(1),fmpz(0))
    print(n,sum(sieve),exceptions)
    return sum(sieve),exceptions

if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 1000000
    if n<3:raise SystemExit('Supply N >= 3')
    run(n)
