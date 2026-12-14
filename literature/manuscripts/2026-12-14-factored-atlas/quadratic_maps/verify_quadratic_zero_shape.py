#!/usr/bin/env python3
"""Exact independent checks for quadratic rational big-q-Laguerre pullbacks.

No floating point calculations and no numerical Galois-group heuristics are used.
Run with Python >=3.10 and SymPy >=1.12. Outputs a compact JSON audit.
The infinite-range proof is in quadratic_zero_shape_chapter.tex.
"""
from __future__ import annotations
from pathlib import Path
from collections import Counter
from math import gcd
import hashlib,json,time
import sympy as S

HERE=Path(__file__).resolve().parent
x,t,z,a,w=S.symbols('x t z a w')
checks=Counter(); details={}
started=time.time()

def check(condition,category,context=None):
    if not condition:raise AssertionError((category,context))
    checks[category]+=1

# Gaussian elimination over F_2 on arbitrary bit columns; no graph formulas.
def bitrank(columns):
    pivots={}
    for col in columns:
        while col:
            bit=col.bit_length()-1
            if bit in pivots:col^=pivots[bit]
            else:pivots[bit]=col;break
    return len(pivots)

# Every partial geometric progression in all cyclic cases up to order 96.
# The column for j joins j to j-h in Z/ellZ.
for ell in range(2,97):
    for h in range(1,ell):
        d=gcd(ell,h);L=ell//d;pivots={};cols=[]
        for r in range(1,ell+1):
            col=(1<<(r%ell))^(1<<((r-h)%ell));cols.append(col)
            v=col
            while v:
                bit=v.bit_length()-1
                if bit in pivots:v^=pivots[bit]
                else:pivots[bit]=v;break
            c=max(0,r-ell+d)
            expected=min(r,ell-d)
            check(len(pivots)==expected,'cyclic_incidence_rank',(ell,h,r))
            cycles=[list(range(j,ell+1,d)) for j in range(1,c+1)]
            check(all(max(E)<=r and len(E)==L for E in cycles),
                  'cycle_supports',(ell,h,r))
            rels=[sum(1<<(j-1) for j in E) for E in cycles]
            check(bitrank(rels)==c,'cycle_relations_independent',(ell,h,r))
            for E in cycles:
                v=0
                for j in E:v^=cols[j-1]
                check(v==0,'cycle_relations_annihilate',(ell,h,r,E))

# Infinite-order collision chains, including negative steps, checked directly.
for n in range(1,97):
    for h in range(-24,25):
        if not h:continue
        vertices=sorted(set(range(1,n+1))|{j-h for j in range(1,n+1)})
        ix={v:i for i,v in enumerate(vertices)}
        cols=[(1<<ix[j])^(1<<ix[j-h]) for j in range(1,n+1)]
        check(bitrank(cols)==n,'nontorsion_chain_rank',(n,h))

# Symbolic discriminant identity for arbitrary quadratic U,V.
u2,u1,u0,v2,v1,v0,c=S.symbols('u2 u1 u0 v2 v1 v0 c')
U=u2*x*x+u1*x+u0;V=v2*x*x+v1*x+v0
Delta=(u1-z*v1)**2-4*(u2-z*v2)*(u0-z*v0)
check(S.expand(S.discriminant(U-c*t**3*V,x)-Delta.subs(z,c*t**3))==0,
      'symbolic_discriminant')

# Independent finite-series definition of big q-Laguerre at b=0.
# Multiply by (a q;q)_n before summing, avoiding any cancellation heuristic.
for q in (S.Rational(2,3),S.Rational(3,2),S.Rational(-2,3)):
    for n in range(1,10):
        value=0
        for k in range(n+1):
            coefficient=q**k
            for i in range(k):coefficient*=(1-q**(-n+i))/(1-q**(i+1))
            lower=S.prod(1-a*q**j for j in range(k+1,n+1))
            upper=S.prod(1-x*q**j for j in range(k))
            value+=coefficient*lower*upper
        wanted=S.prod(x-a*q**j for j in range(1,n+1))
        check(S.Poly(S.expand(value-wanted),x,a).is_zero,
              'hypergeometric_zero_shape_identity',(q,n))

# Rational square-class vectors from exact irreducible factorization.
def rational_constant_keys(c):
    c=S.Rational(c);out=set()
    if c<0:out.add(('constant',-1))
    for p,e in S.factorint(abs(c.p)).items():
        if e%2:out.symmetric_difference_update({('constant',int(p))})
    for p,e in S.factorint(c.q).items():
        if e%2:out.symmetric_difference_update({('constant',int(p))})
    return out

def squareclass_keys(poly):
    content,factors=S.factor_list(S.Poly(poly,t,domain=S.QQ))
    const=S.Rational(content);geometric=set()
    for P,e in factors:
        lead=P.LC();const*=lead**e;monic=P.monic()
        if e%2:geometric.add(('polynomial',tuple(map(str,monic.all_coeffs()))))
    return geometric,geometric|rational_constant_keys(const)

def keys_rank(vectors):
    labels=sorted(set().union(*vectors),key=repr)
    index={v:i for i,v in enumerate(labels)}
    return bitrank([sum(1<<index[v] for v in vec) for vec in vectors])

def is_qsquare(c):
    c=S.Rational(c)
    return c>=0 and S.integer_nthroot(int(c.p),2)[1] and S.integer_nthroot(int(c.q),2)[1]

