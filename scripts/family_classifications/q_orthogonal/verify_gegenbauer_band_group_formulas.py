"""Focused exact diagnostics for joint groups and all linear boundaries."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations,product
from math import gcd
import json
H=Path(__file__).resolve().parent

def jacobi(a,n):
 assert n>0 and n%2
 a%=n;ans=1
 while a:
  while a%2==0:
   a//=2
   if n%8 in (3,5):ans=-ans
  a,n=n,a
  if a%4==n%4==3:ans=-ans
  a%=n
 return ans if n==1 else 0

def fd(q):
 q=Q(q);z=q.numerator*q.denominator;sf=1;p=2
 while p*p<=z:
  k=0
  while z%p==0:z//=p;k+=1
  if k%2:sf*=p
  p+=1
 if z>1:sf*=z
 return sf if sf%4==1 else 4*sf

def U(e):return [h for h in range(1,e) if gcd(h,e)==1]
def compose(a,b):return bytes(a[b[i]] for i in range(len(a)))
def checkgroup(G,N):
 assert len(G)==N and bytes(range(len(next(iter(G))))) in G
 sample=sorted(G)[::max(1,len(G)//24)][:24]
 for a in sample:
  inv=[0]*len(a)
  for i,z in enumerate(a):inv[z]=i
  assert bytes(inv) in G
  for b in sample:assert compose(a,b) in G

def orbits(G):
 n=len(next(iter(G)));seen=set();out=[]
 for i in range(n):
  if i not in seen:
   orb={g[i] for g in G};seen|=orb;out.append(len(orb))
 return sorted(out)

linear=[]
for r in range(1,14):
 for n in (2,3):
  w=Q(1,2*r+3) if n==2 else Q(3,2*r+5)
  special={(3,2):(Q(1,3),2),(11,2):(Q(1,5),2),(11,3):(Q(1,3),2),(12,2):(Q(1,3),3)}
  q,a=special.get((r,n),(w,1));assert q**a==w
  for d in range(1,25):
   e=2*d;g=gcd(e,a);E=e//g;D=fd(q);eps=2 if E%2==0 and e%D==0 else 1
   G=set()
   for h,k in product(U(e),range(E)):
    if eps==2 and (-1)**k!=jacobi(D,h):continue
    G.add(bytes((h*j+a*k)%e for j in range(e)))
   assert len(G)==E*len(U(e))//eps
   expected=[e] if g==1 else ([d,d] if a==2 else [E,2*E])
   assert orbits(G)==sorted(expected),(r,n,d,orbits(G),expected)
   linear.append((r,n,d,len(G)))

split=[]
for d in range(1,11):
 e=2*d;G=set()
 for h,u,v in product(U(e),range(e),range(d)):
  if e%5==0 and (-1)**u!=jacobi(5,h):continue
  if d%2==0 and e%12==0 and (-1)**v!=jacobi(12,h):continue
  G.add(bytes([(h*j+u)%e for j in range(e)]+[e+(h*j+u+2*v)%e for j in range(e)]))
 order=e*d*len(U(e))//2**(int(e%5==0)+int(e%12==0))
 checkgroup(G,order);assert orbits(G)==[e,e]
 split.append({'d':d,'order':order})

joint=[]
for e in (2,4,6,10):
 G=set();sigmas=list(permutations(range(3)))
 for h,t,uu in product(U(e),range(e),product(range(e),repeat=3)):
  if e%69==0 and (-1)**sum(uu)!=jacobi(69,h):continue
  if e%5==0 and (-1)**t!=jacobi(5,h):continue
  for sigma in sigmas:
   inv=sum(sigma[i]>sigma[j] for i in range(3) for j in range(i+1,3))
   if (-1)**inv!=(-1)**t:continue
   action=[(h*j+t)%e for j in range(e)]
   action += [(sigma[i]+1)*e+(h*j+uu[i])%e for i in range(3) for j in range(e)]
   G.add(bytes(action))
 order=3*e**4*len(U(e))//2**(int(e%69==0)+int(e%5==0))
 checkgroup(G,order);assert orbits(G)==[e,3*e]
 joint.append({'e':e,'order':order})

a,b,c=Q(-17,15),Q(1,3),Q(-1,69)
disc=a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
assert disc==Q(16384,5356125) and fd(disc)==5
R={'status':'passed','linear_boundary_cases':len(linear),'split_quadratic_cases':split,
   'rational_times_cubic_cases':joint,'cubic_discriminant':str(disc),
   'role':'Exact formula diagnostics; the uniform proofs establish the theorem.'}
(H/'gegenbauer_band_group_diagnostics.json').write_text(json.dumps(R,indent=2)+'\n')
print(json.dumps(R,indent=2))
