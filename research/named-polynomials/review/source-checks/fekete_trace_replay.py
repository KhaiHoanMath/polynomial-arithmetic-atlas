"""Replay root-pair, irreducibility, Jordan cycle, and sign data for the prime Fekete table.

The optional --workers argument speeds up replay over independent primes.
"""
import argparse,json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from flint import nmod_poly
from fekete_replay import isprime,reduced
from fekete_blocks import block_possible
from fekete_signs import trace_polynomial

def verify(row):
    p=row['p']
    f=reduced(p);g=trace_polynomial(f);m=g.degree();a=list(map(int,g.coeffs()))
    assert m%2==0
    def discr(q):
        h=nmod_poly([z%q for z in a],q)
        return int(h.resultant(h.derivative()))*pow(int(h[m]),-1,q)*(-1)**(m*(m-1)//2)%q
    q,r,s=row['signed'];assert isprime(q) and r==sum(f)*sum(val*(-1)**j for j,val in enumerate(f))%q
    assert s==discr(q) and pow(s,(q-1)//2,q)==1 and pow(r,(q-1)//2,q)==q-1
    q,d=row['trace_odd'];assert isprime(q) and d==discr(q) and pow(d,(q-1)//2,q)==q-1
    possible=(1<<(m+1))-1;large=False;isolated=False;shapes=[]
    for q,expected in row['shapes']:
        assert isprime(q)
        h=nmod_poly([z%q for z in a],q)
        fac=h.factor()[1]
        assert all(k==1 for u,k in fac)
        actual=sorted(u.degree() for u,k in fac);assert actual==expected
        shapes.append(actual)
        large|=any(2*e>m and e<=m-3 and isprime(e) for e in actual)
        isolated|=any(e<=m-3 and isprime(e) and sum(d%e==0 for d in actual)==1 for e in actual)
        degrees=1
        for e in actual:degrees|=degrees<<e
        possible&=degrees
    assert possible==1+(1<<m) and isolated
    if not large:
        for b in range(2,m):
            if m%b==0:assert any(not block_possible(shape,b) for shape in shapes)
    # A second way of checking the trace normalization at every modular witness.
    # No division occurs at x=2 modulo any of the (odd) witness primes.
    for q in {row['signed'][0],row['trace_odd'][0],*[v[0] for v in row['shapes']]}:
        t=(2+pow(2,-1,q))%q
        G=0
        for val in reversed(a):G=(G*t+val)%q
        F=0
        for val in reversed(f):F=(F*2+val)%q
        assert F==pow(2,m,q)*G%q
    return p

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--supplement',action='store_true')
    opts=parser.parse_args()
    filename='fekete-supplement.json' if opts.supplement else 'fekete-traces.json'
    d=json.loads(Path(__file__).with_name(filename).read_text())
    if opts.supplement:
        expected=sorted({r['p'] for r in d['rows']})
        assert all(isprime(p) for p in expected)
        assert all(p in expected for p in range(4001,d['bound']+1) if isprime(p))
    else:expected=[i for i in range(53,d['bound']+1) if isprime(i)]
    with ProcessPoolExecutor(opts.workers) as pool:
        assert list(pool.map(verify,d['rows']))==expected
    print('Verified',len(expected),'trace and full signed-group certificates; continuous through',d['bound'])
