"""Check the sextic truncation on the 16 Pell orbits with possible projective group.

Requires Python 3.11+ and python-flint. The default cutoff j<=2,000,000
contains every 8<=n<=10^(1,000,000). No integer of that size is constructed.
"""
from itertools import product
from math import comb, gcd, isqrt
from flint import nmod_poly
from functools import lru_cache
from pathlib import Path
import json
import argparse

def primes(limit):
    return [n for n in range(7,limit+1) if all(n % d for d in range(2,isqrt(n)+1))]

def projective_types():
    found=set()
    for a,b,c,d in product(range(5), repeat=4):
        if (a*d-b*c)%5==0:continue
        perm=[]
        for t in range(6):
            N,D=(a,c) if t==5 else (a*t+b,c*t+d)
            perm.append(N*pow(D,-1,5)%5 if D%5 else 5)
        remaining=set(range(6)); lengths=[]
        while remaining:
            x=min(remaining); n=0
            while x in remaining:
                remaining.remove(x); n+=1; x=perm[x]
            lengths.append(n)
        found.add(tuple(sorted(lengths)))
    return found

ALLOWED=projective_types()
@lru_cache(None)
def witness_residues(p):
    answer=set()
    for n in range(6,p):
        factors=nmod_poly([comb(n,j)%p for j in range(7)],p).factor()[1]
        if all(e==1 for _,e in factors) and tuple(sorted(f.degree() for f,_ in factors)) not in ALLOWED:
            answer.add(n)
    return answer

def seeds():
    for a,b in product((1,2,3,5,6,10,15,30),repeat=2):
        if 2%gcd(a,b):continue
        D=a*b
        if isqrt(D)**2==D:
            # D square implies squarefree a=b, so a*(u-v)*(u+v)=2.
            # For positive u>v this product is at least 3.
            assert a==b
            continue
        s=1
        while True:
            s+=1; h=isqrt((s*s-1)//D)
            if s*s-D*h*h==1:break
        for y in range(isqrt(h*h*2*a)+1):
            x=isqrt(D*y*y+2*a)
            if x*x==D*y*y+2*a and x%a==0 and y*y<h*h*2*a:
                yield a,b,x,y,s,h

def sieve(stream,limit,bound):
    a,b,x,y,s,h=stream; D=a*b
    # j<=limit, n=x_j^2/a+2; squarefree a is a unit modulo every prime p>=7.
    mask=bytearray(b'\x01')*(limit+1); used=[]
    for p in primes(bound):
        good=witness_residues(p)
        if not good:continue
        X,Y=x%p,y%p;target=(X,Y);j=0;deleted=[];ia=pow(a,-1,p)
        while True:
            if (ia*X*X+2)%p in good:deleted.append(j)
            X,Y=(s*X+D*h*Y)%p,(h*X+s*Y)%p
            j+=1
            if (X,Y)==target:break
            assert j<=p*p
        if not deleted:continue
        found=0
        for start in deleted:
            if start>limit:continue
            vals=mask[start::j]
            found+=vals.count(1)
            mask[start::j]=b'\0'*len(vals)
        if found:used.append([p,j,found])
        if mask.count(1)<=3 and not any(mask[3:]):break
    remain=[i for i,v in enumerate(mask) if v]
    small={};X,Y=x,y
    for j in range(min(limit+1,16)):
        if j in remain:small[j]=X*X//a+2
        X,Y=s*X+D*h*Y,h*X+s*Y
    return dict(seed=list(stream),prime_period_eliminations=used,remaining=remain,small_indices=small)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=2_000_000);p.add_argument('--prime-bound',type=int,default=1500);p.add_argument('--output');args=p.parse_args()
    assert len(ALLOWED)==7
    result=[]
    for st in seeds():
        r=sieve(st,args.limit,args.prime_bound)
        result.append(r)
        print(st,'primes',len(r['prime_period_eliminations']),'survivors',r['remaining'][:30],r['small_indices'],flush=True)
    if args.limit==2_000_000 and args.prime_bound>=263:
        assert len(result)==16
        assert all(set(r['remaining'])==set(r['small_indices']) for r in result)
        assert sorted({n for r in result for n in r['small_indices'].values() if n>=8})==[8,10]
    if args.output:Path(args.output).write_text(json.dumps(dict(limit=args.limit,prime_bound=args.prime_bound,streams=result),indent=1)+'\n')
