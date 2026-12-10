"""Elementary integer certificates for the half-integral Lommel theorem.
Run python3 -B -S verify_half.py. No external data or libraries needed.
"""
from bisect import bisect_right
from math import factorial, gcd, isqrt
from functools import lru_cache

def primes(n):
    r=bytearray([1])*(n+1)
    r[:2]=b'\0\0'
    for x in range(2,isqrt(n)+1):
        if r[x]:
            r[x*x::x]=b'\0'*((n-x*x)//x+1)
    return [i for i,v in enumerate(r) if v]


def vf(n,p):
    w=0
    while n:
        n//=p
        w+=n
    return w

def poly(N,e,p):
    """Newton polygon in Y=X^2, with increasing exponents."""
    hull=[]
    for i in range((N-e)//2+1):
        j=2*i+e
        v=vf(N+j,p)-vf(N-j,p)-vf(j,p)-(j if p==2 else 0)
        while len(hull)>=2:
            a,b=hull[-2]
            c,d=hull[-1]
            if (d-b)*(i-c)<(v-d)*(c-a):break
            hull.pop()
        hull.append((i,v))
    return [(x1-x0,(x1-x0)//gcd(x1-x0,y1-y0))
        for (x0,y0),(x1,y1) in zip(hull,hull[1:])]

def possible(edges):
    a=1
    for L,d in edges:
        # possible degrees are subset sums of multiples of the slope denominators
        for _ in range(L//d):
            a |= a << d
    return a

def excludes(N,e,K,p):
    if not (p>=3*K+2*e+1 or K==2 and e and p>=5):return False
    P=1
    for ell in range(1 if K==2 and e else -K-e,K+e):
        if e and ell in (-1,0): continue
        x=N-ell
        if x%p: continue
        while x%p==0: x//=p;P*=p
        if K==2 and e: return (P+2*ell)*(p-1-K) > K*(p-1)*(floorlog(2*N,p)-floorlog(P,p))
        if P==p: return p>max(2*max(-ell,0),K+1)+K*floorlog(2*N,p)
        return (P-2*max(-ell,0))*(p-1-K)>K*(p-1)*floorlog(2*N,p)
    return False
def floorlog(n,p):
    j=0
    while n>=p:n//=p;j+=1
    return j
def test_low():
    for e in (0,1):
        hits=[];nc=0;np=0
        for N in range(2+e,16384):
            m=(N-e)//2
            if m<=1:continue
            q=ps[bisect_right(ps,N+1)]
            h=(q-N-1-e)//2
            # A single segment of length m-h and rise one
            assert q<=2*N-1
            if h<m-h:
                mask=(1<<(h+1))-2
            else: mask=(1<<(m//2+1))-2
            for k in range(1,min(h,m//2)+1):
                K=2*k
                if not (mask>>k)&1:continue
                for ell in range(1 if K==2 and e else -K-e,K+e):
                    if e and ell in (-1,0):continue
                    x=N-ell
                    if x<2:continue
                    for p in ps:
                        if p*p>x: break
                        while x%p==0:x//=p
                    if x>1 and excludes(N,e,K,x):
                        mask^=1<<k;nc+=1
                        break
            if not mask:continue
            np+=1
            for p in ps:
                if p>2*N:break
                mask &= possible(poly(N,e,p))
                if not mask:break
            if mask:hits.append((N,e,[i for i in range(1,mask.bit_length()) if mask>>i&1]))
        assert not hits
        print("Small degrees",e,"slope bound",nc,"additional polygons",np,"unresolved",hits,flush=True)

from itertools import accumulate
ps=primes(300000)
bits=[0]+list(accumulate(p.bit_length() for p in ps))
@lru_cache(maxsize=None)
def exp_list(p):
    a=[];x=p
    while x.bit_length()<3200:
        a.append(x.bit_length());x*=p
    return a
def limit(K,e,H,crude):
    # N < 2^H implies 2N <2^(H+1)
    special=K==2 and e==1
    start=5 if special else 3*K+2*e+1
    s=bisect_right(ps,start-1)
    if not special:assert 2*(2*K-s)>=K
    D=8 if special else factorial(2*K+2*e-1)
    def jmax(p): return bisect_right(exp_list(p),H+1)
    def allowed(p):
        if special:return (p+2)*(p-3)<=2*(p-1)*(jmax(p)-1)
        return p<=2*(K+e)+K*jmax(p)
    i=s;right=len(ps)-1
    assert not allowed(ps[right])
    while i<right:
        mid=(i+right)//2
        if allowed(ps[mid]):i=mid+1
        else:right=mid
    if crude:B=bits[i]-bits[s]+D.bit_length()
    else:
        for p in ps[s:i]:D*=p
    for a in range(s,i):
        p=ps[a]; j=jmax(p)
        P=p*p;r=2
        if (P-2*(K+e))*(p-1-K)>K*(p-1)*j: break
        while True:
            if special:
                if (P+2)*(p-1-2)>2*(p-1)*(j-r):break
            elif (P-2*(K+e))*(p-1-K)>K*(p-1)*j:break
            if crude:B+=p.bit_length()
            else:D*=p
            P*=p;r+=1
    return (B if crude else D),(1 if special else 2*K-s)

def boxes():
 c=0
 for K in range(2,1000,2):
    for e in ([0,1] if K==2 else [1]):
        L=14; end=3072
        while L<end:
           H=min(end,L+max(1,L//8))
           crude=L>=64
           D,a=limit(K,e,H,crude)
           N=max(1<<L,100*K)
           if N<(1<<H) and ((L-1)*a<D if crude else (N-K)**a<=D): raise AssertionError((K,e,L,H))
           c+=1
           L=H
 print("boxes",c)

def periodic():
    for a,n,z in [(1,17,4),(3,33,1)]:
        for y in [1,3,5,7]:
            r,s=0,1
            for j in range(48):
                r,s=s,((2*j+a)*s*(y if j%2 else 1)-r)%8
                if j+1==n:assert s==z
            assert (r,s)==(0,1)
    print('The four odd residues give period dividing 48 and the stated obstructions.')

def trim(a):
    while a and not a[-1]:a.pop()
    return a

def rem(a,b,p):
    u=pow(b[-1],-1,p)
    while len(a)>=len(b):
        v=u*a[-1]%p
        t=len(a)-len(b)
        for i,c in enumerate(b):a[t+i]=(a[t+i]-c*v)%p
        trim(a)
    return a

def polygcd(a,b,p):
    while b:a,b=b,rem(a[:],b,p)
    return a

def mul(a,b,f,p):
    z=[0]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]=(z[i+j]+x*y)%p
    return rem(trim(z),f,p)
def power(a,n,f,p):
    u=[1]
    while n:
        if n%2:u=mul(u,a,f,p)
        a=mul(a,a,f,p)
        n//=2
    return u

def frobenius(f,p):
    # Count roots of exact degree d and, among them, nonsquares in F_(p^d).
    f=trim([x%p for x in f])
    deriv=trim([(i*x)%p for i,x in enumerate(f)][1:])
    if len(polygcd(f,deriv,p))>1:return None
    m=len(f)-1
    roots=[0];neg=[0];degrees=[]
    X=[0,1];z=X
    for d in range(1,m+1):
        z=power(z,p,f,p)
        h=(z+[0,0])[:max(len(z),2)]
        h[1]=(h[1]-1)%p
        g=polygcd(f,trim(h),p)
        count=len(g)-1
        negative=0
        if count:
            t=power(X,(p**d-1)//2,g,p)
            t[0]=(t[0]+1)%p
            negative=len(polygcd(g,trim(t),p))-1
        for i in range(1,d):
            if d%i==0:
                count-=roots[i]
                if d//i%2:negative-=neg[i]
        assert 0<=negative<=count and count%d==negative%d==0
        roots.append(count);neg.append(negative)
        degrees+=[d]*(count//d)
        if sum(degrees)==m:break
    assert sum(degrees)==m
    from math import lcm
    M=lcm(*degrees)
    return degrees,sum(neg[d] for d in set(degrees) if M//d%2)

def smallgroups():
    cnt=0;maxp=0
    for e in [0,1]:
        for delta in [0,1]:
            for m in range(2,16):
                N=2*m+e+delta
                f=[]
                for j in range(m+1):
                    L=2*j+e
                    b=factorial(N+L)//(2**L*factorial(N-L)*factorial(L))
                    f.append((-1)**j*b)
                ok=[False]*3
                for p in ps:
                    if p<=2*N:continue
                    assert p<=223
                    v=frobenius(f,p)
                    if v is None:continue
                    dd,w=v
                    ok[0]|=(m-1 in dd)
                    ok[1]|=([x for x in dd if x%2==0]==[2])
                    ok[2]|=(0<w<m)
                    if all(ok):break
                assert all(ok)
                maxp=max(maxp,p);cnt+=1
            for m in range(16,61):
                N=2*m+e+delta
                assert any(any(d==p for L,d in poly(N,e,p))
                           for p in ps[:bisect_right(ps,m-3)] if m//2<p)
    print('Frobenius checks:',cnt,'cases. Largest prime:',maxp)
    print('Jordan slopes for all 16 through 60.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use Python without optimization.')
    for N in range(32,888):
        assert any(N+3<q<2*N and (2*N+1-q)%4==0 for q in ps[:bisect_right(ps,2*N)])
    periodic()
    test_low()
    smallgroups()
    boxes()
