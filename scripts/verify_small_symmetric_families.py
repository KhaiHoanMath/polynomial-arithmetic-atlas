#!/usr/bin/env python3
"""Exact verification for generic symmetric-family groups through root degree 8.

Requires Python 3 and SymPy. Run from any directory. No network, random choices,
or numerical approximations are used. This script is a repository verification
input, not a website download. The proof interpreting the certificates appears
in content/named-updates/2026-12-07/geometric.html.
"""
import sympy as S, itertools, json, math
from pathlib import Path
x=S.symbols('X')
def mono(lam,ys):
 c=[0]*(lam[0]+1)
 for j,e in enumerate(lam):
  rest=lam[:j]+lam[j+1:];dp={0:1}
  for y in ys:
   nd={}
   for mask,v in dp.items():
    for i,e2 in enumerate(rest):
     if not mask>>i&1:nd[mask|1<<i]=nd.get(mask|1<<i,0)+v*y**e2
   dp=nd
  c[e]=dp[(1<<len(rest))-1]
 g=math.gcd(*c);return S.Poly(sum(v//g*x**j for j,v in enumerate(c)),x)
def factors(f,p):
 if int(f.LC())%p==0:return None
 ff=S.Poly(f,x,modulus=p)
 fac=ff.factor_list()[1]
 if any(e!=1 for g,e in fac):return None
 return sorted(g.degree() for g,e in fac)
def witness(f):
 n=f.degree();out={};cycles=[]
 if n==1:return {'linear':True}
 for p in list(S.primerange(3,300)):
  fs=factors(f,p)
  if fs is None:continue
  cycles.append((p,fs))
  if fs==[n]:out.setdefault('transitive',[p,fs])
  if fs==[1,n-1]:out.setdefault('primitive',[p,fs])
  for q in S.primerange(2,n+1):
   if fs.count(q)==1 and all(d==q or d%q for d in fs):
    if q==2:out.setdefault('transposition',[p,fs])
    if 2<q<=n-3:out.setdefault('jordan',[p,fs,q])
  if (n-len(fs))%2:out.setdefault('odd',[p,fs])
  if 'transitive' in out and (S.isprime(n) or 'primitive'in out) and ('transposition'in out or ('jordan'in out and 'odd'in out)):return out
 return {'FAILED':out,'cycles':cycles[:15]}
def parity_witness(f,g):
 for p in S.primerange(3,500):
  ff=factors(f,p);gg=factors(g,p)
  if ff and gg and (len(ff)-len(gg))%2:return {'p':p,'left':ff,'right':gg}
 return None
def parts(n,maxi,r):
 if r==0:
  if n==0:yield ()
  return
 for j in range(min(n,maxi),-1,-1):
  for p in parts(n-j,j,r-1):yield (j,)+p
def action(lam):
 r=len(lam);out={lam:sum(a*(a-1)for a in lam)}
 for perm in set(itertools.permutations(lam)):
  for i in range(r):
   for j in range(i+1,r):
    a,b=perm[i],perm[j]
    if a<b:continue
    if a==b:
     if perm==lam:out[lam]+=a
     continue
    for k in range(a-b+1):
     pp=list(perm);pp[i]=a-k;pp[j]=b+k;pp=tuple(pp)
     if all(pp[h]>=pp[h+1]for h in range(r-1)):
      out[pp]=out.get(pp,0)+(a if k in[0,a-b]else a-b)
 return out

def jackcoeff(lam):
 r=len(lam);n=sum(lam);ps=[p for p in parts(n,lam[0],r)if all(sum(p[:i])<=sum(lam[:i])for i in range(1,r+1))]
 eig=lambda p:sum(p[i]*(p[i]-1+r-1-i)for i in range(r));e=eig(lam)
 pending={};cs={}
 for p in ps:
  val=S.Rational(1)if p==lam else pending.get(p,0)/(e-eig(p))
  cs[p]=val
  act=action(p);assert act[p]==eig(p)
  for q,v in act.items():
   if q!=p:pending[q]=pending.get(q,0)+val*v
 return cs

def jpoly(cs,ys):
 f=0
 for lam,v in cs.items():
  if not v:continue
  for perm in set(itertools.permutations(lam)):
   f+=v*S.prod(y**e for y,e in zip(ys,perm[:-1]))*x**perm[-1]
 return S.Poly(f,x).clear_denoms()[1].primitive()[1]
def hpoly(lam,ys,t):
 vs=tuple(map(S.Integer,ys))+(x,);r=len(vs);vand=S.prod(vs[i]-vs[j]for i in range(r)for j in range(i+1,r));num=0
 for perm in itertools.permutations(range(r)):
  inv=sum(perm[i]>perm[j]for i in range(r)for j in range(i+1,r))
  num+=(-1)**inv*S.prod(vs[perm[i]]**lam[i]for i in range(r))*S.prod(vs[perm[i]]-t*vs[perm[j]]for i in range(r)for j in range(i+1,r))
 q,rem=S.div(S.Poly(S.expand(num),x),S.Poly(vand,x));assert rem.is_zero
 return q.primitive()[1]
def fold(f,c):
 m=f.degree()//2;Q=f.nth(m);ss=[S.Integer(2),Z]
 for j in range(2,m+1):ss.append(S.expand(Z*ss[-1]-c*ss[-2]))
 for j in range(1,m+1):
  assert f.nth(m-j)==c**j*f.nth(m+j)
  Q+=f.nth(m+j)*ss[j]
 return S.Poly(Q,Z)


from functools import lru_cache
Z=S.symbols('Z')
DATA=Path(__file__).resolve().parents[1]/'content/named-updates/2026-12-07/geometric-certificates.json'

def check_witness(f,w):
 n=f.degree()
 for key,rec in w.items():
  assert factors(f,rec[0])==rec[1],(key,rec)
 assert 'transitive'in w and w['transitive'][1]==[n]
 assert S.isprime(n) or ('primitive'in w and w['primitive'][1]==[1,n-1])
 if 'transposition'in w:
  ds=w['transposition'][1];assert ds.count(2)==1 and all(d==2 or d%2 for d in ds)
 else:
  ds=w['jordan'][1];q=w['jordan'][2]
  assert S.isprime(q) and 2<q<=n-3 and ds.count(q)==1 and all(d==q or d%q for d in ds)
  assert (n-len(w['odd'][1]))%2

def check_parity(f,g,rec):
 p=rec['p'];a=factors(f,p);b=factors(g,p)
 assert a==rec['left'] and b==rec['right'] and (len(a)-len(b))%2

@lru_cache(None)
def jack_basis(lam):
 cs=jackcoeff(lam)
 # Verify the entire eigen-equation in the monomial symmetric basis.
 result={};r=len(lam);e=sum(lam[i]*(lam[i]-1+r-1-i)for i in range(r))
 for p,v in cs.items():
  for q,w in action(p).items():result[q]=result.get(q,0)+v*w
 assert all(result.get(q,0)==e*v for q,v in cs.items())
 assert all(q in cs or v==0 for q,v in result.items())
 return cs

def polynomial(family,lam,ys,t=2):
 if family in ('hl','hall'):return hpoly(lam,ys,t)
 return jpoly(jack_basis(tuple(lam)),ys)

def finite_factors(f,p):
 if int(f.LC())%p==0:return None
 fs=S.Poly(f.as_expr(),f.gen,modulus=p).factor_list()[1]
 if any(e!=1 for g,e in fs):return None
 return fs

def flip_data(f,c,p):
 assert finite_factors(f,p)
 Q=fold(f,c);fs=finite_factors(Q,p);assert fs
 ds=[v.degree()for v,e in fs];L=math.lcm(*ds);sg=[];weight=0
 for v,e in fs:
  d=v.degree();v=v.monic();b=int(S.resultant(v.as_expr(),Z*Z-4*c,Z))%p
  s=int(S.legendre_symbol(b,p));assert s
  sg.append([d,s])
  if s==-1 and (L//d)%2:weight+=d
 return sg,weight

def characters(f,c):
 Q=fold(f,c)
 return [int(Q.discriminant()),int(S.resultant(Q.as_expr(),Z*Z-4*c,Z))]

def main():
 data=json.loads(DATA.read_text());covered=set()
 for rec in data['monomial']:
  lam=tuple(rec['lambda']);covered.add(lam)
  f=mono(lam,tuple(rec['ys']));assert list(map(int,f.all_coeffs()))==rec['coeffs']
  check_witness(f,rec['witness'])
  g=mono(lam,tuple(rec['second_ys']));check_parity(f,g,rec['geometric_witness'])
 for rec in data['extra']:
  lam=tuple(rec['lambda']);covered.add(lam)
  f=polynomial(rec['family'],lam,tuple(rec['ys']),2)
  assert list(map(int,f.all_coeffs()))==rec['coeffs']
  check_witness(f,rec['witness'])
  g=polynomial(rec['family'],lam,tuple(rec['second_ys']),2);check_parity(f,g,rec['geometric'])
 for rec in data['signed']:
  m=rec['k'];lam=(2*m,m,0);covered.add(lam);yy,zz,tt=rec['point']
  f=polynomial(rec['family'],lam,(yy,zz),tt);c=yy*zz;Q=fold(f,c);w=rec['arithmetic']
  assert list(map(int,f.all_coeffs()))==rec['fcoeffs']
  assert list(map(int,Q.all_coeffs()))==rec['qcoeffs']
  for key,v in w.items():
   if key.endswith('flip'):
    sg,weight=flip_data(f,c,v[0]);assert sorted(sg)==sorted(v[1]) and weight==v[2]
   else:assert sorted(g.degree()for g,e in finite_factors(Q,v[0]))==v[1]
  assert m==1 or w['transitive'][1]==[m]
  if m in(2,3):assert (m-len(w['odd'][1]))%2
  if m==4:assert w['primitive'][1]==[1,3] and w['transposition'][1]==[1,1,2]
  assert w['odd_flip'][2]%2
  assert m==1 or 0<w['partial_flip'][2]<m
  aa=characters(f,c)
  assert set(rec['geometric'])==({'1'}if m==1 else {'0','1','2'})
  for key,v in rec['geometric'].items():
   y2,z2,t2=v['point'];g=polynomial(rec['family'],lam,(y2,z2),t2);bb=characters(g,y2*z2);p=v['p']
   u=[aa[0]*bb[0],aa[1]*bb[1]];u.append(u[0]*u[1])
   assert all(a%p for a in aa+bb)
   assert S.legendre_symbol(u[int(key)]%p,p)==-1
 expected=set()
 for d in range(1,9):
  for r in range(3,d+2):
   for mid in itertools.combinations(range(1,d),r-2):
    lam=(d,)+tuple(reversed(mid))+(0,)
    if math.gcd(*(lam[i]+r-1-i for i in range(r-1)))>1:expected.add(lam)
 assert covered==expected and len(expected)==56
 assert len(data['monomial'])==50 and len(data['extra'])==4 and len(data['signed'])==8
 print('PASS: 56 remaining shapes; 50 monomial, 4 additional-family, 8 signed certificates; arithmetic and geometric groups verified.')

if __name__=='__main__':main()
