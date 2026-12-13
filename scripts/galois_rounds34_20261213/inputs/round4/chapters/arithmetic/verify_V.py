#!/usr/bin/env python3
"""Exact identities, factorizations, action checks, and finite audits for V_all_powers.tex."""
import json,math,itertools
from pathlib import Path
import sympy as s
from sympy.combinatorics import Permutation,PermutationGroup
Y,X,Z,t=s.symbols('Y X Z t')
V=[s.Integer(1),Y-1];W=[s.Integer(1),Y+1];E=[s.Integer(1),Y]
for j in range(2,17):
 for a in (V,W,E):a.append(s.expand(Y*a[-1]-a[-2]))
records=[];irreducibility=[]
for n in range(1,17):
 f=s.expand(V[n]-2*V[n-1]);N=2*n+1
 assert s.Poly(f,Y).is_irreducible
 assert s.expand((-1)**n*f.subs(Y,-Y)-W[n]-2*W[n-1])==0
 F=Z**N-2*Z**(N-1)-2*Z+1
 assert s.expand(F-Z**n*(Z+1)*f.subs(Y,Z+1/Z))==0
 U=5*N-8;vv=2*(N-1)
 assert s.expand(Z*(Z-2)*s.diff(F,Z)-(N*Z-2*(N-1))*F-Z*(vv*(Z+1/Z)-U))==0
 c=(-1)**n*f.subs(Y,0);assert c=={0:-1,1:3,2:1,3:-3}[n%4]
 assert s.degree(s.gcd(s.Poly(f,Y,modulus=2),s.Poly(f,Y,modulus=2).diff()))==0
 if n>=2:
  assert s.Poly(f,Y).count_roots(-2,s.Rational(8,3))==n
  assert s.Poly(f,Y).count_roots(2,s.oo)==1
  if n>=3:assert s.Poly(f,Y).count_roots(-2,0)>=1
 if n<=8:
  for eps in (1,-1):
   for m in range(1,9):
    fm=s.Poly(s.expand(eps**n*f.subs(Y,eps*X**m)),X)
    expected=(n!=2 or eps==-1 or m%2==1)
    assert bool(fm.is_irreducible)==expected,(n,eps,m)
    if not expected:
     r=m//2;g1=X**(2*r)-X**r-1;g2=X**(2*r)+X**r-1
     assert s.expand(fm.as_expr()-g1*g2)==0
     assert s.Poly(g1,X).is_irreducible and s.Poly(g2,X).is_irreducible
    irreducibility.append([n,eps,m,expected])
 records.append({'n':n,'P':str(f),'norm':int(c),'disc':str(s.discriminant(f,Y))})
# Exact continued-fraction inequalities by positive coefficients.
a=[s.Integer(1),t]
for j in range(2,25):a.append(s.expand(t*a[-1]+a[-2]))
for j in range(2,25):
 num=s.expand(a[j-1]*a[2]-a[1]*a[j]);assert all(c>=0 for c in s.Poly(num,t).all_coeffs())
 num=s.expand(a[j]-t*a[j-1]);assert all(c>=0 for c in s.Poly(num,t).all_coeffs())
# Finite check of the explicit lattice construction, not used as proof.
lattice=0
for ell in s.primerange(5,1000):
 for r in range(2,ell):
  if r>=(ell+1)//2:k,t0=1,ell-r
  else:k=ell//r;t0=ell-r*k
  assert 0<k<ell and 0<t0<ell and (r*k+t0)%ell==0 and k+t0<=(ell+1)//2
  lattice+=1
# Independently compute every degree-at-most-six irreducible sample.
small=[]
for n in range(1,7):
 f=V[n]-2*V[n-1]
 for eps in (1,-1):
  for m in range(1,6//n+1):
   if n==2 and eps==1 and m%2==0:continue
   fm=s.Poly(s.expand(eps**n*f.subs(Y,eps*X**m)),X)
   if fm.degree()==1:order=1
   else:
    G,_=s.polys.numberfields.galois_group(fm.as_expr(),X);order=int(G.order())
   if n==1:
    kap=2 if (eps==1 and m%12==0) or(eps==-1 and m%6==0) else 1
    pred=m*int(s.totient(m))//kap
   elif n==2:
    if eps==1:pred=2*m*int(s.totient(m))//(math.gcd(m,2)*(2 if m%5==0 else 1))
    else:pred=2*m*int(s.totient(m))//((2 if m%4==0 else 1)*(2 if m%5==0 else 1))
   elif n==3:
    kap=2 if(eps==1 and m%6==0) or(eps==-1 and m%12==0) else 1
    pred=3*m**3*int(s.totient(m))//((3 if m%9==0 else 1)*kap)
   else:pred=math.factorial(n)
   assert order==pred,(n,eps,m,order,pred)
   small.append({'n':n,'epsilon':eps,'m':m,'order':order})
# Exact permutation groups for all low-index boundary formulas, both signs.
actions=[]
for m in range(1,25):
 units=lambda N: [u for u in range(N) if math.gcd(u,N)==1]
 h=2 if m%5==0 else 1;g=math.gcd(m,2)
 pp=[]
 for e,u0,t0 in itertools.product((0,1),units(m),range(m)):
  if(t0-e)%g or(m%5==0 and (-1)**e!=s.kronecker_symbol(5,u0)):continue
  p=[]
  for a0,j in itertools.product((0,1),range(m)):
   p.append((a0^e)*m+(u0*j+(1 if a0==0 else -1)*t0)%m)
  pp.append(tuple(p))
 assert len(set(pp))==2*m*int(s.totient(m))//(g*h)
 PG=PermutationGroup([Permutation(list(p)) for p in pp])
 assert PG.order()==len(pp)
 assert sorted(map(len,PG.orbits()))==([2*m] if m%2 else [m,m])
 actions.append({'epsilon':1,'m':m,'order':len(pp),'orbit_sizes':sorted(map(len,PG.orbits()))})
 if m%2:
  actions.append({'epsilon':-1,'m':m,'order':len(pp),'orbit_sizes':[2*m]});continue
 N=math.lcm(m,4);nn=[]
 for e,u0,v1 in itertools.product((0,1),units(N),range(m)):
  if(v1-(u0-1)//2-e)%2 or(m%5==0 and (-1)**e!=s.kronecker_symbol(5,u0)):continue
  v2=(u0-1-v1)%m
  p=[]
  for a0,j in itertools.product((0,1),range(m)):
   p.append((a0^e)*m+(u0*j+(v1 if a0==0 else v2))%m)
  nn.append(tuple(p))
 assert len(set(nn))==m*int(s.totient(N))//h
 NG=PermutationGroup([Permutation(list(p)) for p in nn])
 assert NG.order()==len(nn) and NG.is_transitive()
 actions.append({'epsilon':-1,'m':m,'order':len(nn),'orbit_sizes':[2*m]})
out={'status':'PASS','seed_indices':len(records),'power_factorization_checks':len(irreducibility),'lattice_checks':lattice,'small_actual_Galois_groups':small,'boundary_permutation_actions':actions,'records':records}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('records','boundary_permutation_actions','small_actual_Galois_groups')},indent=2))
