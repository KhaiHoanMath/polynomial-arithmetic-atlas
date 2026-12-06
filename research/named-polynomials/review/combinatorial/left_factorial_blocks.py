"""Check !p=1 modulo all odd primes up to a bound with a disk-backed remainder forest.

Usage: python left_factorial_blocks.py 144000000. Requires python-flint 0.9.
Each range carries an affine map x -> ax+b with (a,b)=(i,1) at leaf i.
Composition through i=p has b=sum(k!,0<=k<p). Only residues are needed.
"""
from pathlib import Path
import pickle
from math import isqrt
from tempfile import TemporaryDirectory
import sys
from flint import fmpz

WIDTH = 256
SEGMENT = 1 << 20

def compose(l,r):
    return (l[0]*r[0], l[0]*r[1]+l[1])

def product(a,b):
    if b-a < WIDTH:
        u,v = fmpz(1), fmpz(0)
        for j in range(a,b+1):
            u,v=u*j,v+u
        return u,v
    mid=(a+b)//2
    return compose(product(a,mid),product(mid+1,b))

def search_interval(sieve, a, b, u, v, hits):
    count=(b-a+WIDTH)//WIDTH
    k=1 << (count-1).bit_length()
    mods=[fmpz(1)]*(2*k)
    ma=[None]*(2*k)
    for j in range(k):
        lo=a+j*WIDTH
        hi=min(b,lo+WIDTH-1)
        m=fmpz(1)
        for t in range(lo,hi+1):
            if sieve[t]: m*=t
        mods[k+j]=m
        ma[k+j]=product(lo,hi)
    for j in range(k-1,0,-1):
        mods[j]=mods[2*j]*mods[2*j+1]
        if j!=1: ma[j]=compose(ma[2*j],ma[2*j+1])
    def visit(j,u,v):
        m=mods[j]
        if m==1:return
        u,v=u%m,v%m
        if j>=k:
            lo=a+(j-k)*WIDTH
            for t in range(lo,min(b,lo+WIDTH-1)+1):
                u,v=(u*t)%m,(u+v)%m
                if sieve[t] and v%t==1:hits.append(t)
        else:
            visit(2*j,u,v)
            c,d=ma[2*j]
            mr=mods[2*j+1]
            if mr!=1:visit(2*j+1,u*(c%mr),u*(d%mr)+v)
    visit(1,u,v)

def sieve_segment(start,stop):
    flags=bytearray(b"\1")*(stop-start+1)
    if start==1:flags[:2]=b"\0\0"
    small=bytearray(b"\1")*(isqrt(stop)+1)
    for p in range(2,isqrt(stop)+1):
        if not small[p]:continue
        if p*p<len(small):small[p*p::p]=bytes((isqrt(stop)-p*p)//p+1)
        j=max(p*p,(start+p-1)//p*p)
        if j<=stop:flags[j-start::p]=bytes((stop-j)//p+1)
    return flags

def multiply_list(xs):
    while len(xs)>1:
        xs=[xs[i]*xs[i+1] if i+1<len(xs) else xs[i] for i in range(0,len(xs),2)]
    return xs[0]

class LocalSieve:
    def __init__(self,start,flags):
        self.start,self.flags=start,flags
    def __getitem__(self,index):
        return self.flags[index-self.start]

def verify_batch(args):
    from flint import ctx
    ctx.threads=1
    start,stop,root=args
    root=Path(root)
    flags=sieve_segment(start,stop)
    sieve=LocalSieve(start,flags)
    groups=[]
    for lo in range(start,stop+1,WIDTH):
        a=fmpz(1)
        for i in range(lo,min(lo+WIDTH,stop+1)):
            if sieve[i]:a*=i
        groups.append(a)
    modulus=multiply_list(groups)
    u,v=fmpz(1),fmpz(0)
    hits=[]
    for a in range(1,stop+1,SEGMENT):
        b=min(stop,a+SEGMENT-1)
        path=root/str(a)
        if a>=start:search_interval(sieve,a,b,u,v,hits)
        if path.exists():
            with path.open("rb") as f:c,d=pickle.load(f)
        else:
            c,d=product(a,b)
            with path.open("wb") as f:pickle.dump((c,d),f,protocol=5)
        u,v=(u*(c%modulus))%modulus,(u*(d%modulus)+v)%modulus
    return sum(flags),hits

def run(n):
    import json
    import subprocess
    import os
    size=4*SEGMENT
    cache=os.environ.get("ATLAS_PRODUCT_CACHE")
    with TemporaryDirectory(dir=os.environ.get("ATLAS_PRODUCT_TMP")) as tmp:
        root=Path(cache or tmp)
        root.mkdir(exist_ok=True)
        count,hits=0,[]
        for start in range(1,n+1,size):
            stop=min(n,start+size-1)
            checkpoint=root/("result-"+str(start)+"-"+str(stop)+".json")
            if checkpoint.exists():
                m,ex=json.loads(checkpoint.read_text())
            else:
                # Isolate the arbitrary-precision workspace for each batch.
                subprocess.run([sys.executable,__file__,"--batch",str(start),str(stop),str(root),str(checkpoint)],check=True)
                m,ex=json.loads(checkpoint.read_text())
            count+=m
            hits.extend(ex)
            print("through",stop,"odd primes",count,"exceptions",hits,flush=True)
    return count,hits

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--batch":
        import json
        m,hits=verify_batch((int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]))
        Path(sys.argv[5]).write_text(json.dumps([m,hits]))
    else:
        run(int(sys.argv[1]) if len(sys.argv)>1 else 144000000)
