"""The binary basis test of Article 17. No division polynomials are computed.

Input: the conductor N and integral coefficients a1,a2,a3,a4,a6 of a
non-CM elliptic curve over Q with good model at every prime outside N.
These mathematical hypotheses must be checked separately. Uses elementary
point counts, so very large Sturm bounds can be expensive. Ends early
when all possible exceptional primes have been eliminated.
"""
import argparse
from math import prod,lcm
from sympy import factorint,primerange

def disc(c):
    a1,a2,a3,a4,a6=c
    b2=a1*a1+4*a2
    b4=2*a4+a1*a3
    b6=a3*a3+4*a6
    b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    return -b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6

def trace(c,p):
    a1,a2,a3,a4,a6=c
    def rhs(x):return ((x+a2)*x+a4)*x+a6
    if p==2:
        return 2-sum((y*y+(a1*x+a3)*y-rhs(x))%2==0
                     for x in range(2) for y in range(2))
    z=0
    for x in range(p):
        t=pow((a1*x+a3)**2+4*rhs(x),(p-1)//2,p)
        z+=1 if t==p-1 else -t
    return z

def vector(q,S):
    v=0
    for p in S:
        if p==2:
            v=(v<<1)|int(q%4==3)
            v=(v<<1)|int(q%8 in (3,5))
        else:
            v=(v<<1)|int(pow(q,(p-1)//2,p)==p-1)
    return v

def add(U,v):
    while v:
        j=v.bit_length()-1
        if j not in U:
            U[j]=v
            return True
        v^=U[j]
    return False

def valuation(a,p):
    assert a
    n=0
    while a%p==0:
        a//=p
        n+=1
    return n

def compute(N,c):
    if N<=0 or len(c)!=5 or not disc(c):
        raise ValueError("Need a nonsingular model and positive conductor")
    S=sorted(int(p) for p in factorint(N))
    z=abs(disc(c))
    for p in S:
        if z%p:
            raise ValueError("A conductor prime is absent from the discriminant.")
        while z%p==0:
            z//=p
    if z!=1:
        raise ValueError("The model may be nonminimal outside the conductor.")
    m=prod(8 if p==2 else p for p in S)
    M=lcm(N,m*m)
    idx=M
    for p in S:
        idx=idx//p*(p+1)
    B=idx//6
    dim=len(S)+int(2 in S)
    basis={}
    anchors=[]
    cols=[]
    possible=None
    last=0
    for q in primerange(2,B+1):
        q=int(q)
        if N%q==0:continue
        v=vector(q,S)
        if not v:continue
        last=q
        a=trace(c,q)
        if not a:continue
        cols.append((v,a))
        if add(basis,v):
            anchors.append((q,a))
        if len(basis)<dim:continue
        if possible is None:
            possible={int(p):{} for _,b in anchors for p in factorint(abs(b)) if p>37}
            for Uprime,W in possible.items():
                for w,b in cols:
                    if b%Uprime:add(W,w)
        else:
            for ell,W in possible.items():
                if a%ell:add(W,v)
        possible={p:W for p,W in possible.items() if len(W)<dim}
        if not possible:break
    if len(basis)!=dim:
        raise ValueError("The spanning test failed. Check the hypotheses.")
    bad={}
    for ell in possible or {}:
        W={}
        costs=[]
        for t,v in sorted((valuation(a,ell),v) for v,a in cols):
            if add(W,v):costs.append(t)
        assert len(costs)==dim and sum(t>0 for t in costs)==1
        bad[ell]=sum(costs)
    return dict(bound=B,last_counted=last,basis=anchors,depths=bad)

def groups(ell,k,t):
    if k<1 or t<0 or ell<=37 or list(factorint(ell).items())!=[(ell,1)]:
        raise ValueError("Require a prime above 37, k >= 1 and t >= 0.")
    s=min(k,t)
    h=(2*(ell**2-1)*ell**(2*(s-1)+4*(k-s)) if s else
       ell**(4*(k-1))*(ell**2-1)*(ell**2-ell))
    return dict(level=s,division_order=h//2,modular_order=h//((ell-1)*ell**(k-1)))

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('N',type=int)
    a.add_argument('coeffs',type=int,nargs=5,metavar='a')
    a.add_argument('--at',type=int,nargs=2,metavar=('ell','k'))
    x=a.parse_args()
    z=compute(x.N,x.coeffs)
    print(z)
    print('Every prime above 37 absent from depths has full image.')
    if x.at:
        ell,k=x.at
        print(groups(ell,k,z['depths'].get(ell,0)))
