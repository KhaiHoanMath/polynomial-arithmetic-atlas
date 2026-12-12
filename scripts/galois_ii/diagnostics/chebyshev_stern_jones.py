"""Separate diagnostics for Articles 10, 15, 16 and 18."""
from flint import fmpz_poly as P, nmod_poly
from sympy import primerange, isprime
from time import monotonic
X=P([0,1])
def stern(k):
    f,g=P([0]),P([1])
    for bit in bin(k)[2:]:
        f,g=(f*X,f+g) if bit=='0' else (f+g,X*g)
    return f

def chebyshev():
    total=0
    for kind,b,N0,sigma,B in [('D',0,0,1,P([1])),('E',0,2,-1,X**2-1),('V',-1,1,1,X+1),('W',1,1,-1,X-1)]:
        g,f=P([2 if kind=='D' else 1]),X+b
        for n in range(1,26):
            N=2*n+N0
            for a in range(-7,8):
                R=f-a*g
                F=X**(N-1)*(X-a)+sigma*(1-a*X)
                lhs=sum(int(R[j])*X**(n-j)*(1+X**2)**j for j in range(n+1))*B
                assert lhs==F
                C=(N-1)*a*(X**2+1)-(N+(N-2)*a**2)*X
                assert X*(X-a)*F.derivative()-(N*X-(N-1)*a)*F==sigma*C
                if abs(a)>=2:
                    sub=kind if a>0 else {'V':'W','W':'V','D':'D','E':'E'}[kind]
                    extra=abs(a)==2 and ((sub=='D' and n%3==0) or (sub=='W' and n%3==1))
                    if extra:
                        R,rem=divmod(R,X-(1 if a>0 else -1))
                        assert not rem
                        assert int(R.resultant(R.derivative()))%3 if R.degree()>0 else True
                        assert (int(R(2))*int(R(-2)))%3
                    if n>=2:
                        assert len(R.factor()[1])==1
                        assert int(R(2))*int(R(-2))!=0
                total+=1
            g,f=f,X*f-g
    print("Chebyshev identity, local quadratic and exceptional factors",total,flush=True)

def exceptions():
    import sympy as sp
    x=sp.Symbol("x")
    for poly,disc,group in [
        (x**3-3*x**2+3,81,'A3'),
        (x**4-2*x**3-3*x**2+4*x+1,4752,'D4'),
        (x**5-10*x**4-15*x**3+30*x**2+25*x-10,179352250000,'D5')]:
        name,square=sp.polys.numberfields.galois_group(poly,x,by_name=True)
        assert name.value==group and sp.discriminant(poly,x)==disc
        print('Chebyshev example',sp.degree(poly,x),'discriminant',disc,'transitive group',group,flush=True)

def words():
    count=0
    for r in range(1,5):
        for b in range(1,2**r):
            m=2**r-1
            for k in range(1,19):
                index=b*(2**(r*k)-1)//m
                if b==m:f=sum(X**i for i in range(r*k))
                else:
                    if r==2:T=1+2*X
                    if r==3:T=(1+X)**2
                    if r==4:
                        T=1+2*X+3*X**2 if b in [3,6,9,12] else 1+4*X+2*X**2 if b in [5,10] else 1+2*X+X**2+X**3
                    u,v=P([0]),P([1])
                    for _ in range(1,k):u,v=v,T*v-X**r*u
                    f=stern(b)*v
                assert f*X**3==stern(index*8)
                count+=1
    print("Binary words by direct recurrence",count,flush=True)

def remdegrees(f,q):
    # Use q-power gcds and Mobius inversion, not full factorization.
    mod=nmod_poly([int(x)%q for x in f.coeffs()],q)
    if mod.gcd(mod.derivative()).degree()>0:return []
    n=mod.degree()
    a=b=nmod_poly([0,1],q)
    counts=[0]*(n+1)
    degrees=[]
    for k in range(1,n//2+1):
        b=b.pow_mod(q,mod)
        order=(b-a).gcd(mod).degree()-counts[k]
        assert order>=0 and order%k==0
        degrees += [k]*(order//k)
        for m in range(k+k,n+1,k):counts[m]+=order
        if sum(degrees)==n:break
    if sum(degrees)<n:degrees.append(n-sum(degrees))
    return degrees

def check(n,stern_mode):
    if stern_mode:
        f=stern(2**(n+2)-7)
        if n%2==0:
            f,rem=divmod(f,X+1);assert not rem
    else:
        f,rem=divmod(X**(n+1)-X**(n-1)-X**3+1,X-1);assert not rem
    d=f.degree();witness=None
    # Use direct factorization to locate primes, then independently rederive each cycle count.
    long=swap=None
    for q in primerange(2,158 if stern_mode else 152):
        fa=nmod_poly([int(x)%q for x in f.coeffs()],q).factor()[1]
        if any(e!=1 for _,e in fa):continue
        L=sorted(v.degree() for v,e in fa)
        if any(isprime(k) and d//2<k<=d-3 for k in L):
            witness=[(q,L)];break
        if d-1 in L:long=(q,L)
        if [j for j in L if j%2==0]==[2]:swap=(q,L)
        if swap and (isprime(d) or long):
            witness=[swap] if isprime(d) else [long,swap]
            break
    assert witness
    for q,L in witness:assert L==remdegrees(f,q)
    return max(q for q,L in witness)

if __name__=='__main__':
    t=monotonic()
    chebyshev()
    exceptions()
    words()
    for name,limit in [('Stern',170),('Jones',400)]:
        count=0;maximum=0
        for n in range(3,limit+1):
            maximum=max(maximum,check(n,name=='Stern'));count+=1
        print(name,'witnesses',count,'largest prime',maximum,'elapsed',int(monotonic()-t),flush=True)
