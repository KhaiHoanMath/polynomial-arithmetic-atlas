"""Force the full even-rank hyperoctahedral group from a published symmetric trace group."""
import argparse, json
from math import isqrt
from pathlib import Path
from flint import fmpz_poly,nmod_poly
from fekete_replay import isprime,reduced

def trace_polynomial(f):
    m=(len(f)-1)//2
    assert f==f[::-1] and m%2==0
    t=fmpz_poly([0,1])
    a,b=fmpz_poly([2]),t
    g=fmpz_poly([f[m]])
    for i in range(1,m+1):
        g+=f[m+i]*b
        a,b=b,t*b-a
    return g

def discriminant_mod(g,q):
    h=nmod_poly([int(a)%q for a in g],q)
    m=h.degree()
    return int(h.resultant(h.derivative()))*pow(int(h[m]),-1,q)*(-1)**(m*(m-1)//2)%q

def prime_witness(p):
    f=reduced(p)
    c=sum(f)*sum((-1)**i*a for i,a in enumerate(f))
    g=trace_polynomial(f)
    for q in range(3,5000,2):
        if not isprime(q) or pow(c,(q-1)//2,q)!=q-1:continue
        d=discriminant_mod(g,q)
        if pow(d,(q-1)//2,q)==1:
            return [q,c%q,d]
    return []

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--limit',type=int,default=1600)
    args=parser.parse_args()
    answers={str(p):prime_witness(p) for p in range(7,args.limit) if isprime(p)}
    missing=[k for k,v in answers.items() if not v]
    print('Cases',len(answers),'no witness',missing,'largest usable witness',max(i[0] for i in answers.values() if i))
    target=Path(__file__).with_name('fekete-signs.json')
    if args.write:target.write_text(json.dumps(answers,indent=1)+'\n')
    elif args.limit==1600:assert json.loads(target.read_text())==answers
