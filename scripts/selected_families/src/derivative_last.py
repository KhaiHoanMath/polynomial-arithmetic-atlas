"""Verify remaining n,k pairs by degree patterns modulo good primes."""
from pathlib import Path
from math import comb,isqrt
from flint import nmod_poly, fmpz
if not __debug__: raise RuntimeError("Enable assertions.")
pairs=[tuple(map(int,line.split())) for line in Path(__file__).with_name("deriv.txt").read_text().splitlines()]
assert len(pairs)==len(set(pairs))==420 and max(pairs)==(352,2)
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
def check(n,k):
    d=n-k-1
    assert d>=k>=2
    pol=[comb(k+j,j) for j in range(d,-1,-1)]
    steps=0
    possible=(1<<((d//2)+1))-2
    for p in range(2,1000):
        if any(p%i==0 for i in range(2,isqrt(p)+1)): continue
        f=nmod_poly([x%p for x in pol],p)
        if f.gcd(f.derivative()).degree(): continue
        c,D=f.factor()
        assert c==1 and all(v==1 for y,v in D)
        a=nmod_poly([1],p)
        bits=1
        for y,v in D:
            check_irreducible(y,p)
            a*=y
            bits|=bits<<y.degree()
        assert a==f
        possible &=bits
        steps+=1
        if not possible:return steps,p
    raise ValueError((n,k))
r=[check(n,k) for n,k in pairs]
print('Pairs, factor patterns, largest prime:',len(r),sum(t for t,p in r),max(p for t,p in r))
