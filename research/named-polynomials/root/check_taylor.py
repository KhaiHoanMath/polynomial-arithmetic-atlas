"""Exact tame-inertia certificates for four Taylor families, using Python + python-flint.
Run python check_taylor.py 1000000. Sequence is deterministic; no random primality tests.
"""
from math import isqrt,factorial
from functools import lru_cache
from bisect import bisect_right
import sys,hashlib,struct,itertools
from flint import fmpz_poly, nmod_poly

def prime_list(b):
    sieve=bytearray([1])*(b+1)
    sieve[:2]=bytes(2)
    for p in range(2,isqrt(b)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((b-p*p)//p+1)
    return [i for i in range(2,b+1) if sieve[i]]

@lru_cache(None)
def folded(r,delta):
    c=[1]*(r+1)
    for j in range(r,0,-1):
        t=2*j+delta
        c[j-1]=c[j]*t*(t-1)
    return c

@lru_cache(None)
def disc(r,d):
    if r<2: return 1
    f=fmpz_poly(folded(r,d))
    return int(f.resultant(f.derivative()))  # sign immaterial modulo p

def find_coeff_witness(m,d,parity,rail):
    for j in range(bisect_right(rail,2*m+d)-1,-1,-1):
        p=rail[j]
        if p<=m: break
        k=(p+1-2*d)//2
        if k>m or (parity and k==m): continue
        r=m-k
        assert k%2==parity
        if disc(r,1-d)%p: return p
    return 0

def jordan(m,primes):
    # A q-cycle from a slope -2/q for both delta; q lies in (m/2,(2m+1)/3].
    j=bisect_right(primes,min((2*m+1)//3,m-3))-1
    if j<0:return 0
    q=primes[j]
    return q if 2*q>m and q*q>2*m+1 and q%2 else 0

def finite(mmax):
    primes=prime_list(max(2*mmax+5,2000))
    rails={x:[p for p in primes if p%4==x] for x in [1,3]}
    exceptional=[]
    h=hashlib.sha256()
    for m in range(1,mmax+1):
        q=jordan(m,primes)
        for d in (0,1):
            even=find_coeff_witness(m,d,0,rails[3-2*d])
            odd=find_coeff_witness(m,d,1,rails[1+2*d])
            if not (q and even and odd):
                exceptional.append((m,d,q,even,odd))
            h.update(struct.pack('>IIIII',m,d,q,even,odd))
    print('Limit',mmax,'exceptions to the uniform certificate:', len(exceptional), '\n',exceptional,flush=True)
    print('Digest, big-endian 5 unsigned 32-bit fields for (m,delta,q,p_even,p_odd):',h.hexdigest(),flush=True)
    return exceptional

if __name__=='__main__':
    finite(int(sys.argv[1]) if len(sys.argv)>1 else 10000)
