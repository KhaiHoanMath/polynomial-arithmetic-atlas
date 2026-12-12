"""Independent finite-field checks for the extra big q-Hermite block calculation."""
from functools import lru_cache
from math import gcd,lcm,prod
from itertools import product
from flint import nmod_poly
import sympy as sp
from time import monotonic

def shape(ell,d,sigma,v):
 pi=[d*sigma[i]+(j+v[i])%d for i in range(ell) for j in range(d)]
 seen=set()
 cycles=[]
 for i in range(ell*d):
  if i in seen:continue
  j=i;l=0
  while j not in seen:
   seen.add(j);l+=1;j=pi[j]
  assert j==i;cycles.append(l)
 return tuple(sorted(cycles))
@lru_cache(None)
def action(ell,d,h):
 dihedral={tuple((r+s*i)%ell for i in range(ell)) for r in range(ell) for s in [1,-1]}
 patterns=set()
 count=0
 for sigma in dihedral:
  if ell%2:
   for v in product(range(d),repeat=ell):
    if sum(v)%h:continue
    patterns.add(shape(ell,d,sigma,v));count+=1
  else:
   half=ell//2
   for w in product(range(d),repeat=half):
    v=w+tuple((w[j]+(sigma[j]>=half))%d for j in range(half))
    patterns.add(shape(ell,d,sigma,v));count+=1
 assert count==len(dihedral)*(d**ell//h if ell%2 else d**(ell//2))
 return patterns
def test():
 start=monotonic()
 total=0;tests=0;success=0
 for ell in range(1,11):
  for d in range(1,(5 if ell%2==0 or ell<=5 else 3)+1):
   q=lcm(ell,2*d)
   for b in range(1,5):
    h=gcd(d,b*ell)
    types=action(ell,d,h)
    tested=set();tested2=set()
    ps=[i*q+1 for i in range(1,501) if i*q>=80 and sp.isprime(i*q+1)][:5]
    for p in ps:
     X=nmod_poly([0,1],p)
     Y=X**d
     u,v=2+X*0,Y
     for j in range(1,ell):u,v=v,Y*v-u
     for t in range(1,min(p,100)):
      f=v-pow(t,b*ell,p)
      if f.gcd(f.derivative()).degree():continue
      s=tuple(sorted(g.degree() for g,e in f.factor()[1]))
      assert s in types,(ell,d,b,p,t,s,types)
      tested.add(s);tests+=1
    total+=1;success+=tested==types
  print(ell,total,tests,success,round(monotonic()-start,2),flush=True)
 print('covered actions, good-prime comparisons, all predicted patterns hit',total,tests,success)
if __name__=='__main__':test()
