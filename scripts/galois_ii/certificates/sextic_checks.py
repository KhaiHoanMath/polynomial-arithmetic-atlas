"""Exact verification for the degree-six and degree-twelve result.
Python 3.10+, standard library. No algebraic number approximations.
"""
from itertools import combinations
from functools import lru_cache
from collections import Counter
from math import isqrt

def pairings(ids):
    if not ids:
        yield ()
        return
    for j in range(1,len(ids)):
        for t in pairings(ids[1:j]+ids[j+1:]):
            yield ((ids[0],ids[j]),)+t

P = list(pairings(tuple(range(6))))
Q = [q for q in combinations(range(15),5) if len(set(sum((P[i] for i in q),())))==15]
assert len(P)==15 and len(Q)==6

def mul(a,b):
    r=Counter()
    for i,u in a.items():
        for j,v in b.items():
            r[tuple(x+y for x,y in zip(i,j))]+=u*v
    return r

one={(0,)*6:1}
def pairing_sum(p):
    return {tuple(int(i in pair) for i in range(6)):1 for pair in p}

def cube(D):
    return mul(mul(D,D),D)

def moment_lists(base,n):
    current=one
    for i in range(n):
        current=mul(current,base)
        coeffs=Counter()
        for k,v in current.items():
            coeffs[tuple(sorted(k))]+=v
        yield coeffs

def powers(A):
    p=[6,0,0,0,0,-5*A]
    for i in range(6,37): p.append(-A*p[i-5]-p[i-6])
    @lru_cache(None)
    def ordered(E):
        if not E:return 1
        x,S=E[0],E[1:]
        return p[x]*ordered(S)-sum(ordered(tuple(sorted(S[:j]+(x+y,)+S[j+1:]))) for j,y in enumerate(S))
    return ordered

def verify_resolvents():
    S=pairing_sum(P[0])
    W=sum((cube(pairing_sum(P[i])) for i in Q[0]),Counter())
    data=[list(moment_lists(S,15)),list(moment_lists(W,6))]
    for A in range(4):
        M=powers(A)
        pair=[1,0,0,-42,0,-21*A**2,453,0,288*A**2,-1232,-353*A**4,-96*A**2,-1728,792*A**4,1296*A**2,32*A**6]
        pent=[1,-252,24030,-1058940,20595465,-117234864-759375*A**6,-567663552+54675000*A**6]
        for rows,d,c in zip(data,(48,120),(pair,pent)):
            sums=[0]+[sum(v*M(k) for k,v in row.items()) for row in rows]
            for i in range(1,len(c)):
                assert i*c[i]*d+sum(c[j]*sums[i-j] for j in range(i))==0
    print("Pairing and pentad resolvents verified")

def sieve():
    for B in (-1,1,2):
        for j in (0,1):
            candidates=set(range(1 if B==2 else 3,1001))
            for p in (7,11,13,17,19,23,29,31,37,41,43,47,53,59):
                factors=[B] if B!=2 else [i for i in range(p) if (i*i-2)%p==0]
                image=set()
                for v in range(p):
                    if j==0:
                        N=-v**6*(v-1)*(v+2)**3*(5*v-6)**3*(5*v+4)**2
                        D=(5*v*v-4)**5
                    else:
                        N=(v+25)*(v+16)**2*(v+1)**3
                        D=3125*v
                    if D%p:image.add(N*pow(D,-1,p)%p)
                candidates={a for a in candidates if all(c*a**6%p in image for c in factors)}
                if not candidates:break
            assert not candidates
            print("B index",B,"resolvent",j+1,"last prime",p)
    for a in range(1,8):
        D=(3125*a**6)**2-2*23328**2
        assert D<0 or isqrt(D)**2!=D

if __name__=="__main__":
    sieve()
    verify_resolvents()

def verify_elimination():
    def disc(a,b,c,d):
        return b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d

    def det(M):
        if not M:return 1
        return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in M[1:]])
                   for i,v in enumerate(M[0]) if v)

    def syl(f,g):
        m,n=len(f)-1,len(g)-1
        return det([[0]*i+f+[0]*(n-i-1) for i in range(n)]
                   +[[0]*i+g+[0]*(m-i-1) for i in range(m)])

    assert disc(125,-4600,42660,-93312)!=0
    for Y in range(13):
        cubic=1375*Y**3-5600*Y**2+360*Y+1728
        assert cubic%13!=0
        a=32*Y
        b=792*Y-353*Y**2
        c=1296-96*Y+288*Y**2-21*Y**3
        d=Y**4-42*Y**3+453*Y**2-1232*Y-1728
        # The discriminant has degree at most 10 in Y.
        assert disc(a,b,c,d)==Y*(125*Y**3-4600*Y**2+42660*Y-93312)*cubic**2
        # The resultant has bidegree at most (4,3) in Y and Z.
        for Z in range(4):
            P=[40,5*Y-48,-24,32-4*Y]
            Q=[5,4+20*Z,-12-20*Z,-16*Z,16*Z]
            assert syl(P,Q)==102400*(((a*Z+b)*Z+c)*Z+d)
    print("Elimination identities verified")

if __name__=="__main__":
    verify_elimination()

def verify_sextic_radicals():
    from math import gcd
    from fractions import Fraction as Q
    ans=[]
    for u in range(-7,8):
        for v in range(1,57):
            if gcd(u,v)!=1 or v==2*u:
                continue
            D=(3*v-16*u)*(v*v-8*v*u+32*u*u)*(3*v*v-24*v*u+32*u*u)
            N=4096*v**3*(v-2*u)**2
            if D<=0 or N%D:
                continue
            a=1
            while a**10<N//D:
                a+=1
            if a**10==N//D:
                ans.append((u,v,a))
    assert ans==[(1,4,2)]
    # Normalize by a=1. Clear the denominator (1-2c)^2.
    # The resulting identity has degree at most 5.
    for c in range(6):
        b=Q(1,2)
        h=c-Q(1,8)
        j=(h*h+b*c*c-2*b*b*h)/(2*(c-b))
        k=j+Q(c*c,2)-b*h
        assert (j*j-2*h*k)*(1-2*c)**2*4096==(3-16*c)*(1-8*c+32*c*c)*(3-24*c+32*c*c)
    for a in (-2,2):
        c=a**3//4
        b=a*a//2
        h=a*c-a**4//8
        j=Q(h*h+b*c*c-2*b*b*h,2*(c-a*b))
        k=a*j+Q(c*c,2)-b*h
        assert k==0
    print("Sextic radical identity and finite check verified")

if __name__=="__main__":
    verify_sextic_radicals()
