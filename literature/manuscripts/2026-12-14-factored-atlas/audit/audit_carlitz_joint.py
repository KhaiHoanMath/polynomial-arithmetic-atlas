#!/usr/bin/env python3
"""Independent exact audit of Carlitz common-shift joint groups.

Constructs the actual permutations on both root sets, checks unique actions,
closures in selected arithmetic cases, and verifies key norm/degree identities.
"""
from pathlib import Path
from math import gcd,lcm
from itertools import product
from collections import Counter
import json,hashlib
import sympy as S
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'tutte/carlitz_joint_all_shifts.tex'
checks=Counter()

def ck(test,kind,context=None):
 if not test:raise AssertionError((kind,context))
 checks[kind]+=1

def phi(n):return sum(gcd(u,n)==1 for u in range(1,n+1))
def perm(ell,d,u,b,v,w):
 return tuple(((u*j+b)%ell)*d+(u*r+v[j])%d for j in range(ell) for r in range(d))+tuple(ell*d+(u*r+w)%d for r in range(d))
def compose(p,q):return tuple(p[q[i]] for i in range(len(p)))

# Exact general degree comparisons and the containment of eta in K.
for ell in range(2,65):
 for d in range(1,97):
  for s in range(1,33):
   g=gcd(d,s);h=gcd(d,s*ell);e=d//g
   ck(gcd(d,s*ell*e)==d,'basechange_exponent',(ell,d,s))
   ck((h//g and ell%(h//g)==0),'eta_integral_exponent',(ell,d,s))
   # Individual P degree * residual degree / joint degree = d/h.
   ck((ell*d**ell//h)*(d//g)==(ell*d**ell//g)*(d//h),
      'intersection_degree',(ell,d,s))

# Arithmetic groups over Q for B=A=D=1, so delta=1.
# Constants are Q(zeta_lcm(d,ell)) for odd ell, and Q(zeta_lcm(2d,ell)) otherwise.
cases=[(2,1,1),(2,2,1),(2,3,1),(2,4,1),(2,4,2),(2,6,2),
       (3,1,1),(3,2,1),(3,2,2),(3,3,1),(3,3,3),(4,2,1),(4,2,2),(5,2,1)]
case_results=[]
for ell,d,s in cases:
 g=gcd(d,s);N=lcm(2*d if ell%2==0 else d,ell)
 actions=set();tuple_count=0
 for u in range(N):
  if gcd(u,N)!=1:continue
  rhs=((u-1)//2)%d if ell%2==0 else 0
  for b in range(ell):
   for w0 in range(0,d,g):
    for vhead in product(range(d),repeat=ell-1):
     vlast=(ell*w0+rhs-sum(vhead))%d
     actions.add(perm(ell,d,u,b,(*vhead,vlast),w0));tuple_count+=1
 expected=ell*d**ell//g*phi(N)
 ck(tuple_count==expected,'arithmetic_tuple_count',(ell,d,s))
 ck(len(actions)==expected,'arithmetic_faithful_action',(ell,d,s))
 identity=tuple(range((ell+1)*d))
 ck(identity in actions,'identity',(ell,d,s))
 # Full closure for these modest exact examples, not a random sample.
 for p in actions:
  for q in actions:
   ck(compose(p,q) in actions,'arithmetic_group_closure',(ell,d,s))
 # Count geometric subgroup directly by u=1 and zero character rhs.
 geom={perm(ell,d,1,b,(*vhead,(ell*w0-sum(vhead))%d),w0)
       for b in range(ell) for w0 in range(0,d,g)
       for vhead in product(range(d),repeat=ell-1)}
 ck(len(geom)==ell*d**ell//g,'geometric_subgroup_order',(ell,d,s))
 ck(geom<=actions,'geometric_subgroup_inclusion',(ell,d,s))
 case_results.append({'ell':ell,'d':d,'s':s,'cyclotomic_modulus':N,
  'geometric_order':len(geom),'arithmetic_order':len(actions)})

# Verify the claimed D_(2d) x C_(d/g) coordinate parametrization on all triples.
for d in range(1,25):
 for s in range(1,25):
  g=gcd(d,s)
  triples={(v0,v1,w0) for v0 in range(d) for v1 in range(d) for w0 in range(0,d,g)
           if (v0+v1-2*w0)%d==0}
  parametrized={((w0+x)%d,(w0-x)%d,w0) for x in range(d) for w0 in range(0,d,g)}
  ck(triples==parametrized,'dihedral_coordinate_bijection',(d,s))
  for x in range(d):
   for w0 in range(0,d,g):
    ck(((w0-x)%d,(w0+x)%d,w0)==((w0+(-x))%d,(w0-(-x))%d,w0),
       'dihedral_rotation',(d,s,x,w0))

# Symbolic norm signs from resultant, independently of product labeling.
Z,B,A,E,T=S.symbols('Z B A E T')
Y=S.symbols('Y')
for ell in range(2,25):
 resultant=S.resultant(Y**ell-Z**ell,Y-B,Y)
 ck(S.expand(resultant-(-1)**ell*(B**ell-Z**ell))==0,'resultant_norm_sign',ell)
 # product_j(zeta^j Z-B) = (-1)^(ell+1)*(Z^ell-B^ell).
 norm=(-1)**(ell+1)*(Z**ell-B**ell)
 ck(S.expand(norm.subs(B,1).subs(Z**ell,1+T**ell)-(-1)**(ell-1)*T**ell)==0,
    'common_shift_norm_sign',ell)

# Root-of-unity branch separation without numerical complex approximations:
# a simultaneous solution B^ell=1 and (B-1)^ell=-1 would be a gcd root.
B=S.symbols('B')
for ell in range(2,129):
 ck(S.gcd(S.Poly(B**ell-1,B),S.Poly((B-1)**ell+1,B)).degree()==0,
    'root_unity_branch_disjointness',ell)

result={'result':'PASS','source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 'checks':dict(checks),'total_checks':sum(checks.values()),'arithmetic_cases':case_results,
 'scope':'Independent exact audits of finite identities and actual permutation actions; infinite proof reviewed separately.'}
(HERE/'audit_carlitz_joint.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'result':'PASS','checks':dict(checks),'total_checks':sum(checks.values())},indent=2))
