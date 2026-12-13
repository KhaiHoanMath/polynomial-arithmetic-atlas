#!/usr/bin/env python3
"""Exact finite checks for the separate written all-index proofs."""
import itertools,json,math,warnings
from collections import Counter
from pathlib import Path
import sympy as S
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
X=S.Symbol('X'); ROOT=Path(__file__).resolve().parent
checks=Counter(); records=[]
def poly(v,q):return S.Poly(v,X,modulus=q)
def order(v,h):return 1 if h==1 else int(S.n_order(v%h,h))
def chi(a,q):return 0 if a%q==0 else (1 if pow(int(a)%q,(q-1)//2,q)==1 else -1)
def ppart(n,p):
 s=0
 while n%p==0:n//=p;s+=1
 return s,n
def seeds(q,n,limit=3):
 out=[]
 for cs in itertools.product(range(q),repeat=n):
  f=poly(X**n+sum(cs[i]*X**i for i in range(n)),q)
  if f.is_irreducible:
   out.append(f)
   if len(out)==limit:break
 return out
def ab(n,s,t,q):
 a0,b0=poly(1,q),poly(0,q);a1,b1=poly(X,q),poly(1,q)
 if n==0:return a0,b0
 h=poly(X**2-s*X+t,q);z=poly(2*X-s,q)
 for _ in range(1,n):a0,a1,b0,b1=a1,z*a1-h*a0,b1,z*b1-h*b0
 return a1,b1
def b_mod(n,s,t,f,q):
 def mul(pair,other):
  a,b=pair;c,d=other
  return (a*c-t*b*d).rem(f),(a*d+c*b-s*b*d).rem(f)
 ans=(poly(1,q),poly(0,q));base=(poly(X,q).rem(f),poly(1,q))
 while n:
  if n&1:ans=mul(ans,base)
  base=mul(base,base);n//=2
 return ans[1]
def zorder(f,s,t,q,eps):
 n=f.degree();e=abs((eps*q)**n-1)
 assert b_mod(e,s,t,f,q).is_zero
 for ell in S.factorint(e):
  ell=int(ell)
  while e%ell==0 and b_mod(e//ell,s,t,f,q).is_zero:e//=ell
 assert e>1 and order(eps*q,e)==n
 return e
def pull(f,a,b,q):
 n=f.degree();out=poly(0,q)
 for j in range(n+1):out+=int(f.nth(j))*a**j*b**(n-j)
 return out
def factor_data(f):
 _,fs=f.factor_list()
 return sorted((g.degree(),int(mult)) for g,mult in fs)
for q in [2,3,5,7]:
 d=next((a for a in range(1,q) if q>2 and chi(a,q)==-1),1)
 parameters=[(1,1,0),(-1,1,1)] if q==2 else [(1,1,0),(-1,0,-d)]
 for eps,s,t in parameters:
  branch=poly(X**2-s*X+t,q)
  for n in [1,2,3]:
   for f in seeds(q,n):
    if not S.gcd(f,branch).is_one:
     for N in [1,2,3,4,6]:
      a,b=ab(N,s,t,q);assert pull(f,a,b,q)==f**N
      checks['branch_identities']+=1
     continue
    e=zorder(f,s,t,q,eps);v=eps*q;u=v**n;Q=abs(u-1)
    for N in [1,2,3,4,5,6,8,9,12]:
     ps,M=ppart(N,q);multiplicity=q**ps
     hs=[int(h) for h in S.divisors(e*M) if h//math.gcd(int(h),M)==e]
     expected=[]
     for h in hs:
      degree=order(v,h);count=S.Rational(n*S.totient(h),S.totient(e)*degree)
      assert count.q==1
      expected.extend([(degree,multiplicity)]*int(count))
     a,b=ab(N,s,t,q);g=pull(f,a,b,q);actual=factor_data(g)
     assert actual==sorted(expected),(q,eps,n,str(f.as_expr()),N,e,actual,expected)
     criterion=(ps==0 and all(e%int(l)==0 for l in S.factorint(N)) and math.gcd(N,Q//e)==1 and (N%4!=0 or u%4==1))
     assert criterion==(len(actual)==1 and actual[0][1]==1)
     L=math.lcm(*(order(v,h) for h in hs))
     assert L==math.lcm(*(degree for degree,mult in actual))
     checks['redei_full_factorizations']+=1
     records.append({'q':q,'split':eps==1,'seed':str(f.as_expr()),'N':N,'e':e,'factors':actual,'splitting_degree':L})
def qtransform(f,q):return pull(f,poly(X**2+1,q),poly(X,q),q)
def odd_prediction(f,q,k):
 n=f.degree();t=2%q
 for j in range(k):
  if t is None:return False
  value=int(f.eval(t))*int(f.eval((-t)%q))*(-1 if j and n%2 else 1)
  if chi(value,q)!=-1:return False
  t=None if t==0 else (t+pow(t,-1,q))%q
 return True
for q in [2,3,5,7]:
 for n in [1,2,3]:
  for f in seeds(q,n,4):
   g=f
   for k in [1,2,3]:
    g=qtransform(g,q);fd=factor_data(g);actual=len(fd)==1 and fd[0][1]==1
    if q==2:
     pred=False if f.nth(0)==0 else bool(int(f.nth(1))%2 and (k==1 or int(f.nth(n-1))%2))
    else:pred=odd_prediction(f,q,k)
    assert pred==actual,(q,str(f.as_expr()),k,fd,pred)
    assert all(degree%n==0 and (degree//n)&((degree//n)-1)==0 for degree,mult in fd)
    assert math.lcm(*(degree for degree,mult in fd))==max(degree for degree,mult in fd)
    checks['q_tower_irreducibility_and_groups']+=1
a,b=poly(X,2),poly(1,2);binary=[]
for j in range(5):
 assert a.degree()==3**j and a.is_irreducible
 binary.append({'height':j,'degree':a.degree(),'polynomial':str(a.as_expr())})
 if j<4:a,b=a**3+a*b**2+b**3,a**2*b+a*b**2
 checks['binary_cubic_tower_members']+=1
g=poly(X**2+X+2,3);ternary=[]
for j in range(6):
 assert g.degree()==2**(j+1) and g.is_irreducible
 ternary.append({'height':j,'degree':g.degree()})
 if j<5:g=qtransform(g,3)
 checks['ternary_dyadic_tower_members']+=1
report={'status':'passed','checks':dict(checks),'total_examples':sum(checks.values()),'redei_examples':records,'binary_cubic_tower':binary,'ternary_dyadic_tower':ternary,'scope':'Exact finite checks support separate written unbounded proofs; no sampling extrapolation.'}
(ROOT/'redei_q_examples.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'passed','checks':dict(checks),'total_examples':sum(checks.values())}))
