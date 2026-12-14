#!/usr/bin/env python3
"""Exact certificates for the complete two-pencil Newton conic theorem."""
from pathlib import Path
from itertools import product
from math import gcd,lcm,prod
from hashlib import sha256
from time import monotonic
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form

HERE=Path(__file__).resolve().parent
started=monotonic()
y,z,T,x,t,b,c,B,A,kappa,r,s,D=S.symbols('y z T x t b c B A kappa r s D')
report={'status':'running','symbolic_checks':0,'divisor_power_checks':0,
        'permutation_groups':[],'actual_constant_fields':[],
        'factorization_checks':0,'closure_checks':0}

J=lambda w:w*w-b*w+c
G=r+c*(s-r)/J(z)
f=T*T-b*(G-r)*T+c*(G-r)*(G-s)
assert S.cancel(J(z)**2*f-(T*J(z)-c*(s-r)*z)*(T*J(z)-c*(s-r)*(b-z)))==0
R=kappa*y/J(y)
assert S.cancel(R.subs(y,c/y)-R)==0
rad=[(y-B)/A,(c/y-B)/A,(b-B-y)/A,(b-B-c/y)/A]
assert [S.cancel(w.subs(y,c/y)) for w in rad]==[S.cancel(rad[i]) for i in [1,0,3,2]]
assert S.expand(S.discriminant(T*y*y-(b*T+kappa)*y+c*T,y)-((b*b-4*c)*T*T+2*b*kappa*T+kappa*kappa))==0
report['symbolic_checks']+=4

for left,right,sub in [
 (rad[2],-rad[0],{B:b/2}), (rad[3],-rad[1],{B:b/2}),
 (rad[0]*rad[1],c/A**2,{B:0}),
 (rad[2]*rad[3],c/A**2,{B:b}),
 (rad[0]*rad[3]/rad[2],-b/A,{B:0,c:b*b}),
 (rad[2]*rad[1]/rad[0],b/A,{B:b,c:b*b}),
 (rad[0]*rad[1]/(rad[2]*rad[3]),B/(b-B),{c:B*(b-B)}),
 (rad[0]*rad[1],-B*kappa/(A*A*R),{c:B*(b-B)})]:
 assert S.cancel((left-right).subs(sub))==0
 report['symbolic_checks']+=1

def row(b0,c0,B0):
 C0=b0-B0
 if B0==b0/2:return 'center'
 if B0==0:return 'zero_extra' if b0*b0==c0 else 'zero'
 if B0==b0:return 'b_extra' if b0*b0==c0 else 'b'
 if B0*C0==c0:return 'cycle'
 return 'generic'

def kernel_size(kind,d,m):
 if kind in ('center','zero_extra','b_extra'):return d*d
 if kind in ('zero','b'):return d**3
 if kind=='cycle':return d**3//gcd(d,m)
 return d**4

def divisors(fun):
 num,den=S.fraction(S.cancel(fun))
 out={}
 for pol,sgn in [(num,1),(den,-1)]:
  for fac,e in S.factor_list(pol,y)[1]:
   key=S.Poly(fac,y).monic().as_expr()
   out[key]=out.get(key,0)+sgn*int(e)
 out={k:v for k,v in out.items() if v}
 out['infinity']=-sum(int(S.degree(k,y))*v for k,v in out.items())
 return out

