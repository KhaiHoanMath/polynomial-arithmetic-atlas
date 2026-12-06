"""Replay the three degree-220 certificate lists, using different coefficient recurrences."""
from fractions import Fraction
from functools import cache
from pathlib import Path
from math import comb,gcd,isqrt,lcm
import csv
from flint import fmpz_poly,nmod_poly
base=Path(__file__).resolve().parent
Y=fmpz_poly([0,1])
@cache
def bern_coefficients(n):
 if n==0:return [Fraction(1)]
 a=[Fraction(0)]+[v*n/(j+1) for j,v in enumerate(bern_coefficients(n-1))]
 a[0]=-sum(a[j]/(j+1) for j in range(2,n+1,2))
 return a
def norlund_coefficients(n):
 deriv=fmpz_poly([n]);integrand=fmpz_poly([1])
 for i in range(1,n):deriv*=Y+n-2*i
 for i in range(n):integrand*=Y+n-1-2*i
 val=sum(Fraction(int(integrand[j]),j+1) for j in range(0,n+1,2))
 return [val]+[Fraction(int(deriv[j]),j+1) for j in range(n)]
def eulerian_coefficients(n):
 # Eulerian numbers by inclusion-exclusion. Homogenized Horner computes the rational change.
 a=[sum((-1)**j*comb(n+1,j)*(i+1-j)**n for j in range(i+2)) for i in range(n)]
 R=fmpz_poly([0]);den=fmpz_poly([1])
 for b in reversed(a):
  R=R*(Y-1)+den*b;den*=Y+1
 return [Fraction(int(R[i])) for i in range(n)]
def make(name,n):
 if name=='Bernoulli':a=bern_coefficients(n)
 elif name=='Norlund':a=norlund_coefficients(n)
 else:a=eulerian_coefficients(n)
 sign=(len(a)-1)%2
 assert all(v==0 for v in a[1-sign::2])
 a=a[sign::2];den=lcm(*(v.denominator for v in a));v=[int(b*den) for b in a]
 f=fmpz_poly([b//gcd(*v) for b in v])
 if name=='Bernoulli' and n%2:f,rem=divmod(f,Y-1);assert rem==0
 return f
def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def validate(filename):
 records=list(csv.DictReader((base/filename).open()))
 for row in records:
  name,n,m=row['family'],int(row['index']),int(row['folded_degree']);f=make(name,n)
  assert f.degree()==m
  if row['result']=='constant':assert m==0;continue
  if row['result']=='reducible':
   assert name=='Bernoulli' and n==11 and f in [(Y-5)*(3*Y**3-37*Y**2+225*Y-511),-(Y-5)*(3*Y**3-37*Y**2+225*Y-511)];continue
  assert row['result'] in ('even','full') and (row['result']=='even')==(name=='Norlund' and n%2 and isqrt(n)**2==n)
  for condition in ['prime_irreducible','prime_m_minus_one','prime_two_cycle','prime_odd_flip']:
   p=int(row[condition])
   if not p:assert m<3 and condition in ['prime_m_minus_one','prime_two_cycle'];continue
   assert prime(p)
   h=nmod_poly([int(c)%p for c in f],p)
   assert h.degree()==m and h[0]!=0
   hs=h.factor()[1];assert all(e==1 for v,e in hs)
   lengths=[v.degree() for v,e in hs]
   if condition=='prime_irreducible':assert lengths==[m]
   if condition=='prime_m_minus_one':assert m-1 in lengths
   if condition=='prime_two_cycle':assert lengths.count(2)==1 and all(d==2 or d%2 for d in lengths)
   if condition=='prime_odd_flip':
    M=lcm(*lengths)
    w=sum(d for (g,e),d in zip(hs,lengths) if M//d%2 and pow(int(g[0])*(-1)**d,(p-1)//2,p)==p-1)
    assert w==int(row['weight']) and w>0 and (w<m or m==1) and w%2==(row['result']=='full')
 print(filename,len(records),'passed')
if __name__=='__main__':
 for f in ['bernoulli-groups.csv','norlund-groups.csv','eulerian-groups.csv']:validate(f)
