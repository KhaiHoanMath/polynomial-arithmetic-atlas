#!/usr/bin/env python3
"""Stdlib exact certificates for the nine endpoint Hahn group theorem."""
from fractions import Fraction as F
from math import comb, factorial, prod, isqrt
import json
from pathlib import Path

def trim(a):
 a=list(a)
 while len(a)>1 and not a[-1]: a.pop()
 return a

def add(a,b):
 c=[0]*max(len(a),len(b))
 for i,v in enumerate(a): c[i]+=v
 for i,v in enumerate(b): c[i]+=v
 return trim(c)

def mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,u in enumerate(a):
  for j,v in enumerate(b): c[i+j]+=u*v
 return trim(c)

def power(a,n):
 z=[1]
 for _ in range(n): z=mul(z,a)
 return z

def scale(a,c): return trim([c*v for v in a])

def evaluate(a,t):
 z=0
 for v in reversed(a): z=z*t+v
 return z

def monic_hahn(n,alpha,beta):
 S=alpha+beta
 pref=F(prod(range(alpha+1,alpha+n+1)),prod(range(n+S+1,2*n+S+1)))
 ans=[[F(0)] for _ in range(n+1)]; fall=[F(1)]
 for k in range(n+1):
  q=[F(1)]
  for i in range(k,n): q=mul(q,[F(i),F(-1)])
  c=pref*comb(n,k)*F(prod(range(n+S+1,n+S+k+1)),prod(range(alpha+1,alpha+k+1)))
  for i,v in enumerate(fall): ans[i]=add(ans[i],scale(q,c*v))
  fall=mul(fall,[F(-k),F(1)])
 assert ans[-1]==[F(1)]
 return ans

def discriminant_monic(H):
 if len(H)==3:
  c,b,_=H
  return add(mul(b,b),scale(c,-4))
 assert len(H)==4
 c,b,a,_=H
 terms=[mul(power(a,2),power(b,2)),scale(power(b,3),-4),scale(mul(power(a,3),c),-4),scale(power(c,2),-27),scale(mul(mul(a,b),c),18)]
 ans=[0]
 for term in terms: ans=add(ans,term)
 return ans

def mod_rem(a,b,p):
 a=trim([int(v)%p for v in a]); b=trim([int(v)%p for v in b]); assert b!=[0]
 inv=pow(b[-1],-1,p)
 while len(a)>=len(b) and a!=[0]:
  s=len(a)-len(b); c=a[-1]*inv%p
  for j,v in enumerate(b): a[j+s]=(a[j+s]-c*v)%p
  a=trim(a)
 return a

def mod_gcd(a,b,p):
 while b!=[0]: a,b=b,mod_rem(a,b,p)
 return [(v*pow(a[-1],-1,p))%p for v in a]

def prime(p): return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def badd(*polys):
 ans={}
 for P in polys:
  for ij,c in P.items(): ans[ij]=ans.get(ij,0)+c
 return {ij:c for ij,c in ans.items() if c}

def bscale(P,c): return {ij:c*v for ij,v in P.items() if c*v}

def bmul(*polys):
 ans={(0,0):1}
 for P in polys:
  nxt={}
  for (i,j),a in ans.items():
   for (k,l),b in P.items(): nxt[i+k,j+l]=nxt.get((i+k,j+l),0)+a*b
  ans={ij:c for ij,c in nxt.items() if c}
 return ans

def bpower(P,e): return bmul(*([P]*e))

def verify_uniform_tail_identity():
 n={(1,0):1}; t={(0,1):1}; one={(0,0):1}; n2=bpower(n,2)
 lhs=badd(bmul(bpower(badd(n,bscale(t,-2)),4),badd(n2,bscale(t,-1))),bscale(bmul(t,bpower(badd(n,bscale(one,-1)),2),bpower(badd(n2,bscale(bmul(badd(n,one),t),-1)),2)),-4))
 rhs=bscale(bmul(bpower(badd(n2,bscale(t,-2)),2),badd(bscale(bmul(t,bpower(badd(n,bscale(t,-1)),2)),4),bscale(n2,-1),t)),-1)
 assert lhs==rhs
 return {'identity':'equation (15), coefficientwise in Z[n,t]','nonzero_monomials':len(lhs),'verdict':'PASS'}

def zero_fiber_mod(n,a,p):
 assert p>2*n+a and prime(p)
 ans=[0]; fall=[1]
 for k in range(1,n+1):
  fall=mul(fall,[-(k-1),1])
  c=(comb(n,k)*prod(range(n+a+1,n+a+k+1))*pow(factorial(k)*factorial(k-1),-1,p))%p
  ans=[v%p for v in add(ans,scale(fall,c))]
 ans=trim(ans)
 assert len(ans)==n+1 and ans[0]==0 and ans[1]!=0
 return ans

def main():
 record={'method':'exact rational and bivariate identities; standard library only'}
 record['uniform_second_fiber_identity']=verify_uniform_tail_identity()
 D2=discriminant_monic(monic_hahn(2,6,0)); assert D2==[F(81,225),F(128,225),F(16,225)]
 D3=discriminant_monic(monic_hahn(3,4,0)); assert D3==[F(v,40000) for v in [-13824,4032,-4620,8820,5145,882,49]]
 assert evaluate(D2,-4)==F(-7,9) and evaluate(D2,1)==1
 assert evaluate(D3,0)==F(-216,625) and evaluate(D3,2)==4
 assert discriminant_monic(monic_hahn(2,0,6))==D2
 assert discriminant_monic(monic_hahn(3,0,4))==D3
 assert all((120*z**3-252*z*z+168*z-35)%13 for z in range(13))
 record['exceptional_degrees']={'j6_n2_discriminant':[str(v) for v in D2],'j4_n3_discriminant':[str(v) for v in D3],'sign_change_checks':'PASS','reflection_checks':'PASS','j4_n3_jacobi_limit_irreducible_mod_13':'PASS'}
 cases=[]
 for a in range(1,10):
  for n in range(2,(a*a-a)//2+1):
   if n*n%(a+2*n)==0:
    tail=n-1-F(n*n,a+2*n); assert tail.denominator==1 and 0<=tail<=n-2
    cases.append((a,n))
 assert cases==[(3,3),(5,10),(6,6),(7,21),(8,4),(9,9),(9,36)]
 record['supplementary_complete_collision_list']=[list(c) for c in cases]; witnesses=[]
 for a,n in cases:
  for p in range(max(101,2*n+a+1),1000):
   if not prime(p): continue
   P=zero_fiber_mod(n,a,p); derivative=[i*P[i]%p for i in range(1,len(P))]
   if mod_gcd(P,trim(derivative),p)==[1]:
    witnesses.append({'j':a,'n':n,'cutoff':0,'prime':p,'polynomial_coefficients_mod_p':P,'gcd_with_derivative':[1]}); break
  else: raise AssertionError(('no certificate',a,n))
 record['supplementary_squarefree_fiber_witnesses']=witnesses; record['verdict']='PASS'
 Path(__file__).with_name('arithmetic_endpoint_hahn_verification.json').write_text(json.dumps(record,indent=2)+'\n')
 print(json.dumps({'verdict':'PASS','uniform_second_fiber_identity':'PASS','exceptional_degrees':2,'supplementary_complete_collision_list':cases,'supplementary_squarefree_fiber_witnesses':len(witnesses),'primes':[w['prime'] for w in witnesses]},indent=2))

if __name__=='__main__': main()
