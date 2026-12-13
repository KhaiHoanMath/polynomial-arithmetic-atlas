#!/usr/bin/env python3
import itertools, math, random, json
from pathlib import Path
import sympy as S
R=random.Random(821335)
def units(n): return [a for a in range(1,n+1) if math.gcd(a,n)==1]
def lcm(*x): return math.lcm(*x)
def chi(w): return 0 if w%3==1 else 1

def typeI(g,h,kap,n,e,arith=True):
    if g%2:
        dd=math.gcd(g,kap); ll=g
        return {(w%g,t) for w in units(ll) if arith or w==1 for t in itertools.product(range(g),repeat=h) if sum(t)%dd==0},ll
    m=g//2; dd=math.gcd(m,kap//2); r=m//dd; ds=2*dd
    ll=lcm(g,3) if n%2==0 or r%2==0 else g
    out=set()
    for w in units(ll):
      if not arith and w!=1:continue
      for t in itertools.product(range(g),repeat=h):
        z=t[0]%2
        if any(a%2!=z for a in t):continue
        v=sum(t)-e*(w-1)
        if v%ds:continue
        if n%2==0 and z!=chi(w):continue
        if n%2 and r%2==0 and (z+v//ds)%2!=chi(w):continue
        out.add((w%g,t))
    return out,ll

def typeII(g,h,k0,eta,eps,arith=True):
    dd=math.gcd(g,k0); r=g//dd; ee=(1-eta)//2
    if eps==0:ll=lcm(g,3,2*dd if ee else 1)
    elif r%2:ll=lcm(g,2*dd if ee else 1)
    else:ll=lcm(g,3,4*dd if ee else 1)
    out=set()
    bysum={s:[] for s in range(g)}
    for t in itertools.product(range(g),repeat=h):bysum[sum(t)%g].append(t)
    for w in units(ll):
      if not arith and w!=1:continue
      shift=(w-1)//2 if ee else 0
      for tau in range(2):
        if eps==0 and tau!=chi(w):continue
        for ss in range(g):
          if eps and r%2==0:
            if (ss-shift-dd*(tau+chi(w)))%(2*dd):continue
          elif (ss-shift)%dd:continue
          for t in bysum[ss]:
            for v in bysum[ss]:out.add((w%g,tau,t,v))
    return out,ll

def verify_closure1(group):
    ar=list(group);g=max(1,len(set(x for _,t in ar for x in t)))
    # g is passed from global below instead; coordinate support can be smaller.

def composeI(a,b,g):
    w,t=a;v,s=b
    return (w*v%g,tuple((w*y+x)%g for x,y in zip(t,s)))
def composeII(a,b,g):
    w,tau,t,u=a;v,sig,s,q=b
    aa=(t,u);bb=(s,q)
    cc=tuple(tuple((w*y+x)%g for x,y in zip(aa[(i+sig)%2],bb[i])) for i in range(2))
    return (w*v%g,(tau+sig)%2,*cc)
def closure(group,g,fun):
    arr=list(group)
    for _ in range(min(2000,len(arr)**2)):
      assert fun(R.choice(arr),R.choice(arr),g) in group

# Exact identities and discriminants.
u=S.symbols('u');p,s=S.symbols('p s');phi=(3*u-1)/(u-1)
T,q=S.symbols('T q')
R4=1+q*(3+4*q+3*q*q)*T+q**4*T*T
C4=sum(T**sum(pp[i]>pp[i+1] for i in range(3))*q**sum(i+1 for i in range(3) if pp[i]>pp[i+1]) for pp in itertools.permutations(range(4)))
identities={
 'Carlitz index-four factorization':S.expand(C4-(1+q*q*T)*R4)==0,
 'rational parametrization':S.cancel(R4.subs({q:phi/(3*u),T:-9*u**3/phi}))==0,
 'phi reciprocal':S.cancel(phi.subs(u,1/(3*u))-3/phi)==0,
 'theta involution':S.cancel((phi/3).subs(u,phi/3)-u)==0,
 'critical numerator':S.expand(S.cancel((-s/u+p*S.diff(phi,u)/phi)*u*(u-1)*(3*u-1))+3*s*u**2-(-2*p+4*s)*u+s)==0,
 'critical discriminant':S.expand(S.discriminant(3*s*u*u+(2*p-4*s)*u+s,u)-4*(p*p-4*p*s+s*s))==0,
 'exception 2,1':S.rem(S.together(phi**2/u+S.Rational(9,2)*(u+1)).as_numer_denom()[0],3*u*u+1,u)==0,
}
assert all(identities.values()),identities
checks=[]
for g in range(1,7):
 for h in (2,4):
  for kap in (-4,-2,0,2,6):
   for n in (0,1):
    for e in (0,1):
      geom,ll=typeI(g,h,kap,n,e,False)
      ar,_=typeI(g,h,kap,n,e,True)
      if g%2: expected=g**h//math.gcd(g,kap)
      else:
        m=g//2;dd=math.gcd(m,kap//2);r=m//dd
        expected=m**h//dd*(2 if n%2 and r%2 else 1)
      assert len(geom)==expected,(g,h,kap,n,e,len(geom),expected)
      assert len(ar)==expected*int(S.totient(ll)),(g,h,kap,n,e,len(ar),expected,ll)
      closure(ar,g,composeI)
      # Compare with annihilator of every proposed relation vector.
      rels=set()
      if g%2:
       rels={(r,)*h for r in range(g) if kap*r%g==0}
      else:
       m=g//2
       for r0 in range(g):
        for ee in itertools.product(range(2),repeat=h):
         if (kap*r0-n*m*sum(ee))%g==0:rels.add(tuple((r0+m*x)%g for x in ee))
      annih={t for t in itertools.product(range(g),repeat=h) if all(sum(a*b for a,b in zip(t,ee))%g==0 for ee in rels)}
      assert annih=={t for w,t in geom},(g,h,kap,n,e)
      checks.append(['I',g,h,kap,n,e,len(geom),len(ar)])
for g in range(1,5):
 for h in (1,3): # h1 here tests the abstract equal-norm formulas, not boundary theorem
  for k0 in (-2,-1,0,1,2):
   for eta in (-1,1):
    for eps in (0,1):
     geom,ll=typeII(g,h,k0,eta,eps,False)
     ar,_=typeII(g,h,k0,eta,eps,True)
     dd=math.gcd(g,k0);r=g//dd
     expected=g**(2*h-1)//dd*(2 if eps and r%2 else 1)
     assert len(geom)==expected,(g,h,k0,eta,eps,len(geom),expected)
     if eps and r%2==0:
      cd=int(S.totient(g))*(1 if (g%3==0 and (eta==1 or r%4==0)) else 2)
     else:cd=int(S.totient(ll))
     assert len(ar)==expected*cd,(g,h,k0,eta,eps,len(ar),expected,cd)
     closure(ar,g,composeII)
     checks.append(['II',g,h,k0,eta,eps,len(geom),len(ar)])
result={'exact_identities':identities,'permutation_cases_checked':len(checks),'checks':checks}
Path(__file__).with_name('carlitz4_verification.json').write_text(json.dumps(result,indent=2))
print(json.dumps({'exact_identities':identities,'permutation_cases_checked':len(checks),'all_closure_order_and_relation_checks_passed':True},indent=2))
