"""Supplementary good-prime checks. No estimate in the proof uses this range.

Work with the reciprocal, which is monic. Subset sums of the factor
degrees must include every rational factor degree. For transitivity
we test that no degree from 1 through d//2 survives. At a squarefree
reduction, a factor of length L whose other lengths are coprime to L
gives an isolated L-cycle. If L > d/2 and gcd(L,d)=1 then every
nontrivial block system is impossible. In fact, the support of this
cycle must be a union of moved blocks, so its size is divisible by
the block size. In prime degree primitivity is automatic. In a
primitive group a transposition gives S_d, and a prime cycle fixing
at least three points gives A_d by Jordan. In degree four a 3-cycle
suffices for containment of A_4. The sign is computed by the exact
resultant and also tested against each factorization.

At (4,7) or (6,8), (6,10), the script tests the lower bounds in
Sections 8 and 2 (transitive with a transposition or a 5-cycle,
respectively). For the exceptional upper bounds use the resolvents
in those sections. No other inputs here depend on those sections.
"""
import sys
from functools import lru_cache
from math import comb,gcd,isqrt
from flint import fmpz_poly,nmod_poly
if not __debug__: raise RuntimeError("Assertions must be enabled.")
primes=[n for n in range(2,10000) if all(n%i for i in range(2,isqrt(n)+1))]

@lru_cache(None)
def features(D):
    d=sum(D)
    bits=1
    for a in D:bits|=bits<<a
    cycles={a for i,a in enumerate(D) if a>1 and
            all(i==j or gcd(a,b)==1 for j,b in enumerate(D))}
    primitive=any(2*a>d and gcd(a,d)==1 for a in cycles)
    jordan=2 in cycles or (d==4 and 3 in cycles) or any(a in primes and a<=d-3 for a in cycles)
    return bits,primitive,jordan,cycles

def test(n,d):
    F=[comb(n,i) for i in range(d,-1,-1)]
    f=fmpz_poly(F)
    delta=(-1)**(d*(d-1)//2)*int(f.resultant(f.derivative()))
    assert delta
    even=(delta>0 and isqrt(delta)**2==delta)
    assert even==((d,n)==(12,16)),(n,d,delta)
    mask=(2<<(d//2))-2
    primitive=d in primes
    sufficient=d<=3
    special=(d,n) in ((4,7),(6,8),(6,10))
    for p in primes:
        if delta%p==0:continue
        R=nmod_poly([a%p for a in F],p)
        lead,Q=R.factor()
        assert int(lead)==1 and all(e==1 for _,e in Q)
        product=nmod_poly([1],p)
        for factor,_ in Q:product*=factor
        assert product==R
        D=tuple(sorted(a.degree() for a,_ in Q))
        assert sum(D)==d and pow(delta%p,(p-1)//2,p)==(-1)**(d-len(D))%p
        bits,prim,alt,cycles=features(D)
        mask&=bits
        primitive|=prim
        if special:
            sufficient|=(2 if d==4 else 5) in cycles
        else:sufficient|=alt
        if not mask and sufficient and (primitive or special):return p
    raise AssertionError((n,d,mask,primitive,sufficient))

if __name__=='__main__':
    B=int(sys.argv[1]) if len(sys.argv)>1 else 5000
    count=0
    for d in range(2,16):
        M=max(test(n,d) for n in range(d+2,B+1))
        count+=B-d-1
        print(f"d = {d}, {B-d-1} inputs, largest prime {M}",flush=True)
    print("Good-prime tests passed for",count,"truncations through n =",B)
