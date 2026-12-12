"""Natural factorial sections. All integer computations. Python 3.10+, python-flint."""
from math import factorial,gcd,isqrt
from bisect import bisect_right as bsr
from flint import nmod_poly,fmpz_poly
def primes(m):
    a=bytearray(b'\x01')*(m+1)
    a[:2]=b'\x00\x00'
    for i in range(2,isqrt(m)+1):
        if a[i]: a[i*i::i]=bytes((m-i*i)//i+1)
    return [i for i,b in enumerate(a) if b]
P=primes(1_000_000)
def coeff(D,n,r):
    F=factorial(D*n+r)
    return [F//factorial(D*j+r) for j in range(n+1)]
def checkS(D,n,r):
    # A single long prime cycle, or double transitivity and a transposition.
    c=coeff(D,n,r)
    targets=set(P[bsr(P,n//2):bsr(P,n-3)]) if n>=7 else set()
    long=False
    flip=False
    for p in P:
        if p<=D*n+r: continue
        fs=nmod_poly(c,p).factor()[1]
        if any(e>1 for g,e in fs): continue
        L=[g.degree() for g,e in fs]
        if targets.intersection(L): return p
        long|=n-1 in L
        flip|=([j for j in L if not j%2]==[2])
        if long and flip: return p
        if p>20000: break
    raise ValueError((D,n,r))
def nonsmall(D,n,r):
    N=D*n+r
    if r<D:
        for j in range(bsr(P,n//2),len(P)):
            p=P[j]
            if p>n-3: return False
            if p>D and p*p>N and p+((-r*pow(D,-1,p))%p)<=n:return True
    else:
        for j in range(bsr(P,(n+1)//3),len(P)):
            p=P[j]
            if 2*p>n+1:return False
            if p>D and p*p>N: break
        if n%2:return True
        for j in range(bsr(P,N//2),len(P)):
            p=P[j]
            if p>N: return False
            i=(p-1)//D
            if i%2 and 2*i>n:return True
def ratiosmall(D,n,r):
    c=coeff(D,n,r)
    if n in (3,4):
        f=fmpz_poly(c)
        v=(-1)**(n*(n-1)//2)*int(f.resultant(f.derivative()))
        assert v>0 or isqrt(-3*v)**2!=-3*v
    N=D*n+r
    if (D,n,r)==(5,3,0): assert v%2**22==0 and (v//2**22)%8==5
    if (D,n,r) in [(2,3,0),(4,3,2),(5,3,0)]: return
    for p in P[bsr(P,N//2):bsr(P,N)]:
        i=(p+D-1-r)//D
        if 0<i<min(p,n):
            h=nmod_poly(c[i:],p)
            if h.gcd(h.derivative()).degree()==0:return
    raise ValueError((D,n,r))
def checkK(D,N):
    n,r=divmod(N,D)
    tests=[(n,r)]
    if r==0 and n>7:tests.append((n-1,D))
    for n,r in tests:
        if n<7:continue
        if (D,n,r) in [(4,9,3),(4,9,4)]:continue
        g=0
        for j in range(bsr(P,N//2),len(P)):
            p=P[j]
            if p>N:break
            g=gcd(g,n-((p+D-1-r)//D))
            if not g:continue
            while (v:=gcd(g,n))>1: g//=v
            if g==1:break
        assert g==1,(D,n,r,g)
def main():
    for D in range(2,13):
        cases=[]
        for n in range(3,200001):
            # The smaller prime-interval test below suffices for r < D.
            test=n>=7 and (p:=P[bsr(P,n//2)])>D and p*p>D*n+D and p<=n-3 and (2*D-1)*p<=D*n
            if test and D*n+D>=1_000_000 and n>=1000:
                # Use the analytic interval for the extra odd orbit.
                p=P[bsr(P,(n+1)//3)]
                assert 2*p<=n+1 and p>D and p*p>D*n+D
                continue
            for r in ([D] if test else range(D+1)):
                if n<7:ratiosmall(D,n,r)
                elif nonsmall(D,n,r):continue
                assert n<=56,(n,D,r)
                cases.append(checkS(D,n,r))
        print('step',D,'Frobenius checks',len(cases),'last witness at most',max(cases),flush=True)
        for N in range(7*D,1_000_000):checkK(D,N)
        print('root field checks passed',flush=True)
if __name__=='__main__': main()
