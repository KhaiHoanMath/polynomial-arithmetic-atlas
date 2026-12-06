"""Generate exact group certificates for a requested prime interval."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from flint import nmod_poly
from fekete_blocks import block_possible, prime
from fekete_replay import reduced
from fekete_signs import trace_polynomial

def generate(args):
    p,limit=args
    f=reduced(p);g=trace_polynomial(f)
    a=list(map(int,g.coeffs()));m=len(a)-1
    c=sum(f)*sum((-1)**i*t for i,t in enumerate(f))
    signed=odd=cycle=None
    sizes=(1<<(m+1))-1
    blocks={b for b in range(2,m) if m%b==0}
    shapes=[]
    for q in range(3,limit+1,2):
        if not prime(q):continue
        h=nmod_poly([z%q for z in a],q)
        disc=int(h.resultant(h.derivative()))*pow(int(h[m]),-1,q)*(-1)**(m*(m-1)//2)%q
        if not disc:continue
        if pow(disc,(q-1)//2,q)==1:
            if not signed and pow(c,(q-1)//2,q)==q-1:signed=[q,c%q,disc]
        elif not odd:odd=[q,disc]
        if blocks or not cycle or sizes!=1+(1<<m):
            factors=h.factor()[1]
            assert all(e==1 for t,e in factors)
            ds=sorted(t.degree() for t,e in factors)
            sums=1
            for d in ds:sums|=sums<<d
            old=(sizes,blocks,cycle)
            sizes&=sums
            blocks={b for b in blocks if block_possible(ds,b)}
            if not cycle:
                cycle=next((k for k in ds if k<=m-3 and prime(k) and sum(d%k==0 for d in ds)==1),None)
            if old!=(sizes,blocks,cycle):shapes.append([q,ds])
        if signed and odd and cycle and not blocks and sizes==1+(1<<m):
            return dict(p=p,shapes=shapes,signed=signed,trace_odd=odd,isolated_cycle=cycle)
    raise RuntimeError(f'No certificate found for {p} at the chosen prime bound {limit}')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('start',type=int);p.add_argument('end',type=int)
    p.add_argument('output',type=Path)
    p.add_argument('--max-witness',type=int,default=1200);p.add_argument('--workers',type=int,default=1)
    args=p.parse_args()
    if args.start<53 or args.end<args.start:p.error('use an interval starting at 53 or later')
    ps=[t for t in range(args.start,args.end+1) if prime(t)]
    with ProcessPoolExecutor(args.workers) as pool:
        rows=list(pool.map(generate,((t,args.max_witness) for t in ps)))
    args.output.write_text(json.dumps(dict(start=args.start,bound=args.end,rows=rows),separators=(',',':'))+'\n')
    print('Certified',len(ps),'prime indices.')