def kummer_degree(divs,exponents):
 N=lcm(*exponents)
 places=set().union(*(set(dv) for dv in divs))
 mat=S.Matrix([[dv.get(place,0)*(N//e) for dv,e in zip(divs,exponents)]
               for place in sorted(places,key=str)])
 snf=smith_normal_form(mat,domain=S.ZZ)
 return prod(N//gcd(N,abs(int(snf[i,i]))) for i in range(min(snf.shape)))

samples=[]
for b0,c0,shifts in [
 (3,2,[-2,0,1,S.Rational(3,2),2,3,4]),
 (3,4,[0,1,S.Rational(3,2),2,3,5]),
 (2,4,[-1,0,1,2,3]),
 (-1,1,[-2,-1,S.Rational(-1,2),0,2]),
 (1,-2,[-1,0,S.Rational(1,2),1,2,3]),
 (S.Rational(-1,4),S.Rational(1,16),[0,S.Rational(-1,4),S.Rational(-1,8),1])]:
 for B0 in shifts:samples.append(tuple(map(S.Rational,(b0,c0,B0))))

for b0,c0,B0 in samples:
 sub={b:b0,c:c0,B:B0,A:1,kappa:1}
 ds=[divisors(w.subs(sub)) for w in rad]
 pdiv=divisors(R.subs(sub))
 kind=row(b0,c0,B0)
 for d0 in range(1,13):
  for m0 in [1,2,3,4,6,8]:
   degree=kummer_degree(ds+[pdiv],[d0]*4+[m0])
   assert degree%m0==0
   actual=degree//m0
   assert actual==kernel_size(kind,d0,m0),(b0,c0,B0,d0,m0,actual)
   pdeg=kummer_degree(ds[:2]+[pdiv],[d0,d0,m0])//m0
   ndeg=kummer_degree(ds[2:]+[pdiv],[d0,d0,m0])//m0
   intersection=2*pdeg*ndeg//actual
   expectedI=2
   if kind=='center':expectedI=2*d0*d0
   elif kind in ('zero_extra','b_extra'):expectedI=2*d0
   elif kind=='cycle':expectedI=2*d0//gcd(d0,m0)
   assert intersection==expectedI
   report['divisor_power_checks']+=2
print('All divisor collisions, mixed-exponent fields and intersections passed.',flush=True)

def rational_data(values):
 vals=list(map(S.Rational,values))
 primes=sorted(set().union(*(set(S.factorint(abs(a.p)))|set(S.factorint(a.q))
                             for a in vals))) if vals else []
 def data(a):
  a=S.Rational(a);num=S.factorint(abs(a.p));den=S.factorint(a.q)
  return (1 if a<0 else 0,[int(num.get(p,0)-den.get(p,0)) for p in primes])
 return vals,primes,[data(a) for a in vals],data

def disc(h):return h if h%4==1 else 4*h

def relations(d,ps):
 if d%2:return []
 z=d;v2=0
 while z%2==0:z//=2;v2+=1
 out=[]
 for i,p in enumerate(ps):
  if d%p or (v2==1 and p==2):continue
  sign=((p-1)//2)%2 if v2==1 else int(v2==2 and p==2)
  ex=[0]*len(ps);ex[i]=d//2
  out.append([sign]+ex)
 return out

def lattice_delta(moduli,cols):
 if not moduli:return 1
 M=S.diag(*moduli)
 if cols:M=M.row_join(S.Matrix.hstack(*(S.Matrix(col) for col in cols)))
 nf=smith_normal_form(M,domain=S.ZZ)
 return prod(abs(int(nf[i,i])) for i in range(len(moduli)))

def signed_degree(values,d):
 vals,ps,cols,data=rational_data(values)
 mods=([2] if d%2==0 else [])+[d]*len(ps)
 C=[([sgn] if d%2==0 else [])+[e%d for e in es] for sgn,es in cols]
 R0=relations(d,ps)
 return int(S.totient(d))*lattice_delta(mods,R0)//lattice_delta(mods,C+R0)

def constant_data(b0,c0,B0,A0,k0,D0,d,m):
 kind=row(b0,c0,B0);g=gcd(d,m)
 if kind=='generic':return kind,[],[]
 if kind=='center':return kind,[],[]
 if kind in ('zero','b'):return kind,[c0/A0**2],[('gamma',c0/A0**2,d)]
 if kind=='zero_extra':return kind,[-b0/A0],[('delta',-b0/A0,d)]
 if kind=='b_extra':return kind,[b0/A0],[('delta',b0/A0,d)]
 eta=B0/(b0-B0);omega=-B0*k0/(A0*A0*D0)
 return kind,[eta,omega**(d//g)],[('eta',eta,d),('lambda',omega,g)]

def constant_actions(kind,values,chars,d):
 if kind=='center':return {(u%d,((u-1)//2%d,)) for u in range(1,2*d) if gcd(u,2*d)==1}
 vals,ps,cols,data=rational_data(values)
 constraints=[]
 for bits in product((0,1),repeat=len(ps)):
  h=prod(p for p,bit in zip(ps,bits) if bit)
  if 2*d%disc(h)==0:constraints.append((bits,disc(h)))
 out=set()
 for u in range(1,2*d):
  if gcd(u,2*d)!=1:continue
  for v in product(range(d),repeat=len(ps)):
   if d%2==0 and any((-1)**sum(bit*w for bit,w in zip(bits,v))!=int(S.kronecker_symbol(dh,u)) for bits,dh in constraints):continue
   images=[]
   for name,a,order in chars:
    sign,es=data(a)
    images.append((sign*((u-1)//2)+sum(e*w for e,w in zip(es,v)))%order)
   out.add((u%d,tuple(images)))
 return out

def allowed(kind,v,chi,d,m):
 p,q0=v[0]+v[1],v[2]+v[3]
 if kind=='generic':return True
 if kind=='center':return (v[2]-v[0]-chi[0])%d==0 and (v[3]-v[1]-chi[0])%d==0
 if kind=='zero':return (p-chi[0])%d==0
 if kind=='b':return (q0-chi[0])%d==0
 if kind=='zero_extra':return (p-2*chi[0])%d==0 and (v[0]+v[3]-v[2]-chi[0])%d==0
 if kind=='b_extra':return (q0-2*chi[0])%d==0 and (v[2]+v[1]-v[0]-chi[0])%d==0
 return (p-q0-chi[0])%d==0 and (p-chi[1])%gcd(d,m)==0

def verify_permutation_group(universe):
 identity=tuple(range(len(next(iter(universe)))))
 reached={identity};generators=[]
 for p in sorted(universe):
  if p in reached:continue
  generators.append(p);queue=list(reached)
  while queue:
   h=queue.pop()
   for q0 in generators:
    v=tuple(h[q0[i]] for i in range(len(h)))
    assert v in universe
    report['closure_checks']+=1
    if v not in reached:reached.add(v);queue.append(v)
 assert reached==universe
 return len(generators)

arith_samples=[
 (3,2,4,1,1,1),(3,2,S.Rational(3,2),1,1,1),
 (3,2,0,1,1,1),(3,2,3,1,1,1),
 (2,4,0,1,1,1),(2,4,2,1,1,1),
 (3,2,1,1,1,1),(1,-2,2,1,1,1),
 (S.Rational(-1,4),S.Rational(1,16),0,1,S.Rational(-3,16),1),
 (S.Rational(3,2),S.Rational(1,2),1,1,S.Rational(1,2),1),
 (3,2,1,1,2,-1)]
for args in arith_samples:
 args=tuple(map(S.Rational,args));b0,c0,B0,A0,k0,D0=args
 for d0,m0 in [(1,1),(2,1),(2,2),(3,2),(4,2),(4,4)]:
  kind,values,chars=constant_data(*args,d0,m0)
  constant=constant_actions(kind,values,chars,d0)
  kd=int(S.totient(2*d0)) if kind=='center' else signed_degree(values,d0)
  assert len(constant)==kd,(args,d0,m0,kind,len(constant),kd)
  perms=set()
  for u,chi in constant:
   for v in product(range(d0),repeat=4):
    if not allowed(kind,v,chi,d0,m0):continue
    for eps in (0,1):
     perm=tuple((i^eps)*d0+(u*j+v[i])%d0 for i in range(4) for j in range(d0))
     perms.add(perm)
  expected=2*kernel_size(kind,d0,m0)*kd
  assert len(perms)==expected
  ngens=verify_permutation_group(perms)
  assert {p[0] for p in perms}==set(range(2*d0))
  assert {p[2*d0] for p in perms}==set(range(2*d0,4*d0))
  report['permutation_groups'].append({'coefficients':list(map(str,args)),
   'd':d0,'m':m0,'row':kind,'order':len(perms),'constant_degree':kd,
   'verified_generators':ngens})
print('All complete arithmetic permutation groups and constant counts passed.',flush=True)

actual_cases=[
 (3,2,4,1,1,1,3,1),
 (3,2,S.Rational(3,2),1,1,1,2,1),
 (3,2,S.Rational(3,2),1,1,1,4,2),
 (3,2,0,1,1,1,2,2),
 (3,2,0,1,1,1,4,1),
 (2,4,0,1,1,1,2,1),
 (2,4,0,1,1,1,4,2),
 (2,4,2,1,1,1,4,2),
 (S.Rational(-1,4),S.Rational(1,16),0,1,S.Rational(-3,16),1,2,3),
 (3,2,1,1,1,1,2,2),
 (3,2,1,1,1,1,4,4),
 (3,2,1,1,1,1,6,4),
 (3,2,1,1,2,-1,4,2),
 (1,-2,2,1,1,1,4,2),
 (S.Rational(3,2),S.Rational(1,2),1,1,S.Rational(1,2),1,2,2)]
for case in actual_cases:
 *args,d0,m0=case;args=tuple(map(S.Rational,args))
 kind,values,chars=constant_data(*args,d0,m0)
 expected=int(S.totient(2*d0)) if kind=='center' else signed_degree(values,d0)
 modulus=2*d0 if kind=='center' else d0
 generators=[S.exp(2*S.pi*S.I/modulus)]
 for name,a,order in chars:
  generators.append((S.exp(S.pi*S.I/order) if a<0 else 1)*abs(a)**S.Rational(1,order))
 polynomial,coefficients=S.primitive_element(generators,x)
 actual=int(S.degree(polynomial,x))
 assert actual==expected,(case,actual,expected)
 report['actual_constant_fields'].append({'coefficients':list(map(str,args)),
  'd':d0,'m':m0,'degree':actual,'primitive_polynomial':str(polynomial)})
 print('Actual constant field verified:',kind,d0,m0,actual,flush=True)

# Verify irreducibility over the rational function field itself, not at samples t=t0.
for args in arith_samples[:10]:
 b0,c0,B0,A0,k0,D0=map(S.Rational,args)
 for d0,m0 in [(1,2),(2,1),(2,2),(3,2)]:
  h=A0*x**d0+B0;tv=D0*t**m0;j=h*h-b0*h+c0
  for polynomial in [tv*j-k0*h,tv*j-k0*(b0-h)]:
   coeff,factors=S.Poly(polynomial,x,domain=S.QQ.frac_field(t)).factor_list()
   assert len(factors)==1 and factors[0][1]==1 and factors[0][0].degree()==2*d0
   report['factorization_checks']+=1

# Symbolic named normalizations and the extra nondegenerate shape locus.
q,a0,Y=S.symbols('q a0 Y')
qb=q*(q+1)/(1-a0*q);qc=q**4/((1-a0*q)*(1-a0*q*q))
M=T*T+q*(1+q)*(1-Y)*T/(1-a0*q)+q**3*(1-Y)*(1-q*Y)/((1-a0*q)*(1-a0*q*q))
assert S.cancel(M-(T*T-qb*(Y-1)*T+qc*(Y-1)*(Y-1/q)))==0
shape=(2*q+1)/(q*q*(q*q+q+1))
assert S.cancel((qb*qb-qc).subs(a0,shape))==0
assert S.cancel((1-shape*q)-(q-1)*(q+1)**2/(q*(q*q+q+1)))==0
assert S.cancel((1-shape*q*q)-q*(q-1)/(q*q+q+1))==0
report['symbolic_checks']+=4

# Check the three explicit displayed polynomial examples.
for d0 in [1,2,3,4]:
 j0=2*x**(2*d0)+5*x**d0+3;gy=1+1/j0
 U=gy*gy-3*(T+1)*gy+2*T*T+3*T+2
 p1=2*T*x**(2*d0)+(5*T-1)*x**d0+3*T-2
 p2=4*T*x**(2*d0)+(10*T+2)*x**d0+6*T+1
 assert S.cancel(j0*j0*U-p1*p2)==0
 report['symbolic_checks']+=1

report['status']='PASS'
report['runtime_seconds']=monotonic()-started
report['source_sha256']=sha256((HERE/'newton_conic_joint_groups.tex').read_bytes()).hexdigest()
report['verifier_sha256']=sha256(Path(__file__).read_bytes()).hexdigest()
report['qualification']='Finite exact checks verify algebra and group constructions; the written proofs establish all parameters and exponents.'
(HERE/'newton_conic_joint_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS',report['divisor_power_checks'],'mixed-divisor checks;',len(report['permutation_groups']),
      'arithmetic groups;',len(report['actual_constant_fields']),'actual constant fields;',
      report['factorization_checks'],'function-field irreducibility checks.',flush=True)
