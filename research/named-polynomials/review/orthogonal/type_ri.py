"""Frobenius certificates for type R_I q-Lommel at q=2,c=3."""
import csv
import sys
from math import gcd
from pathlib import Path
from flint import nmod_poly
from certify import PRIMES, PRIMESET

def polynomials(p,nmax,q=2,c=3):
    x=nmod_poly([0,1],p)
    prev=nmod_poly([],p)
    curr=nmod_poly([1],p)
    for n in range(nmax):
        u=pow(q,n,p)
        v=(1-c*u)%p
        if not v:return
        b=u*pow(v,-1,p)%p
        a=0 if n==0 else c*u*u*pow(q,-1,p)*pow(v*last,-1,p)%p
        prev,curr=curr,(x-b)*curr-(a*x)*prev
        last=v
        yield curr

def tags(h):
    n=h.degree()
    fs=h.factor()[1]
    if any(e!=1 for _,e in fs):return set()
    ds=[v.degree() for v,e in fs]
    t=set()
    if len(ds)==1:t.add('trans')
    if n>2 and n-1 in ds:t.add('prim')
    if (n-len(ds))%2:t.add('odd')
    for d in ds:
        if d not in PRIMESET and d!=2:continue
        if 2*d>n and d<n:t.add('prim')
        if sum(x%d==0 for x in ds)==1:
            if d==2:t.add('swap')
            if d<=n-3:t.add('jordan')
    return t

def symmetric(n,t):
    return n==1 or ('trans' in t and (n==2 or ((n in PRIMESET or 'prim' in t) and ('swap' in t or {'odd','jordan'}<=set(t)))))

def make(nmax):
    t=[{} for _ in range(nmax+1)]
    for p in PRIMES:
        pending={n for n in range(1,nmax+1) if not symmetric(n,t[n])}
        if not pending:break
        for n,h in enumerate(polynomials(p,max(pending)),1):
            if n in pending:
                for k in tags(h):t[n].setdefault(k,p)
    c=csv.writer(sys.stdout,lineterminator='\n')
    c.writerow(['index','primes'])
    for n in range(1,nmax+1):
        assert symmetric(n,t[n]),(n,t[n])
        c.writerow([n,','.join(map(str,sorted(set(t[n].values()))))])

def replay(path):
    with open(path) as f:rows=list(csv.DictReader(f))
    for row in rows:
        n=int(row['index']);t=set()
        for v in row['primes'].split(','):
            if not v:continue
            p=int(v);assert p in PRIMESET
            h=list(polynomials(p,n));assert len(h)==n
            t|=tags(h[-1])
        assert symmetric(n,t),(n,t)
    print(path,len(rows),'replayed')
if __name__=='__main__':
    if sys.argv[1]=='make':make(int(sys.argv[2]))
    else:replay(sys.argv[2])
