"""Certify the cubic Thue and Frobenius steps for binomial sections of degree four and five."""
import argparse, ast, json, subprocess
from itertools import product
from math import comb,gcd,prod
from pathlib import Path
from flint import nmod_poly

tests={
  4: {7:(11,[1,1,2]), 9:(11,[1,3]), 19:(13,[1,3])},
  5: {7:(19,[2,3]),8:(5,[2,3]),11:(37,[2,3]),12:(17,[1,1,3]),18:(23,[1,1,3]),
      27:(17,[1,1,3]),83:(5,[2,3]),6862:(23,[2,3])}
}
def classify(r,j,k,primes,gp):
    dif=k-j
    coeff=sorted(prod(p**e for p,e in zip(primes,es)) for es in product(range(3),repeat=len(primes)))
    pairs=[(a,b) for a,b in product(coeff,repeat=2) if dif%gcd(a,b)==0]
    models={}
    for a,b in pairs:
        if a==b:continue
        g=gcd(a,b)
        key=tuple(sorted((a//g,b//g)))
        models.setdefault(key,set()).add(dif//g)
    src=['default(parisizemax,800000000);','{','my(F,S);']
    for (A,B),rhs in sorted(models.items()):
        src.append(f'F=thueinit({A}*x^3-{B},1);')
        for h in sorted(rhs):src.append(f'print([{A},{B},{h},thue(F,{h})]);')
    src+=['}','quit']
    res=subprocess.run([gp,'-q','-f'],input='\n'.join(src)+'\n',text=True,capture_output=True,check=True)
    records=[ast.literal_eval(z) for z in res.stdout.splitlines() if z.startswith('[')]
    solutions={(A,B,h):uv for A,B,h,uv in records}
    assert sorted(solutions)==sorted((A,B,h) for (A,B),hs in models.items() for h in hs)
    ns=set()
    for a,b in pairs:
        if a==b:continue
        g=gcd(a,b);A,B=sorted((a//g,b//g))
        for u,v in solutions[A,B,dif//g]:
            if a>b:u,v=-v,-u
            assert a*u**3-b*v**3==dif
            if min(u,v)>0 and a*u**3+j>=r+2:ns.add(a*u**3+j)
    assert sorted(ns)==sorted(tests[r])
    for n,(q,expected) in tests[r].items():
        f=nmod_poly([comb(n,t) for t in range(r+1)],q)
        zs=f.factor()[1]
        assert all(e==1 for _,e in zs) and sorted(h.degree() for h,_ in zs)==expected
    print(r,len(pairs),'coefficient pairs;',len(records),'Thue equations; indices',sorted(ns))
    return dict(r=r,coefficient_pairs=len(pairs),equations=records,frobenius=tests[r])
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--gp',default='gp')
    p.add_argument('--write',action='store_true')
    a=p.parse_args()
    result=[classify(4,1,3,(2,3),a.gp),classify(5,2,3,(2,3,5),a.gp)]
    path=Path(__file__).with_name('low-degree-thue.json')
    if a.write:path.write_text(json.dumps(result,indent=1)+'\n')
    assert json.dumps(json.loads(path.read_text()),sort_keys=False)==json.dumps(result,sort_keys=False)
