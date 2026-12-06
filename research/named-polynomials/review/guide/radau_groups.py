"""Generate or replay Frobenius certificates for Legendre–Radau interior nodes."""
from pathlib import Path
from argparse import ArgumentParser
from math import comb
import csv
from flint import fmpz_poly, nmod_poly
from euler_frobenius import prime, full

DIR=Path(__file__).resolve().parent
def polynomial(n):
    return fmpz_poly([(-1)**(n+k)*comb(n,k)*comb(n+1+k,k) for k in range(n+1)])
def inspect(f,p,n):
    g=nmod_poly(f.coeffs(),p);tags=set()
    if g.degree()!=n:return tags,(1<<(n+1))-1
    fs=g.factor()[1]
    if any(e>1 for _,e in fs):return tags,(1<<(n+1))-1
    ds=[g.degree() for g,_ in fs]
    possible=1
    for d in ds:
        possible|=possible<<d
        if d==n-1 or (n//2<d<n and prime(d)):tags.add('primitive')
        if prime(d) and sum(r%d==0 for r in ds)==1:
            if d==2:tags.add('transposition')
            if d<=n-3:tags.add('jordan')
    if (n-len(ds))%2:tags.add('odd')
    return tags,possible
def compute(n,primes):
    f=polynomial(n);tags=set();possible=(1<<(n//2+1))-2;used=[]
    for p in primes:
        assert prime(p)
        t, mask=inspect(f,p,n)
        if t-tags or (mask&possible)!=possible:
            tags.update(t);possible&=mask;used.append(p)
        if not possible and full(n,tags):break
    return not possible and full(n,tags),used
if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('operation',choices=('generate','verify'));parser.add_argument('--bound',type=int,default=300)
    args=parser.parse_args();path=DIR/'radau-groups.csv'
    if args.operation=='generate':
        primes=[p for p in range(3,10000,2) if prime(p)]
        with path.open('w',newline='') as f:
            w=csv.writer(f,lineterminator='\n');w.writerow(('degree','group','witness_primes'))
            for n in range(1,args.bound+1):
                success, witnesses=compute(n,primes)
                if not success:
                    print('Unresolved',n,flush=True)
                w.writerow((n,'S' if success else 'undetermined',' '.join(map(str,witnesses))))
    else:
        with path.open() as f:rows=list(csv.reader(f))[1:]
        assert [int(r[0]) for r in rows]==list(range(1,len(rows)+1))
        for n,group,ps in rows:
            ok,_=compute(int(n),list(map(int,ps.split())))
            assert ok==(group=='S')
        print('Radau groups replayed through',len(rows))
