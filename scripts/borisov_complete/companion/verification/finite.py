"""Exact finite certificate using only divisibility, local counts and norms."""
from math import gcd
from functools import cache
import json,sys

@cache
def fac(n):
    a={};p=2
    while p*p<=n:
        while n%p==0:
            a[p]=a.get(p,0)+1
            n//=p
        p+=1
    if n>1:a[n]=1
    return a

@cache
def endpoints(n):
    ds=[1]
    for p,r in fac(n).items():
        ds=[d*p**s for d in ds for s in range(r+1)]
    return [d for d in ds if 1<d<n]

@cache
def units(T,p):
    # One size p-2 at 1; one size p at each other center.
    # For each additional level there is one packet at every center.
    # At p=2 the two virtual weights 2,2 are used.
    r=fac(T)[p];m=T//p**r
    bits=1|(1<<(p-2))
    blocks=[(p,m-1)]+[(p**i*(p-1),m) for i in range(1,r)]
    # Each new batch has size <= 1 + the total of preceding batches.
    # Hence its subset sums cover every multiplicity from 0 to n.
    for w,n in blocks:
        step=1
        while n:
            take=min(n,step)
            bits |= bits<<(take*w)
            n-=take;step*=2
    assert bits.bit_length()==T-1
    return bits

def local(bits,T,end,other):
    for p,r in fac(T).items():
        n=other*fac(end).get(p,0)
        if n%r:return 0
        bits &= units(T,p)<<(n//r)
        if bits==0:break
    return bits

def strip(n,w):
    while gcd(n,w)>1:n//=gcd(n,w)
    return n

def check(limit):
    total=survA=survB=survC=survcong=0
    failures=[]
    # In a factorization with b>1 there must be SOME p|b such that
    # a prime ell | v_p(b) divides c. That ell cannot divide b.
    # This preprocessing does not apply to b=1.
    good=[b for b in range(2,limit//2+1)
          if any(b%ell for r in fac(b).values() for ell in fac(r))]
    for a in range(3,limit+1):
        # phi(a)/2 counts the coprime pairs b<c with sum a, including b=1.
        # The boundary case b=1 is handled analytically from a=1000.
        phi=a
        for p in fac(a):phi=phi//p*(p-1)
        total+=phi//2-int(a>=1000)
        base=(1<<((a-2)//2+1))-2
        base=local(base,a,1,0)
        if not base:continue
        for b in ([1]+good if a<1000 else good):
            if 2*b>=a:break
            c=a-b
            if gcd(b,c)>1:continue
            # For b>1, all gcd(r,c)=1 would force a monic smaller factor.
            if b>1 and all(gcd(r,c)==1 for r in fac(b).values()):continue
            survA+=1
            for u in ([1] if b==1 else endpoints(b)):
                bits=local(base,b,u,c)
                if not bits:continue
                survB+=1
                for v in endpoints(c):
                    deg=local(bits,c,v,b)
                    if not deg:continue
                    survC+=1
                    b0=strip(b,u);c0=strip(c,v)
                    for parity in (0,1):
                        if pow(v,a,a)!=pow((-1)**parity*u,a,a):continue
                        if pow(u,b,b0)!=pow((-1)**parity*v,b,b0):continue
                        if pow(v,c,c0)!=pow((-1)**parity*u,c,c0):continue
                        survcong+=1
                        ids=deg
                        while ids:
                            bit=ids&-ids;ids-=bit
                            d=bit.bit_length()-1
                            if d%2!=parity:continue
                            e=a-2-d
                            if b==1 and pow(c//v,c,v)!=pow((-1)**e,c,v):continue
                            if b==1 and (c//v)**c>=(1+2*c)**e:continue
                            if v>u and v**c*b**d>=u**c*(b+2*c)**d:continue
                            if u>v and u**b*c**d>=v**b*(c+2*b)**d:continue
                            if u**a*4**d<=b**d or (b//u)**a*4**e<=b**e:continue
                            if v**a*9**d<=c**d or (c//v)**a*9**e<=c**e:continue
                            failures.append((a,b,c,u,v,d))
    return dict(limit=limit,total_pairs=total,after_a_and_exponents=survA,
                leading_assignments=survB,endpoint_pairs=survC,parity_congruences=survcong,
                failures=failures)

if __name__=='__main__':
    result=check(int(sys.argv[1]) if len(sys.argv)>1 else 14000)
    print(json.dumps(result,indent=2))
    if result['failures']:raise SystemExit(1)
