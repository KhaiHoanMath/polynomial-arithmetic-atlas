"""Finite prime tests for the folded Gould-Hopper polynomials."""
from math import isqrt, factorial
if not __debug__:raise SystemExit("Enable assertions")
def sieve(n):
    prime=bytearray(b'\x01')*(n+1)
    prime[0:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if prime[p]:
            prime[p*p::p]=bytes((n-p*p)//p+1)
    return prime

def irreducible():
    P=sieve(90000)
    u=1361
    assert P[u] and u*64<=65*1341
    while u<=89693:
        q=P.index(1,u+1)
        assert q*64<=u*65
        u=q
    # Maximum prime factor of the last L integers.
    big=[0]*1371
    for p in range(2,1371):
        if P[p]:
            for i in range(p,1371,p):big[i]=p
    bad=[]
    for n in range(4,1371):
        # When the largest prime through n exceeds n-d, a single step often suffices.
        z=0
        for L in range(1,n//2+1):
            z=max(z,big[n-L+1])
            if z>=2*L:continue
            for d in range(2,L+1):
                if L%d==0 and 2*L<=n-n%d and z<=L+n%d:
                    bad.append((n,d,L//d))
    assert bad==[(9,2,1)]
    assert all((x**4+72*x**3+1512*x**2+10080*x+15120)%13 for x in range(13))
    for L in range(5,21):
        h=L-sum(P[:2*L+1])
        assert h>0 and max(1371-L+1,64*L+1)**h>factorial(L-1)
    print('Factor exclusion passed. Only (9,2,1) needs the mod 13 test.')

def intervals():
    # Check all n up to 16*10^9 by intervals [x, floor(4x/3)].
    # For each d it suffices to find two primes p,p+d (even d)
    # or p,p+d+1 (odd d) in (floor(4x/3)/2,x].
    P=sieve(130000)
    def firstprimes(l,u):
        stop=min(l+20000,u+1)
        T=bytearray(b'\x01')*(stop-l)
        for p in range(2,isqrt(stop)+1):
            if P[p]:
                a=max(p*p,((l+p-1)//p)*p)
                if a>=stop:continue
                T[a-l::p]=bytes((stop-1-a)//p+1)
        return T
    x=130
    count=fallback=0
    while x<=16*10**9:
        u=(4*x)//3
        start=u//2+1
        primes=firstprimes(start,x)
        for d in range(2,min(u//65,499)+1):
            t=d+d%2
            if any(primes[j] and primes[j+t] for j in range(len(primes)-t)):
                count+=1
                continue
            fallback+=1
            assert u<len(P)
            for n in range(max(65*d,x),u+1):
                for q in range(2,d+1):
                    if P[q] and d%q==0:
                        assert any(P[p] and ((n-p)//d)%q for p in range(n//2+1,n+1)),(d,n,q)
        x=u+1
    print('Radical tests:',count,'paired intervals,',fallback,'direct intervals.')
if __name__=='__main__':
    irreducible()
    intervals()
