#!/usr/bin/env python3
"""Exact signed-constant and Meixner action certificates."""
from pathlib import Path
from itertools import product
from math import gcd,lcm,prod,factorial
from hashlib import sha256
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
HERE=Path(__file__).resolve().parent
x,y,p,t,A,D=S.symbols('x y p t A D')
def data(values):
 vals=list(map(S.Rational,values))
 primes=sorted(set().union(*(set(S.factorint(abs(a.p)))|set(S.factorint(a.q)) for a in vals))) if vals else []
 signs=[1 if a<0 else 0 for a in vals];exps=[]
 for a in vals:
  num=S.factorint(abs(a.p));den=S.factorint(a.q)
  exps.append([num.get(q,0)-den.get(q,0) for q in primes])
 return vals,primes,signs,exps
def fundamental(h):return h if h%4==1 else 4*h
def squareclasses(primes):
 for bits in product((0,1),repeat=len(primes)):
  yield bits,prod(q for q,b in zip(primes,bits) if b)
def relations(d,N,primes):
 if d%2:return [tuple(0 for q in primes)]
 out=[]
 for bits,h in squareclasses(primes):
  disc=fundamental(h)
  if N%disc==0:out.append((0,)+tuple(d//2*b for b in bits))
  if (N%(2*d)==0 and N%disc==0) or (N%(2*d)!=0 and 2*N%disc==0 and N%disc!=0):
   out.append((1,)+tuple(d//2*b for b in bits))
 return out
def delta(moduli,columns):
 if not moduli:return 1
 M=S.diag(*moduli)
 if columns:M=M.row_join(S.Matrix.hstack(*(S.Matrix(c) for c in columns)))
 normal=smith_normal_form(M,domain=S.ZZ)
 return prod(abs(int(normal[i,i])) for i in range(len(moduli)))
def degree(values,d,N):
 vals,primes,signs,exps=data(values)
 moduli=([2] if d%2==0 else [])+[d]*len(primes)
 cols=[(([sgn] if d%2==0 else [])+[e%d for e in es]) for sgn,es in zip(signs,exps)]
 rel=relations(d,N,primes)
 num=delta(moduli,rel);den=delta(moduli,cols+rel)
 assert num%den==0
 return int(S.totient(N))*num//den
def auxiliary(d,N,primes):
 M=lcm(N,2*d)
 constraints=[(bits,h) for bits,h in squareclasses(primes) if M%fundamental(h)==0]
 for u in range(1,M+1):
  if gcd(u,M)!=1:continue
  for v in product(range(d),repeat=len(primes)):
   if d%2 or all((-1)**sum(b*w for b,w in zip(bits,v))==int(S.kronecker_symbol(fundamental(h),u)) for bits,h in constraints):
    yield u,v
def actions(values,d,N):
 vals,primes,signs,exps=data(values);out=set()
 for u,v in auxiliary(d,N,primes):
  nu=tuple((sgn*((u-1)//2)+sum(e*w for e,w in zip(es,v)))%d for sgn,es in zip(signs,exps))
  out.add((u%N,nu))
 return out
def field_degree(values,d,N):
 gs=[S.exp(2*S.pi*S.I/N)]
 for a in map(S.Rational,values):
  gs.append((S.exp(S.pi*S.I/d) if a<0 else 1)*abs(a)**S.Rational(1,d))
 gs=[S.simplify(S.expand_complex(g)) for g in gs]
 poly,combination=S.primitive_element(gs,x)
 return int(S.degree(poly,x)),sha256(str(poly).encode()).hexdigest()
report={'status':'running','relation_bases':0,'fields':[],'constant_groups':[],'meixner_examples':[],'norm_identities':0}
def span2(moduli,gs):
 out={tuple(0 for m in moduli)}
 for g in gs:
  out.update(tuple((a+b)%m for a,b,m in zip(v,g,moduli)) for v in list(out))
 return out
def short_basis(d,ps):
 if d%2:return []
 z=d;v2=0
 while z%2==0:z//=2;v2+=1
 out=[]
 for i,q in enumerate(ps):
  if d%q or (v2==1 and q==2):continue
  sign=(q-1)//2%2 if v2==1 else int(v2==2 and q==2)
  row=[0]*len(ps);row[i]=d//2
  out.append((sign,)+tuple(row))
 return out
for d in range(1,65):
 for ps in ([],[2,3,5],[2,7,11],[3,5,7,11]):
  moduli=([2] if d%2==0 else [])+[d]*len(ps)
  assert span2(moduli,short_basis(d,ps))==set(relations(d,d,ps)),(d,ps)
  report['relation_bases']+=1
print('All short signed relation bases checked against complete conductor enumeration.',flush=True)

cases=[(2,2,[-1,2]),(2,4,[-1,2]),(2,6,[-3,2]),(2,12,[-3,2]),
       (3,3,[-2,3]),(3,6,[S.Rational(-9,4),S.Rational(8,27)]),
       (4,4,[-4]),(4,4,[4]),(4,4,[-1,2]),(4,8,[-1,2]),
       (4,12,[-4,3]),(6,6,[-27]),(6,12,[-27,2]),
       (8,8,[-16]),(8,16,[-16]),(12,12,[-64])]
for d,N,vals in cases:
 print('Checking signed field',d,N,vals,flush=True)
 expected=degree(vals,d,N)
 if expected>128:continue
 actual,digest=field_degree(vals,d,N)
 assert actual==expected,(vals,d,N,actual,expected)
 group=actions(vals,d,N)
 assert len(group)==expected,(vals,d,N,len(group),expected)
 if expected<=48:
  for u,v in group:
   for u1,v1 in group:
    assert ((u*u1)%N,tuple((a+u*b)%d for a,b in zip(v,v1))) in group
 for index,a in enumerate(map(S.Rational,vals)):
  unseen=set(range(d));pred=[]
  while unseen:
   root=next(iter(unseen));orb={(u*root+v[index])%d for u,v in group}
   assert orb<=unseen
   unseen-=orb;pred.append(len(orb))
  actual_factors=sorted(S.degree(f,x) for f,mul in S.factor_list(x**d-a)[1] for unused in range(mul))
  assert sorted(pred)==actual_factors,(vals,d,N,index,pred,actual_factors)
 report['fields'].append({'d':d,'N':N,'radicands':list(map(str,vals)),'degree':expected,'primitive_polynomial_sha256':digest})
 report['constant_groups'].append({'d':d,'N':N,'order':expected,'full_closure_checked':expected<=48})
print(f'{len(report["fields"])} actual signed compositum degrees, actions and factor orbits verified.',flush=True)

# Named negative boundaries, independently computed by primitive elements.
for vals,d,N,expected in [([-4],4,4,2),([-27],6,6,2),([-64],12,12,4),
                          ([-16],8,8,8),([-16],8,16,8),([-3],2,6,2)]:
 assert degree(vals,d,N)==expected
 assert field_degree(vals,d,N)[0]==expected
 report['fields'].append({'d':d,'N':N,'radicands':list(map(str,vals)),'degree':expected,'negative_boundary':True})
def Q(n,a):
 return S.expand(sum(S.binomial(n,r)*S.ff(y,r)*S.rf(a+r,n-r)*p**(n-r) for r in range(n+1)))
def moving_data(j,m,d,b,A0,B0,D0,native):
 if B0 not in (-1,j+1):return 1,S.Rational(1)
 if B0==-1:return gcd(d,m),S.rf(j+2,m)/A0**m
 if native:return gcd(d,m),(-1)**m*S.rf(j+2,m)/A0**m
 return gcd(d,b*m),(-1)**m*S.rf(j+2,m)*D0**m/A0**m
def permutation_orbits(group,points):
 unseen=set(points);sizes=[]
 while unseen:
  k=next(iter(unseen));orb={g[k] for g in group}
  assert orb<=unseen
  unseen-=orb;sizes.append(len(orb))
 return sorted(sizes)
from itertools import permutations
examples=[
 (0,1,4,1,1,4,1,False),(0,1,4,2,1,1,1,False),
 (0,2,4,1,1,-1,1,False),(1,1,2,2,1,2,1,False),
 (1,0,4,1,1,1,1,False),(2,0,3,1,-2,S.Rational(1,2),1,False),
 (0,0,4,1,1,0,1,False),(0,1,4,2,1,1,-2,True),
 (1,2,2,3,-1,2,2,True),(0,1,3,3,2,1,-1,False)]
for j,m,d,b,A0,B0,D0,native in examples:
 A0,B0,D0=map(S.Rational,(A0,B0,D0))
 grid=[(S.Rational(r)-B0)/A0 for r in range(j+1) if r!=B0]
 J,kappa=moving_data(j,m,d,b,A0,B0,D0,native) if m else (1,S.Rational(1))
 vals=grid+([kappa**(d//J)] if J>1 else [])
 expectedK=1 if not vals and not m else degree(vals,d,d)
 if not vals and not m:
  report['meixner_examples'].append({'j':j,'m':m,'d':d,'constant_degree':1,'full_order':1,'pure_zero':True})
  continue
 assert field_degree(vals,d,d)[0]==expectedK
 values,ps,signs,exps=data(vals)
 kn=S.factorint(abs(kappa.p));kd=S.factorint(kappa.q)
 ke=[kn.get(q,0)-kd.get(q,0) for q in ps]
 constant=set()
 for u,v in auxiliary(d,d,ps):
  nu=tuple((sgn*((u-1)//2)+sum(e*w for e,w in zip(es,v)))%d
           for sgn,es in zip(signs[:len(grid)],exps[:len(grid)]))
  chi=((1 if kappa<0 else 0)*((u-1)//2)+sum(e*w for e,w in zip(ke,v)))%J if m else 0
  constant.add((u%d,nu,chi))
 assert len(constant)==expectedK
 group=set();offset=len(grid)*d
 for u,nu,chi in constant:
  fixed=tuple(i*d+(u*r+nu[i])%d for i in range(len(grid)) for r in range(d))
  for sigma in permutations(range(m)):
   for w in product(range(d),repeat=m):
    if m and sum(w)%J!=chi:continue
    moving=tuple(offset+sigma[i]*d+(u*r+w[i])%d for i in range(m) for r in range(d))
    group.add(fixed+moving)
 expected=expectedK*(d**m*factorial(m)//J if m else 1)
 assert len(group)==expected
 if expected<=128:
  for g in group:
   for h in group:assert tuple(g[h[i]] for i in range(len(g))) in group
 pv=D0*t**b/(D0*t**b-1) if native else D0*t**b
 if m:
  residual=Q(m,j+2).subs({y:A0*x**d+B0-j-1,p:pv})
  actual=sorted(f.degree() for f,mult in S.Poly(residual,x,domain=S.QQ.frac_field(t)).factor_list()[1] for unused in range(mult))
  predicted=permutation_orbits(group,range(offset,offset+m*d))
  assert actual==predicted,(j,m,d,B0,actual,predicted)
 else:actual=[]
 report['meixner_examples'].append({'j':j,'m':m,'d':d,'b':b,'A':str(A0),'B':str(B0),'D':str(D0),'native':native,'J':J,'kappa':str(kappa),'constant_degree':expectedK,'full_order':expected,'moving_factor_degrees':actual})
print('Mixed grid/norm constants and complete Meixner permutation actions passed.',flush=True)
aa=S.symbols('aa')
for n in range(1,7):
 assert S.expand(Q(n,aa).subs(y,0)-S.rf(aa,n)*p**n)==0
 assert S.expand(Q(n,aa).subs(y,-aa)-(-1)**n*S.rf(aa,n)*(1-p)**n)==0
 report['norm_identities']+=2
for n in range(1,9):
 for j in range(n):
  assert S.expand(Q(n,-j)-S.ff(y,j+1)*Q(n-j-1,j+2).subs(y,y-j-1))==0
  report['norm_identities']+=1
report['status']='passed'
report['source_hashes']={f:sha256((HERE/f).read_bytes()).hexdigest() for f in ('signed_rational_meixner.tex','meixner_seed_nongrid_appendix.tex','meixner_distinguished_appendix.tex')}
(HERE/'signed_rational_meixner_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('Every signed rational Kummer and full-affine Meixner exact check passed.',flush=True)
