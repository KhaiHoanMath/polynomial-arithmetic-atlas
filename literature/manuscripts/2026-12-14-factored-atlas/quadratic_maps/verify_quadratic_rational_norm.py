#!/usr/bin/env python3
"""Exact targeted checks for the rational full-orbit quadratic extension."""
from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path
import hashlib,json,time
import sympy as S

BASE=Path(__file__).resolve().parent
x,z,t,q=S.symbols('x z t q')
checks=Counter();started=time.monotonic()
def check(ok,name,context=None):
    assert ok,(name,context)
    checks[name]+=1

maps=[
 ('opposite_nonsplit',x*x-2,x,2,S.Integer(1),z*z+8),
 ('third_ratio',12*x*x+28*x+14,4*x*x-7,3,S.Integer(112),z*z-z+1),
 ('fourth_ratio',12*x*x+20*x+5,4*x*x-5,4,S.Integer(80),z*z-2*z+2),
 ('sixth_ratio',16*x*x+28*x+7,4*x*x-7,6,S.Integer(112),z*z-3*z+3),
 ('no_cycle',4*x*x+4*x,4*x*x+1,None,S.Integer(-16),z*z-z-1),
]

for name,U,V,L,kappa,P in maps:
    check(S.degree(S.gcd(U,V),x)==0,'map_coprime',name)
    check(S.expand(S.discriminant(U-z*V,x)-kappa*P)==0,'exact_discriminant',name)
    orders=(L,2*L,5) if L else (3,4,5)
    for ell in orders:
        for s in (1,2):
            W=t**s*V;fac=[]
            for a in S.divisors(ell):
                C=S.Poly(S.cyclotomic_poly(a,z),z)
                Cuv=S.expand(sum(coef*U**mon[0]*W**(C.degree()-mon[0]) for mon,coef in C.terms()))
                pp=S.Poly(Cuv,x,domain=S.QQ.frac_field(t))
                _,ff=S.factor_list(pp)
                check(len(ff)==1 and ff[0][1]==1 and ff[0][0].degree()==2*S.totient(a),
                      'rational_cyclotomic_factor_irreducibility',(name,ell,s,a))
                fac.append(Cuv)
            check(S.expand(S.prod(fac)-U**ell+W**ell)==0,
                  'full_orbit_factorization_identity',(name,ell,s))

    if not L:
        continue
    for ell in (L,2*L):
        phi=S.Poly(S.cyclotomic_poly(ell,q),q)
        def red(p):
            return S.Poly(S.expand(p),q).rem(phi).as_expr().expand()
        h=ell//L
        cycles=[tuple(a+k*h for k in range(L)) for a in range(h)]
        if L>2:
            trace=-S.Poly(P,z).coeff_monomial(z)
            b1=red(trace*S.invert(1+q**h,phi.as_expr(),q))
            check(red(P.subs(z,b1))==0,'cyclotomic_branch_value',name)
        Qs={}
        for E in cycles:
            if L==2:
                b1sq=-P.subs(z,0)
                QE=red(z*z-b1sq*q**((-2*E[0])%ell))
            else:
                QE=S.Integer(1)
                for j in E:
                    QE=red(QE*(z-b1*q**((-j)%ell)))
            Qs[frozenset(E)]=QE
            radprod=S.Integer(1)
            for j in E:
                rad=red(kappa*P.subs(z,q**j*z)*q**((-2*j)%ell))
                radprod=red(radprod*rad)
            check(red(radprod-kappa**L*QE**2)==0,
                  'normalized_cycle_norm_identity',(name,ell,E))
        for a in range(ell):
            if gcd(a,ell)!=1:
                continue
            for E in cycles:
                target=frozenset((a*j)%ell for j in E)
                check(target in Qs,'cyclotomic_cycle_set_invariance',(name,ell,a,E))
                check(red(Qs[frozenset(E)].subs(q,q**a)-Qs[target])==0,
                      'monic_cycle_exact_descent',(name,ell,a,E))

for L in range(1,65):
    check((S.totient(L)<=2)==(L in (1,2,3,4,6)),
          'quadratic_root_unity_orders',L)

# Explicit nonsplit rational example: the odd norm creates sqrt(7).
phi=S.Poly(q*q+q+1,q)
def red3(p):return S.Poly(S.expand(p),q).rem(phi).as_expr().expand()
Delta=lambda Z:112*(Z*Z-Z+1)
prodD=S.Integer(1)
for j in range(3):prodD=red3(prodD*Delta(q**j*z))
check(red3(prodD-7*(448*(z**3+1))**2)==0,'explicit_sqrt7_norm')

def perm(ell,a,bits):
    return tuple(2*((a*j)%ell)+(e+bits[j])%2 for j in range(ell) for e in range(2))
def compose(p,r):return tuple(p[r[j]] for j in range(len(p)))
for ell in (3,6):
    h=ell//3;cycles=[tuple(a+k*h for k in range(3)) for a in range(h)]
    allbits=[v for v in product(range(2),repeat=ell)
             if len({sum(v[j] for j in E)%2 for E in cycles})==1]
    group={perm(ell,a,v) for a in range(ell) if gcd(a,ell)==1 for v in allbits}
    geo={perm(ell,1,v) for v in allbits if all(sum(v[j] for j in E)%2==0 for E in cycles)}
    expected=2**(ell-h)*2*int(S.totient(ell))
    check(len(group)==expected and len(geo)==2**(ell-h),'explicit_arithmetic_group_order',ell)
    for p in group:
        for r in group:
            check(compose(p,r) in group,'explicit_arithmetic_permutation_closure',ell)

# The odd/even full-orbit boundary, including a non-affine rational source.
for ell in range(1,7):
    for s in range(1,7):
        for c0 in (S.Integer(1),S.Integer(2),S.Integer(-3)):
            N=2*ell;g0=gcd(2,s);f=2//g0;g=ell*g0
            _,cf=S.factor_list(z**g-c0**ell,z)
            expected=sorted(f*S.degree(p,z) for p,m in cf for _ in range(m))
            for L1,L0 in ((x,S.Integer(1)),(x+1,x-2)):
                P=S.Poly(S.expand(L1**N-c0**ell*t**(s*ell)*L0**N),x,domain=S.QQ.frac_field(t))
                _,ff=S.factor_list(P)
                observed=sorted(p.degree() for p,m in ff for _ in range(m))
                check(observed==expected,'boundary_exact_factor_degrees',(ell,s,c0,L1,L0))

result={'status':'PASS','checks':dict(checks),'total_checks':sum(checks.values()),
        'runtime_seconds':round(time.monotonic()-started,3),
        'proofs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in
                  (BASE/'quadratic_rational_norm_chapter.tex',BASE/'quadratic_zero_shape_chapter.tex')},
        'qualification':'Targeted exact checks of the added full-orbit descent; infinite ranges use the proofs.'}
(BASE/'quadratic_rational_norm_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
