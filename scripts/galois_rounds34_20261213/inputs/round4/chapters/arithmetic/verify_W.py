#!/usr/bin/env python3
"""Exact finite checks supporting W_all_powers.tex; not a substitute for its proof."""
import json, math
from pathlib import Path
import sympy as S
Y,X,Z,t=S.symbols('Y X Z t')
E=[S.Integer(1),Y]; W=[S.Integer(1),Y+1]; V=[S.Integer(1),Y-1]
for k in range(2,17):
 for seq in (E,W,V): seq.append(S.expand(Y*seq[-1]-seq[-2]))
records=[]
for n in range(2,17):
 delta=int(n%3==1); q=S.expand(W[n]-2*W[n-1]);f=S.cancel(q/(Y-1)**delta).expand();d=n-delta
 assert S.Poly(f,Y).is_irreducible
 assert S.expand((-1)**n*q.subs(Y,-Y)-V[n]-2*V[n-1])==0
 assert S.degree(S.gcd(S.Poly(q,Y,modulus=2),S.Poly(q,Y,modulus=2).diff()))==0
 c=(-1)**d*f.subs(Y,0);assert c=={0:3,1:1,2:-3,3:-1}[n%4]
 Dpoly=E[n]-E[n-2]
 assert S.expand(S.together(Z**n*(Z-1)*W[n].subs(Y,Z+1/Z)-Z**(2*n+1)+1))==0
 # Endpoint path determinants and exact endpoint resolvent numerator.
 if n<=8:
  H=S.zeros(n)
  for j in range(n-1):H[j,j+1]=H[j+1,j]=1
  H[0,0]=-1;H[-1,-1]=1
  assert S.expand(H.charpoly(Y).as_expr()-Dpoly)==0
  assert S.expand(H[:-1,:-1].charpoly(Y).as_expr()-W[n-1])==0
  H[-1,-1]=2
  assert S.expand(H.charpoly(Y).as_expr()-q)==0
 disc=S.discriminant(f,Y);fac=S.factorint(disc);D=math.prod(int(p) for p,e in fac.items() if e%2)
 assert D>1 and D%4==1
 record={'n':n,'d':d,'delta':delta,'f':str(f),'norm':int(c),'disc':str(disc),'D':str(D)}
 # Both reflected signs, exact irreducibility for a finite audit range.
 if n<=8:
  record['power_checks']=[]
  for eps in (1,-1):
   fe=S.expand(eps**d*f.subs(Y,eps*Y))
   for m in range(1,7):
    assert S.Poly(fe.subs(Y,X**m),X).is_irreducible
    record['power_checks'].append([eps,m])
 records.append(record)
# Independently compute several small-degree groups.
small=[]
for n,m in [(2,1),(2,2),(2,3),(3,1),(3,2),(4,1),(4,2),(5,1),(6,1),(7,1)]:
 delta=int(n%3==1);f=S.cancel((W[n]-2*W[n-1])/(Y-1)**delta).expand();d=n-delta
 c=int((-1)**d*f.subs(Y,0));D=int(records[n-2]['D'])
 if c==1:kappa=m
 elif c==-1:kappa=m if m%2 else m//2
 else:
  # This finite small-m audit never reaches the composite-field extra condition.
  kappa=2 if m%2==0 and ((c==3 and m%12==0) or (c==-3 and m%3==0)) else 1
 expected=m**d*math.factorial(d)*int(S.totient(m))//(kappa*(2 if m%D==0 else 1))
 G,_=S.polys.numberfields.galois_group(f.subs(Y,X**m),X)
 assert G.order()==expected,(n,m,G.order(),expected)
 small.append({'n':n,'m':m,'order':int(G.order())})
out={'status':'PASS','seed_indices':len(records),'exact_power_irreducibility_checks':sum(len(r.get('power_checks',[])) for r in records),'small_group_checks':small,'records':records}
Path(__file__).with_name('verify_W.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='records'},indent=2))
