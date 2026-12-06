"""Verify the large Rudin–Shapiro factor-degree witnesses using only standard Python.

Usage: python atlas4_rudin_verify.py /path/to/certificates.csv /path/to/shapes.json
The finite-field polynomials are reconstructed using the binary digit description
of the Rudin–Shapiro sequence. No factorization package or primality oracle is used.
"""
from array import array
from csv import DictReader
from math import isqrt
from pathlib import Path
import json,sys
from atlas4_euler_verify import exact_divide,gcd_poly,monic,subx,trim

def packed(a):
    # Fixed 64-bit radix, enough for all coefficient convolution sums checked below.
    buf=array('Q',a)
    if sys.byteorder!='little':
        buf.byteswap()
    return int.from_bytes(buf.tobytes(),'little')

def unpacked(x,n,p):
    buf=array('Q')
    buf.frombytes(x.to_bytes(8*n,'little'))
    if sys.byteorder!='little':
        buf.byteswap()
    return [b%p for b in buf]

class Modulus:
    def __init__(self,f,p):
        self.f=monic(f,p)
        self.p=p
        self.d=len(f)-1
        assert self.d*(p-1)**2<2**64
        reversed_f=self.f[::-1]
        # The leading coefficient of f is 1. Invert its reversal modulo X^d
        # by equating coefficients of the product to (1,0,...,0).
        inverse=[1]
        for j in range(1,self.d):
            inverse.append(-sum(reversed_f[k]*inverse[j-k] for k in range(1,j+1))%p)
        self.inv_packed=packed(inverse)
        self.f_packed=packed(self.f)

    def multiply(self,a,b):
        n=len(a)+len(b)-1
        if not a or not b:
            return []
        raw=unpacked(packed(a)*packed(b),n,self.p)
        if n<=self.d:
            return trim(raw)
        high=raw[self.d:][::-1]
        count=len(high)
        mask=(1<<(64*count))-1
        quotient_high=unpacked((packed(high)*self.inv_packed)&mask,count,self.p)
        lowcount=self.d
        lowmask=(1<<(64*lowcount))-1
        sub=unpacked((packed(quotient_high[::-1])*self.f_packed)&lowmask,lowcount,self.p)
        return trim([(u-v)%self.p for u,v in zip(raw[:self.d],sub)])

    def frobenius(self,a):
        ret=[1]
        k=self.p
        while k:
            if k%2:
                ret=self.multiply(ret,a)
            k//=2
            if k:
                a=self.multiply(a,a)
        return ret

def check(degs,f,p):
    assert p>1 and all(p%k for k in range(2,isqrt(p)+1))
    d=len(f)-1
    assert f[-1]%p and sum(degs)==d
    ring=Modulus([v%p for v in f],p)
    assert len(gcd_poly(ring.f,trim([(i*c)%p for i,c in enumerate(ring.f) if i]),p))==1
    # deg gcd(f,T^(p^j)-T) is the sum of the degrees of all irreducible
    # factors whose degree divides j. Testing every divisor of a listed
    # degree recovers their counts by inversion. Their sum exhausts d.
    targets={j for k in degs for j in range(1,k+1) if k%j==0}
    x=[0,1]
    for j in range(1,max(targets)+1):
        x=ring.frobenius(x)
        if j in targets:
            if j==d and degs==[d]:
                actual=d if x==[0,1] else len(gcd_poly(ring.f,subx(x,p),p))-1
            else:
                actual=len(gcd_poly(ring.f,subx(x,p),p))-1
            assert actual==sum(k for k in degs if j%k==0),(d,p,j,actual,degs)

if __name__=='__main__':
    rows=list(DictReader(Path(sys.argv[1]).open()))
    shapes=json.loads(Path(sys.argv[2]).read_text())
    for r in rows:
        n=int(r['n']);f=[(-1)**((j&(j>>1)).bit_count()) for j in range(2**n)]
        if n%2:f=exact_divide(f,[1,1])
        d=len(f)-1
        for key in ('cyc','twotrans','transp'):
            if not r[key]:
                assert (n,key)==(3,'twotrans')
                continue
            s=shapes[str(n)][key]
            assert s==[d] if key=='cyc' else (s==[1,d-1] if key=='twotrans' else s.count(2)==1 and all(i==2 or i%2 for i in s))
            check(s,f,int(r[key]))
            print('verified',n,key,r[key],s,flush=True)
