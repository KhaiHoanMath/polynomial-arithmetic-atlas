from flint import fmpz_poly
from sympy import factorint, primerange, divisors, symbols, discriminant, expand
from math import prod,gcd,isqrt,lcm
from pathlib import Path
import runpy
Z,T,X=symbols('Z T X')
f=T**3-T**2+7*T+1-Z
D=-27*Z**2+176*Z-1472
assert discriminant(f,T)==D
from sympy import Rational as R
assert expand(f.subs(T,X+R(1,3)))==X**3+R(20,3)*X+R(88,27)-Z
assert expand((Z/2-R(44,27))**2+3*D/18**2)==(-R(20,9))**3
def periods(limit=2500):
 x,y=2,176
 R={};fail=[]
 for n in range(1,limit+1):
  V=(-1)**n*(27**n+1472**n-y)
  x,y=y,176*y-39744*x
  V,rem=divmod(V,prod(R[d] for d in divisors(n) if d<n))
  assert rem==0
  if n<=300:
   assert V==fmpz_poly.cyclotomic(n).resultant(fmpz_poly([-1472,176,-27]))
  R[n]=V
  if n==1:continue
  W=abs(V)
  while (d:=gcd(W,n))>1:W//=d
  if isqrt(W)**2==W:fail.append(n)
 print('Orders',limit-1,'failures',fail)
 assert not fail
def elliptic():
 E=runpy.run_path(str(Path(__file__).resolve().parents[1]/'examples/elliptic_images.py'))
 for c in [(0,-1,1,-10,-20),(0,0,1,-1,0),(1,1,1,-10,-10),(1,0,1,4,-6)]:
  a,b,c3,d,e=c;D=E['disc'](c); c4=(a*a+4*b)**2-24*(2*d+a*c3)
  assert gcd(D,c4)==1 and abs(D)>1
  S=sorted(factorint(abs(D)))
  N=prod(S);m=prod(8 if p==2 else p for p in S);M=lcm(N,m*m)
  B=(M//N)*prod(p+1 for p in S)//6
  results=E['compute'](N,c)
  assert B==results['bound']
  dim=len(S)+int(2 in S)
  g=[0]*(2**dim-1);n=0
  for q in primerange(2,B+1):
   if N%q==0:continue
   n+=1
   a_q=q-sum((y*y+(a*t+c3)*y-t*t*t-b*t*t-d*t-e)%q==0 for t in range(q) for y in range(q))
   assert E['trace'](c,q)==a_q
   v=E['vector'](q,S)
   for chi in range(1,1<<dim):
    if (chi&v).bit_count()%2:g[chi-1]=gcd(g[chi-1],a_q)
  assert min(g)>0
  assert results['depths']=={k:w for k,w in factorint(prod(g)).items() if k>37}
  print(N,m,M,B,'traces',n,'gcds',g)
 a,b=(E['groups'](p,1,0)for p in [41,43])
 assert a['division_order']*b['division_order']*2==4597723468800
 assert a['modular_order']*b['modular_order']==5473480320
 print('mixed level 1763 passed')
if __name__=='__main__':
 periods();elliptic()
