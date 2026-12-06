"""Exact compatibility of a cycle partition with a system of blocks of prescribed size."""
from functools import lru_cache
from math import gcd,isqrt

def prime(n):
    return n>1 and all(n%u for u in range(2,isqrt(n)+1))

def block_possible(ds,b):
    deg=sum(ds);k=deg//b
    # A prime divisor of an element order must divide b!^k k!.
    for d in ds:
        t=d
        for u in range(2,isqrt(t)+1):
            if t%u:continue
            if u>max(b,k):return False
            while t%u==0:t//=u
        if t>max(b,k):return False
    if b==2:
        return all(ds.count(s)%2==0 for s in set(ds) if s%2)
    if k==2:
        if all(s%2==0 for s in ds):return True
        sums=1
        for s in ds:sums|=sums<<s
        return bool((sums>>b)&1)
    # Large numbers of cycles can instead be handled by another Frobenius.
    if len(ds)>15:return True
    # One orbit on blocks of length l gives cycles of lengths l*t_i,
    # where the t_i form a partition of b. Seek a partition into such orbits.
    n=len(ds);full=(1<<n)-1
    sums=[0]*(full+1);gcds=[0]*(full+1);valid=[[] for i in ds]
    for mask in range(1,full+1):
        low=mask&-mask;i=low.bit_length()-1;prev=mask^low
        sums[mask]=sums[prev]+ds[i]
        gcds[mask]=gcd(gcds[prev],ds[i])
        val=sums[mask]
        if val%b or gcds[mask]%(val//b):continue
        valid[i].append(mask)
    @lru_cache(None)
    def cover(rem):
        if not rem:return True
        i=(rem&-rem).bit_length()-1
        return any(rem&z==z and cover(rem^z) for z in valid[i])
    return cover(full)
