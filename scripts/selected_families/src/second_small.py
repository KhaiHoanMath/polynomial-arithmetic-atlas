"""Frobenius certificates for all second derivatives with 8<=n<=200."""
from math import isqrt
from flint import nmod_poly
if not __debug__: raise RuntimeError("Enable assertions.")
def prime(p): return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
primes=[i for i in range(2,30000) if prime(i)]
def check_irreducible(h,p):
    m=h.degree()
    if m==1:return
    prime_divisors=[q for q in range(2,m+1)
                    if m%q==0 and all(q%i for i in range(2,isqrt(q)+1))]
    tests={m//q for q in prime_divisors}
    x=nmod_poly([0,1],p)%h
    xp=x
    for k in range(1,m+1):
        xp=xp.pow_mod(p,h)
        if k in tests:assert (xp-x).gcd(h).degree()==0
    assert xp==x
def certificate(n):
    d=n-3; prim=prime(d); jordan=False
    for p in primes:
        f=nmod_poly([((j+1)*(j+2)//2)%p for j in range(d,-1,-1)],p)
        if f.gcd(f.derivative()).degree():continue
        c,D=f.factor()
        a=nmod_poly([1],p)
        assert c==1 and all(i==1 for h,i in D)
        lengths=[]
        for h,i in D:
            check_irreducible(h,p)
            a*=h
            lengths.append(h.degree())
        assert a==f
        for q in lengths:
            if q==d-1 or (prime(q) and d<2*q<2*d):prim=True
            if prime(q) and sum(i%q==0 for i in lengths)==1 and (q<=d-3):jordan=True
        if jordan and prim:return p
    raise ValueError(n)
result=[certificate(n) for n in range(8,201)]
print("Cases, maximum prime:",len(result),max(result))
