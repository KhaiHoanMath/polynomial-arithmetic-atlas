"""Verify irreducibility and Frobenius witnesses for radial Zernike polynomials.
Usage: python zernike_check.py make data.csv   OR   python zernike_check.py verify data.csv
Python 3.11+ and python-flint. Fixed finite rectangle 1 <= k <= 12, 0 <= a <= 150.
"""
import csv, sys
from math import comb, gcd, isqrt, lcm
from functools import cache
from flint import nmod_poly, fmpz_poly
def prime(n): return n>1 and all(n%p for p in range(2,isqrt(n)+1))
primes=[p for p in range(3,2020,2) if prime(p)]
def qpoly(k,a):
 c=[(-1)**(k+j)*comb(k+a,k-j)*comb(k+a+j,j) for j in range(k+1)]
 g=gcd(*c)
 return fmpz_poly([b//g for b in c])
def factors(F,p):
 assert prime(p) and p>2
 f=nmod_poly([int(b)%p for b in F],p)
 if f.degree()!=F.degree() or f[0]==0: return []
 fs=f.factor()[1]
 return [h for h,e in fs] if all(e==1 for h,e in fs) else []
def indicators(F,p):
 k=F.degree()
 hs=factors(F,p)
 if not hs:return (False,)*4
 ds=[h.degree() for h in hs]
 M=lcm(*ds)
 w=sum(d for h,d in zip(hs,ds) if M//d%2 and pow(int(h[0])*(-1)**d,(p-1)//2,p)==p-1)
 return (ds==[k],k-1 in ds,ds.count(2)==1 and all(d==2 or d%2 for d in ds),w%2==1 and (w<k or k==1))
def exact_shape(F):
 return '.'.join(map(str,sorted(h.degree() for h,e in F.factor()[1] for i in range(e))))
def produce(k,a):
 F=qpoly(k,a);shape=exact_shape(F)
 w=[0]*4
 if shape==str(k):
  for p in primes:
   for i,ok in enumerate(indicators(F,p)):
    if not w[i] and ok:w[i]=p
   if w[0] and (k<=2 or w[1] and w[2]) and w[3]:break
 full=w[0] and (k<=2 or w[1] and w[2]) and w[3]
 return [k,a,shape,'full' if full else 'undetermined' if shape==str(k) else 'reducible',*w]
def verify(filename):
 with open(filename) as f: data=list(csv.reader(f))[1:]
 assert [(int(r[0]),int(r[1])) for r in data]==[(k,a) for k in range(1,13) for a in range(151)]
 from collections import Counter
 report=Counter()
 for k,a,shape,status,*w in data:
  k,a=int(k),int(a);F=qpoly(k,a);assert shape==exact_shape(F)
  w=list(map(int,w))
  for i,p in enumerate(w):
   if p:assert indicators(F,p)[i]
  if status=='full':assert shape==str(k) and w[0] and (k<=2 or w[1] and w[2]) and w[3]
  elif status=='reducible':assert shape!=str(k)
  else:assert status=='undetermined' and shape==str(k)
  report[status]+=1
 print(len(data),'cases',dict(report))
if __name__=='__main__':
 mode,filename=sys.argv[1:]
 if mode=='make':
  with open(filename,'w') as f:
   w=csv.writer(f,lineterminator='\n');w.writerow(['k','a','folded_factor_degrees','signed_group_status','prime_irreducible','prime_k_minus_one','prime_transposition','prime_flip'])
   for k in range(1,13):
    for a in range(151):w.writerow(produce(k,a))
 elif mode=='verify':verify(filename)
 else:raise SystemExit('Specify make or verify')
