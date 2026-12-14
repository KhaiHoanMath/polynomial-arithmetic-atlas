#!/usr/bin/env python3
"""Exact checks accompanying the all-degree proofs; samples are not proofs."""
import json, math
from pathlib import Path
import sympy as s
from sympy.combinatorics import Permutation, PermutationGroup
x,a,b,t=s.symbols('x a b t')
counts={}
def L(n,alpha,z):
 return s.expand(sum(s.prod(alpha+i for i in range(k+1,n+1))*(-z)**k/(s.factorial(k)*s.factorial(n-k)) for k in range(n+1)))
def P(n,alpha,beta,z):
 return s.expand(sum(s.rf(alpha+k+1,n-k)*s.rf(n+alpha+beta+1,k)/(s.factorial(n-k)*s.factorial(k))*((z-1)/2)**k for k in range(n+1)))
def colored(n,d,cyc,rot):
 sigma=list(range(n))
 for i,j in zip(cyc,cyc[1:]+cyc[:1]): sigma[i]=j
 return Permutation([sigma[i]*d+(h+rot.get(i,0))%d for i in range(n) for h in range(d)])
count=0
for n in range(6,13):
 for d in range(1,5):
  aa=colored(n,d,list(range(n)),{0:1});bb=colored(n,d,list(range(n-1)),{0:1})
  cc=colored(n,d,list(range(n-2)),{0:1});dd=colored(n,d,[n-3,n-2,n-1],{n-3:1});ee=colored(n,d,[0,1],{0:1})
  expected=d**n*math.factorial(n)
  assert PermutationGroup(aa,bb).order()==expected
  assert PermutationGroup(cc,dd,ee).order()==expected
  rho=colored(n,d,[],{n-1:1})
  assert PermutationGroup(colored(n,d,list(range(n)),{1:2}),colored(n,d,list(range(n-1)),{n-1:1}),rho).order()==expected
  count+=3
counts['full_wreath_generation_checks']=count
count=0
for n in (4,5):
 for d in range(1,7):
  expected=d**n*math.factorial(n)
  full=PermutationGroup(colored(n,d,list(range(n)),{0:1}),colored(n,d,list(range(n-1)),{0:1}))
  assert full.order()==expected;count+=1
  if n==4:
   second=PermutationGroup(colored(n,d,list(range(n)),{}),colored(n,d,list(range(n-1)),{}),colored(n,d,[],{0:1}))
   extra=PermutationGroup(colored(n,d,[0,1],{0:1}),colored(n,d,[0,1],{}))
  else:
   second=PermutationGroup(colored(n,d,[0,1,2],{0:1}),colored(n,d,[2,3],{2:1}),colored(n,d,[3,4],{}))
   extra=PermutationGroup(colored(n,d,[],{0:1}),colored(n,d,[0,1,2,3],{}))
  assert second.order()==expected;count+=1
  assert full.normal_closure(extra).order()==expected;count+=1
counts['jacobi_small_degree_generation_checks']=count
count=0
for n in range(1,13):
 for j in range(1,n+1):
  r=L(n-j,j,x)
  assert s.expand(L(n,-j,x)-(-x)**j*s.factorial(n-j)/s.factorial(n)*r)==0
  assert r.subs(x,0)!=0 and s.degree(s.gcd(r,s.diff(r,x)),x)==0
  count+=1
counts['laguerre_special_fibers']=count
count=0
for n in range(1,10):
 c=sum(s.binomial(n,k)*(-b)**(n-k)*s.prod(x-i for i in range(k)) for k in range(n+1))
 assert s.expand(s.factorial(n)*L(n,x-n,b)-c)==0
 assert s.expand(b*c.subs(x,x+1)+x*c.subs(x,x-1)-(x+b-n)*c)==0
 bess=sum(s.binomial(n,k)*s.rf(n+a-1,k)*(x/b)**k for k in range(n+1))
 assert s.cancel(bess-(-1)**n*s.factorial(n)*(x/b)**n*L(n,1-2*n-a,b/x))==0
 count+=3
counts['charlier_bessel_identities']=count
count=0
for n in range(4,13):
 for A in (s.Rational(7,3),s.Integer(2-2*n),s.Integer(-2*n-5),1+s.I):
  for k in range(n):
   f=s.Poly(sum(s.rf(-n,j)*s.rf(-k,j)*x**j/(s.rf(A,j)*s.factorial(j)) for j in range(k+1)),x)
   assert f.degree()==k and f.eval(0)==1 and s.degree(s.gcd(f,f.diff()),x)==0
   count+=1
counts['jacobi_simple_pole_fibers']=count
count=0
for n in (4,5):
 for alpha in (0,s.Rational(7,3),1-2*n,-2*n-5,1+s.I):
  for j in range(2,n+1):
   r=P(n-j,alpha,j,x)
   scalar=s.factorial(n-j)/s.factorial(n)*s.rf(alpha+n-j+1,j)
   assert scalar!=0
   assert s.expand(P(n,alpha,-j,x)-scalar*((x+1)/2)**j*r)==0
   f=s.Poly(r,x)
   assert f.degree()==n-j and f.eval(1)!=0 and f.eval(-1)!=0
   assert s.degree(s.gcd(f,f.diff()),x)==0
   count+=1
counts['jacobi_endpoint_fibers']=count
jacdisc=s.factor(s.discriminant(P(3,0,b,1-2*x),x))
assert s.expand(jacdisc-s.Rational(3,2)*(b+2)*(b+3)**2*(b+4)**2*(b+5))==0
jacR=-2+9/(2*t*t-3)
assert s.cancel(s.Rational(3,2)*(jacR+2)*(jacR+5)-(9*t/(2*t*t-3))**2)==0
counts['jacobi_cubic_discriminant_and_counterexample']=2
count=0
for n in range(1,9):
 for j in range(1,n+1):
  rhs=s.factorial(n-j)/s.factorial(n)*s.rf(b+n-j+1,j)*((x-1)/2)**j*P(n-j,j,b,x)
  assert s.cancel(P(n,-j,b,x)-rhs)==0
  count+=1
counts['singular_jacobi_scalar_identities']=count
disc=s.factor(s.discriminant(L(5,a,x),x))
assert s.simplify(disc*497664000-(a+2)*(a+3)**2*(a+4)**3*(a+5)**4)==0
R=-2+30/(t*t-15)
assert s.cancel(15*(R+2)*(R+4)-(30*t/(t*t-15))**2)==0
counts['degree_five_discriminant_and_counterexample']=2
counts['status']='all exact checks passed'
Path(__file__).with_name('colored_cycle_checks.json').write_text(json.dumps(counts,indent=2)+'\n')
print(json.dumps(counts,indent=2))
