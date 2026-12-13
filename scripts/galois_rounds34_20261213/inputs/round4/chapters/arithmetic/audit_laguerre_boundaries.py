#!/usr/bin/env python3
"""Independent exact checks of all-shape Laguerre identities and both quadratic boundary groups."""
from pathlib import Path
import json,itertools,math
import sympy as s
from sympy.combinatorics import Permutation,PermutationGroup
Y,X,T,t,A,D,Z,gamma=s.symbols('Y X T t A D Z gamma')
L=lambda j,alpha:s.expand((-1)**j*s.factorial(j)*s.assoc_laguerre(j,alpha,Y))
truncated=[]
for n in range(2,14):
 P=L(n,-n);Q=L(n-1,-n)
 assert P==Y**n
 assert s.expand(Q-s.factorial(n-1)*sum(Y**j/s.factorial(j) for j in range(n)))==0
 assert s.expand(s.diff(Q,Y)-Q+Y**(n-1))==0
 C=s.expand(n*Q-Y*s.diff(Q,Y))
 assert s.degree(C,Y)==n-1 and s.Poly(C,Y).LC()==1 and C.subs(Y,0)!=0
 assert s.discriminant(C,Y)!=0
 assert s.expand(Y**n-(Y-n)*Q-C)==0
 assert C.subs(Y,n)==n**n
 truncated.append(n)
factors=0
for n in range(2,13):
 for m in range(1,n):
  for j in (n,n-1):
   assert s.expand(L(j,-m)-Y**m*L(j-m,m))==0
  factors+=1
# Boundary polynomial and norm identities, exact over Q(A,D,T,t).
assert s.expand(s.discriminant(Y**2-T*(Y+1),Y)-T*(T+4))==0
for e in range(1,7):
 for r in range(1,5):
  d=2*e;b=2*r
  F=(A*X**d-1)**2-A*D*t**b*X**d
  lhs=(A*X**(2*e)-1-A*gamma*t**r*X**e)*(A*X**(2*e)-1+A*gamma*t**r*X**e)
  assert s.expand(lhs).subs(gamma**2,D/A).expand()==s.expand(F)
assert s.simplify((Z-1/(A*Z))**2-((A*Z**2-1)**2/(A*Z**2))/A)==0
z=s.symbols('z')
for d in range(1,13):
 F=(A*X**d-2)**2-T*(A*X**d-1)
 assert s.expand(F.subs(T,z-4)-(A*A*X**(2*d)-A*z*X**d+z))==0
# Finite permutation groups: exact normal closure of the nonzero inertia,
# subgroup sizes and root orbits for the two different boundaries.
rows=[]
for d in range(1,17):
 def perm(v1,v2,e):
  return Permutation([(i^e)*d+(j+(v1 if i==0 else v2))%d for i,j in itertools.product((0,1),range(d))])
 swap=perm(0,0,1);rot=perm(1,-1,0)
 G=PermutationGroup([swap,rot])
 assert G.order()==2*d
 N=G.normal_closure([swap])
 assert N.order()==(2*d if d%2 else d)
 if d%2==0:
  H=PermutationGroup([swap,rot**2]);assert H.order()==d
  assert sorted(map(len,H.orbits()))==[d,d]
 full=PermutationGroup([perm(1,0,0),perm(0,1,0),swap])
 assert full.order()==2*d*d
 inertia=perm(0,1,1)
 assert inertia.order()==2*d
 closure=full.normal_closure([inertia])
 assert closure.order()==(2*d*d if d%2 else d*d)
 assert closure.is_transitive()
 if d==2:assert closure.is_cyclic
 rows.append({'d':d,'denominator_zero_full':int(G.order()),'denominator_zero_nonzero_inertia_closure':int(N.order()),'norm_sign_full':int(full.order()),'norm_sign_nonzero_inertia_closure':int(closure.order())})
out={'status':'PASS','truncated_seed_indices':truncated,'negative_shape_factorization_checks':factors,'quadratic_boundary_permutation_checks':rows}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','truncated_seed_indices':len(truncated),'negative_shape_factorization_checks':factors,'quadratic_boundary_degrees_checked':len(rows)},indent=2))
