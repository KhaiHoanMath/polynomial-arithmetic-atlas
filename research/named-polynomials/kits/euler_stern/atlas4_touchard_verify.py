"""Reconstruct Touchard residuals from Stirling's recurrence and verify their
complete F_2 factor degrees, splitting field and Frobenius sign through N.
Only the Python standard library is used. Usage: python3 atlas4_touchard_verify.py 256
"""
from math import gcd,lcm
import sys

def mod_poly(f,g):
    while f.bit_length()>=g.bit_length():
        f^=g<<(f.bit_length()-g.bit_length())
    return f

def gcd_poly(f,g):
    while g:
        f,g=g,mod_poly(f,g)
    return f

def sqr(f):
    ans=0
    while f:
        low=f&-f
        ans|=1<<((low.bit_length()-1)*2)
        f^=low
    return ans

def expected(n):
    N=2*n-1
    degs=[]
    for d in range(3,N+1,2):
        if N%d:continue
        phi=sum(gcd(j,d)==1 for j in range(1,d))
        v,h=2%d,1
        while v not in (1,d-1):
            v=v*2%d
            h+=1
        assert phi%(2*h)==0
        degs.extend([h]*(phi//(2*h)))
    return degs

if __name__=='__main__':
    top=int(sys.argv[1]) if len(sys.argv)>1 else 256
    stir=[1]
    for n in range(1,top+1):
        # Entry k is S(n,k) mod 2.
        old=stir
        stir=[0]+[((k*old[k] if k<len(old) else 0)+old[k-1])%2 for k in range(1,n+1)]
        if n==1:continue
        f=sum(c<<(k-1) for k,c in enumerate(stir) if k>=1)
        der=sum(((f>>j)&1)<<(j-1) for j in range(1,n,2))
        assert gcd_poly(f,der)==1
        degs=expected(n)
        assert sum(degs)==n-1
        need={j for d in degs for j in range(1,d+1) if d%j==0}
        x=2
        for j in range(1,max(need)+1):
            x=mod_poly(sqr(x),f)
            if j in need:
                count=gcd_poly(f,x^2).bit_length()-1
                assert count==sum(d for d in degs if j%d==0),(n,j,count)
        perm_sign=(n-1-len(degs))%2
        assert perm_sign==(n%4==3)
    print('Independently verified complete mod-two factor degrees and Frobenius signs for Touchard indices 2 through',top)