maps=[
 ('power',x*x,S.Integer(1)),
 ('mobius_power',(x+1)**2,(x-1)**2),
 ('shifted_polynomial',x*x+1,S.Integer(1)),
 ('inverse_shifted',S.Integer(1),x*x+1),
 ('two_finite_chain',x*x-2,x*x-1),
 ('symmetric_branch',(x*x+1),x),
 ('inverse_symmetric',x,x*x+1),
 ('nonmonic',2*x*x+x+3,x*x+2*x+2),
 ('linear_numerator',3*x+2,2*x*x+x+1),
 ('zero_finite',x*x,x*x-1),
]
examples=[]
for name,U,V in maps:
    check(S.gcd(U,V)==1,'map_coprimeness',name)
    Delta=S.Poly(S.discriminant(U-z*V,x),z)
    check(Delta.degree() in (1,2) and S.gcd(Delta,Delta.diff()).degree()==0,
          'map_branch_classification',name)
    special=Delta.degree()==1 and Delta.eval(0)==0
    for q in (S.Integer(2),S.Integer(-2),S.Rational(1,2),S.Integer(4),S.Integer(-1),S.Integer(1)):
      ell=1 if q==1 else (2 if q==-1 else None)
      for D in (S.Integer(1),S.Integer(3)):
       for n in range(1,6):
        r=min(n,ell) if ell else n
        for s in range(1,5):
            djs=[Delta.as_expr().subs(z,D*q**j*t**s) for j in range(1,r+1)]
            vectors=[squareclass_keys(dj) for dj in djs]
            gr=keys_rank([u for u,v in vectors]);ar=keys_rank([v for u,v in vectors])
            if special:
                lam=Delta.coeff_monomial(z);ac=lam*D*q
                if s%2:
                    predicted_geo=1
                    predicted_ar=1+(int(not is_qsquare(q)) if r>=2 else 0)
                else:
                    predicted_geo=0
                    predicted_ar=keys_rank([rational_constant_keys(ac)]+([rational_constant_keys(q)] if r>=2 else []))
            else:
                # Over Q the only torsion q with r>=2 is -1; a cycle occurs
                # iff the branch roots are opposite, i.e. Delta's linear term is zero.
                cycle=(q==-1 and r==2 and Delta.degree()==2 and Delta.coeff_monomial(z)==0 and Delta.eval(0)!=0)
                predicted_geo=r-int(cycle);predicted_ar=predicted_geo
            context=(name,str(q),str(D),n,s)
            check(gr==predicted_geo,'rational_geometric_squareclass_rank',context)
            check(ar==predicted_ar,'rational_arithmetic_squareclass_rank',context)
            # A factor is reducible exactly when its own square-class vector vanishes.
            # Test actual quadratic factorization independently of the discriminant test.
            for j,(_,vec) in enumerate(vectors,1):
                f=S.Poly(U-D*q**j*t**s*V,x,domain=S.QQ.frac_field(t))
                fac=f.factor_list()[1]
                degrees=sorted(P.degree() for P,e in fac for _ in range(e))
                check(degrees==([1,1] if not vec else [2]),'rational_factor_orbits',(context,j))
            if n==3 and s==2 and D==3:examples.append({'map':name,'q':str(q),'n':n,'s':s,'geometric_rank':gr,'arithmetic_rank':ar})

# Repeated-factor multiplicities: direct residues versus the floor formula.
for ell in range(1,33):
 for n in range(1,129):
    count=Counter((j-1)%ell+1 for j in range(1,n+1))
    r=min(n,ell)
    expected={j:1+(n-j)//ell for j in range(1,r+1)}
    check(dict(count)==expected,'multiplicity_formula',(ell,n))

# Odd-cycle constant identities in Q(omega), omega^2+omega+1=0.
def reduce_omega(expr):
    return S.Poly(S.expand(expr),w).rem(S.Poly(w*w+w+1,w)).as_expr().expand()

omega=w
for s in range(1,6):
    ds=[reduce_omega(8*(omega**j*t**s-1)*(omega**j*t**s-omega)) for j in range(1,4)]
    check(reduce_omega(S.prod(ds)-512*(t**(3*s)-1)**2)==0,
          'odd_cycle_constant_identity',s)
    # q=-omega^2 has order 6 and q^2=omega in the quotient.
    q6=-omega**2
    ds6=[reduce_omega(8*(q6**j*t**s-1)*(q6**j*t**s-omega)) for j in range(1,7)]
    odd=reduce_omega(S.prod(ds6[j-1] for j in (1,3,5)))
    even=reduce_omega(S.prod(ds6[j-1] for j in (2,4,6)))
    # Each product has the same nonsquare constant class 2.
    check(reduce_omega(odd-512*(t**(3*s)+1)**2)==0,
          'two_cycle_odd_constant_identity',s)
    check(reduce_omega(even-512*(t**(3*s)-1)**2)==0,
          'two_cycle_even_constant_identity',s)

summary={'result':'PASS','proof':'quadratic_zero_shape_chapter.tex',
 'checks':dict(checks),'total_checks':sum(checks.values()),
 'arithmetic_examples':examples,'elapsed_seconds':round(time.time()-started,3),
 'scope':'Finite exact checks support formulas; infinite and arbitrary-field results use the written proofs.',
 'versions':{'sympy':S.__version__},
 'sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),HERE/'quadratic_zero_shape_chapter.tex']}}
(HERE/'quadratic_verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:summary[k] for k in ('result','checks','total_checks','elapsed_seconds')},indent=2))
