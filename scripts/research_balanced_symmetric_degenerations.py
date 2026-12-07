#!/usr/bin/env python3
"""Exact corroboration of the uniform balanced symmetric-family proof.

Requires SymPy. No network or floating-point arithmetic. The theorem is proved
symbolically for all m in the adjacent second-continuation HTML; these finite
checks independently audit its key coefficient identities.
"""
import sympy as S,itertools,math
from fractions import Fraction as F
from pathlib import Path
x,y,z,t,Z,aa,eps,h,w=S.symbols('X y z t Z alpha epsilon h w')
vs=(x,y,z)
def parts(n,ma,r=3):
 if not r:
  if not n:yield ()
  return
 for a in range(min(ma,n),-1,-1):
  for p in parts(n-a,a,r-1):yield (a,)+p

def Baction(lam):
 out={lam:0}
 for p in set(itertools.permutations(lam)):
  for i in range(3):
   for j in range(i+1,3):
    a,b=p[i],p[j]
    if a<b:continue
    if a==b:
     if p==lam:out[lam]+=a
     continue
    for k in range(a-b+1):
     q=list(p);q[i]=a-k;q[j]=b+k;q=tuple(q)
     if q[0]>=q[1]>=q[2]:out[q]=out.get(q,0)+(a if k in(0,a-b)else a-b)
 return out

def jackseries(m,K):
 lam=(2*m,m,0);ps=[p for p in parts(3*m,2*m)if p[0]+p[1]<=3*m]
 evB=lambda p:2*p[0]+p[1];evA=lambda p:sum(a*(a-1)for a in p)
 pending={};out={}
 for p in ps:
  if p==lam:cs=[F(1)]+[F(0)]*K
  else:
   b=evB(lam)-evB(p);a=F(evA(lam)-evA(p),2);assert b>0
   rhs=pending.get(p,[F(0)]*(K+1));cs=[]
   for k in range(K+1):cs.append((rhs[k]-(a*cs[k-1]if k else 0))/b)
  out[p]=cs
  for q,v in Baction(p).items():
   if q==p:continue
   if q not in pending:pending[q]=[F(0)]*(K+1)
   for k in range(K+1):pending[q][k]+=v*cs[k]
 return out

def symmon(lam):return sum(S.prod(v**e for v,e in zip(vs,p))for p in set(itertools.permutations(lam)))

om=S.symbols('omega')
def red(f):return S.rem(S.Poly(S.expand(f),om),S.Poly(om*om+om+1,om)).as_expr()

for m in range(1,5):
 cs=jackseries(m,m);polys=[S.expand(sum(S.Rational(c[k].numerator,c[k].denominator)*symmon(p)for p,c in cs.items()))for k in range(m+1)]
 e1=x+y+z;e2=x*y+x*z+y*z
 assert S.expand(polys[0]-e1**m*e2**m)==0
 # Exact epsilon coefficient at two independent integer h,w pairs.
 for hh,ww in[(1,2),(2,3)]:
  got=0
  for k,p in enumerate(polys):
   need=2*m-2*k
   q=S.Poly(p,x,y,z)
   val=0
   for (ax,ay,az),c in q.terms():
    for j in range(max(0,need-ay),min(ax,need)+1):
     ell=need-j
     val+=c*S.binomial(ax,j)*S.binomial(ay,ell)*om**(2*(ax-j)+(ay-ell))*ww**j*hh**ell
   got+=val
  got=red(got)
  U=ww+hh;V=-om**2*ww-om*hh
  expect=red((-S.Rational(3,2))**m*S.factorial(m)*S.laguerre(m,S.Rational(2,3)*U*V))
  assert red(got-expect)==0,(m,hh,ww,got,expect)
 # Verify the predicted first 1/alpha coefficient directly from B action.
 if m>=2:
  lam=(2*m,m,0);act=Baction(lam);ev=lambda p:sum(a*(a-1)for a in p)
  actual=0
  for p,b in act.items():
   if p==lam:continue
   actual+=S.Rational(2*b,ev(lam)-ev(p))*S.Poly(symmon(p).subs(z,1),x).nth(2*m-1)
  expect=S.Rational(m,m-1)*(y**(m+1)+1)+S.Rational(2*m,2*m-1)*(y**m+y)
  assert S.expand(actual-expect)==0,(m,actual,expect)
 print('Jack degeneration checks m=',m,'PASS',flush=True)

# Hall-Littlewood folding identity, independent six-term symmetrization.
for m in range(1,7):
 lam=(2*m,m,0);V=S.prod(vs[i]-vs[j]for i in range(3)for j in range(i+1,3));num=0
 for p in itertools.permutations(range(3)):
  inv=sum(p[i]>p[j]for i in range(3)for j in range(i+1,3))
  num+=(-1)**inv*S.prod(vs[p[i]]**lam[i]for i in range(3))*S.prod(vs[p[i]]-t*vs[p[j]]for i in range(3)for j in range(i+1,3))
 f=S.cancel(num/V)
 def L(n):return y**n+z**n+(1-t)*sum(y**(n-i)*z**i for i in range(1,n))
 c=y*z;s=y+z;ss=[S.Integer(2),Z]
 for j in range(2,m+2):ss.append(S.expand(Z*ss[-1]-c*ss[-2]))
 b=ss[m+1]-t*s*ss[m]+t*t*c*ss[m-1]
 q=L(m)*S.cancel((b-b.subs(Z,s))/(Z-s))+t*L(2*m)
 assert S.cancel(f-x**m*q.subs(Z,x+c/x))==0,m
 print('Hall folding identity m=',m,'PASS',flush=True)

# Odd-reduced-first-part theorem: all first-order transfer identities through 10.
# This includes the repeated-part cases b=1 and a-b=2 explicitly.
for a in range(3,11):
 for b in range(1,a-1):
  lam=(a,b,0);act=Baction(lam);ev=lambda p:sum(j*(j-1)for j in p)
  actual=0
  for p,c in act.items():
   if p==lam:continue
   actual+=S.Rational(2*c,ev(lam)-ev(p))*S.Poly(symmon(p).subs(z,1),x).nth(a-1)
  n=a-b
  expect=S.Rational(n,n-1)*(y**(b+1)+1)+S.Rational(a,a-1)*(y**b+y)
  assert S.expand(actual-expect)==0,(a,b,actual,expect)
print('Jack first-order transfer formula, including b=1 and a-b=2, PASS')
