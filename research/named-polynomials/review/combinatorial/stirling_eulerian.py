"""Prime certificates for Stirling-permutation descent polynomials of orders 2 and 3."""
from pathlib import Path
from math import isqrt
from flint import fmpz_poly,nmod_poly
import csv,sys
X=fmpz_poly([0,1])
HERE=Path(__file__).resolve().parent

def primes(limit):
    return [p for p in range(2,limit+1) if all(p%d for d in range(2,isqrt(p)+1))]
def properties(f,p):
    z=nmod_poly([int(v)%p for v in f],p)
    d=f.degree()
    if z.degree()!=d:return (False,)*3
    factors=z.factor()[1]
    if any(e!=1 for _,e in factors):return (False,)*3
    sizes=[h.degree() for h,_ in factors]
    return sizes==[d],d-1 in sizes,sizes.count(2)==1 and all(s==2 or s%2 for s in sizes)
def run(r,limit,generate=False):
    path=HERE/f'Stirling{r}.csv'
    if generate:
        file=path.open('w')
        w=csv.writer(file,lineterminator='\n');w.writerow(['n','irreducible','point_stabilizer','transposition'])
        ps=primes(15001)
    else:
        with path.open() as file:rows=list(csv.DictReader(file))
        assert [int(row['n']) for row in rows]==list(range(2,limit+1))
    z=fmpz_poly([1])
    for n in range(2,limit+1):
        a=list(z)
        z=(1+r*(n-1)*X)*z+X*(1-X)*z.derivative()
        assert list(z)==[((j+1)*a[j] if j<len(a) else 0)+((r*(n-1)-j+1)*a[j-1] if j else 0) for j in range(n)]
        d=n-1
        if generate:
            evidence=[0]*3
            for p in ps:
                good=properties(z,p)
                for i in ([0] if d<3 else range(3)):
                    if good[i] and not evidence[i]:evidence[i]=p
                if evidence[0] and (d<3 or all(evidence)):break
            assert evidence[0] and (d<3 or all(evidence)),(n,r,evidence)
            w.writerow([n,*evidence]);file.flush()
        else:
            row=rows[n-2]
            for j,k in enumerate(('irreducible','point_stabilizer','transposition')):
                p=int(row[k])
                if p==0:assert d<3 and j>0;continue
                assert p >= 2 and all(p % k for k in range(2, isqrt(p)+1))
                assert properties(z,p)[j]
    if generate:file.close()
    print(r,limit,'generated' if generate else 'verified')

if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]),len(sys.argv)>3 and sys.argv[3]=='make')
