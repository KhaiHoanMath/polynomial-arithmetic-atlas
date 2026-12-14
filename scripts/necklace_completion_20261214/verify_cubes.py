"""Independent standard-library replay of all 53 noncube witnesses."""
from pathlib import Path
import json,math
from common import collision_pairs
ROOT=Path(__file__).resolve().parent

def prime(n):
 return n>=2 and all(n%d for d in range(2,math.isqrt(n)+1))
def P(q,p,a,l):
 return (pow(a,2*p*q,l)-pow(a,p*q,l)-pow(a,2*p,l)-pow(a,2*q,l)+pow(a,p,l)+pow(a,q,l)+a*a-a)%l
def derivative(q,p,a,l):
 return (2*p*q*pow(a,2*p*q-1,l)-p*q*pow(a,p*q-1,l)-2*p*pow(a,2*p-1,l)-2*q*pow(a,2*q-1,l)+p*pow(a,p-1,l)+q*pow(a,q-1,l)+2*a-1)%l
pairs=[(q,p) for p,q in collision_pairs()]
assert len(pairs)==53
a=json.loads((ROOT/'certificates/cubes.json').read_text())['certificates']
assert [(r['q'],r['p']) for r in a]==[tuple(p) for p in pairs]
for r in a:
 q,p,l,z=(r[k] for k in ['q','p','ell','a'])
 assert prime(q) and prime(p) and 5<=q<p and prime(l) and l%3==1
 assert 0<z<l and P(q,p,z,l)==0
 assert derivative(q,p,z,l)==r['derivative_mod_ell']!=0
 assert z*r['inverse']%l==1
 assert P(q,p,r['inverse'],l)==r['value_at_inverse']!=0
 assert pow(z,(l-1)//3,l)==r['cube_test']!=1
print(json.dumps({'certificates':len(a),'maximum_prime':max(r['ell'] for r in a),'all_sparse_residue_checks_passed':True}))
