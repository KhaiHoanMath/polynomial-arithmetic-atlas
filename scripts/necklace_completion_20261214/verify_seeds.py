#!/usr/bin/env python3
"""Replay finite seed certificates without repeating factor discovery.
Generation used nmod_poly.factor. Replay uses fmpz_mod_poly.is_irreducible.

The 35 records contain all 447 factor coefficient lists at 64 retained primes.
The strict degree bound 8e>pq is established in the companion proof.
Run from any directory; the data are resolved relative to this script.
"""
from pathlib import Path
from flint import fmpz_poly,fmpz_mod_poly_ctx
from concurrent.futures import ProcessPoolExecutor,as_completed
from time import monotonic
from itertools import combinations
import argparse,gzip,json,sys
HERE=Path(__file__).resolve().parent
ROOT=HERE/"certificates/seeds"

def isprime(n):
 if n<2:return False
 d=2
 while d*d<=n:
  if n%d==0:return False
  d+=1
 return True

def polynomial(q,p):
 c=[0]*(2*p*q)
 for e,a in [(2*p*q,1),(p*q,-1),(2*p,-1),(2*q,-1),(p,1),(q,1),(2,1),(1,-1)]:c[e-1]=a
 return fmpz_poly(c)

def admissible(D,q,p):
 m=p*q//8+1
 return ((((1<<(D-m+1))-1)^((1<<m)-1))|1|(1<<D)),m

def replay(path):
 t=monotonic();record=json.loads(gzip.decompress(path.read_bytes()));q,p=record['q'],record['p']
 assert isprime(q) and isprime(p) and 5<=q<67 and q<p<=4*q
 A=sorted([1,2,q,2*q,p,2*p,p*q,2*p*q]);ds=[b-a for a,b in combinations(A,2)]
 assert len(set(ds))<28
 F=polynomial(q,p);C=fmpz_poly(record['reciprocal_gcd_coefficients'])
 assert C==F.gcd(fmpz_poly(list(F)[::-1]))
 R,rem=divmod(F,C);assert not rem
 D=R.degree();assert D==record['degree'] and D%2==1 and int(R[0])==1 and int(R.leading_coefficient())==1
 possible,minimum=admissible(D,q,p);nfactors=0
 for c in record['modular_certificates']:
  ell=c['prime'];assert isprime(ell);ctx=fmpz_mod_poly_ctx(ell);prod=ctx.one();bits=1
  degrees=[]
  for coeffs,e in c['factors']:
   h=ctx(coeffs);assert e>=1 and h.degree()>=1 and int(h[h.degree()])==1
   assert h.is_irreducible(),(q,p,ell,h.degree())
   prod*=h**e;nfactors+=1;degrees.append([h.degree(),e])
   for _ in range(e):bits|=bits<<h.degree()
  assert degrees==c['factor_degrees']
  assert prod==ctx(list(R)),(q,p,ell,'product')
  possible&=bits
 assert possible==1+(1<<D),(q,p,'remaining degrees')
 return {'q':q,'p':p,'degree':D,'prime_certificates':[c['prime'] for c in record['modular_certificates']], 'factors_checked':nfactors,'minimum_factor_degree':minimum,'verified':True,'seconds':monotonic()-t}

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--workers',type=int,default=2)
 parser.add_argument('--check-layout',action='store_true',help='check scope and degree intersections without repeating irreducibility tests')
 args=parser.parse_args()
 assert args.workers>=1
 files=sorted(ROOT.glob('collision_irreducibility_*.json.gz'))
 expected=set()
 for q in range(5,67):
  if not isprime(q):continue
  for p in range(q+1,4*q+1):
   if not isprime(p):continue
   A=sorted([1,2,q,2*q,p,2*p,p*q,2*p*q]);ds=[b-a for a,b in combinations(A,2)]
   if len(set(ds))<28:expected.add((q,p))
 seen={tuple(json.loads(gzip.decompress(f.read_bytes()))[k] for k in ['q','p']) for f in files}
 assert seen==expected,{'missing':sorted(expected-seen),'extra':sorted(seen-expected)}
 assert len(files)==len(seen)==35
 if args.check_layout:
  prime_count=factor_count=0
  for path in files:
   r=json.loads(gzip.decompress(path.read_bytes()))
   possible,minimum=admissible(r['degree'],r['q'],r['p'])
   assert r['factor_degree_bound']['minimum']==minimum
   for c in r['modular_certificates']:
    assert isprime(c['prime'])
    degrees=[[len(coeffs)-1,e] for coeffs,e in c['factors']]
    assert degrees==c['factor_degrees']
    assert sum(d*e for d,e in degrees)==r['degree']
    bits=1
    for d,e in degrees:
     for _ in range(e):bits|=bits<<d
    possible&=bits
    prime_count+=1;factor_count+=len(degrees)
   assert possible==1+(1<<r['degree'])
  assert prime_count==64 and factor_count==447
  print(json.dumps({'seed_count':35,'modular_certificates':64,'stored_irreducible_factors':447,'scope_and_degree_intersections_checked':True,'full_irreducibility_replay':False}))
  sys.exit(0)
 records=[]
 with ProcessPoolExecutor(max_workers=args.workers) as pool:
  for fut in as_completed([pool.submit(replay,f) for f in files]):
   r=fut.result();records.append(r);print(json.dumps(r),flush=True)
 (HERE/'seed-report.json').write_text(json.dumps({'complete':True,'seed_count':len(records),'records':sorted(records,key=lambda r:(r['q'],r['p']))},indent=2))
