#!/usr/bin/env python3
"""Independent exact audit of the factored Newton quadratic theorem.

Computes groups from explicit root permutations by Schreier--Sims, and
computes selected constant-field degrees independently with primitive
elements and exact algebraic minimal polynomials.
"""
from pathlib import Path
from math import gcd
from functools import reduce
import json
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
from sympy.polys.numberfields import primitive_element

HERE=Path(__file__).resolve().parent

def rational_valuations(c):
    c=abs(S.Rational(c))
    nn,dd=c.as_numer_denom()
    vals={p:e for p,e in S.factorint(nn).items()}
    for p,e in S.factorint(dd).items():vals[p]=vals.get(p,0)-e
    return vals

def fundamental(c):
    c=S.Rational(c)
    h=-1 if c<0 else 1
    for p,e in rational_valuations(c).items():
        if e%2:h*=p
    return int(h if h%4==1 else 4*h)

def data(d,m,kappa,C):
    kappa=S.Rational(kappa);C=S.Rational(C)
    h=gcd(d,m);N=2*d
    vals=rational_valuations(kappa)
    g=reduce(gcd,[h,*vals.values()]);H=h//g
    R=S.prod(S.Integer(p)**(e//g) for p,e in vals.items())
    DR=fundamental(R);DC=fundamental(C);DCR=fundamental(C*R)
    eps=2 if H%2==0 and N%abs(DR)==0 else 1
    if N%abs(DC)==0:
        mode='base';epsC=1
    elif H%2==0 and eps==1 and N%abs(DCR)==0:
        mode='mixed';epsC=1
    else:
        mode='independent';epsC=2
    degree=int(S.totient(N))*H//eps*epsC
    return dict(d=d,m=m,kappa=kappa,C=C,h=h,N=N,g=g,H=H,R=R,DR=DR,
                DC=DC,DCR=DCR,eps=eps,mode=mode,epsC=epsC,degree=degree)

def constants(q):
    for u in range(1,q['N']+1):
        if gcd(u,q['N'])!=1:continue
        for v in range(q['H']):
            if q['eps']==2 and (-1)**v!=int(S.kronecker_symbol(q['DR'],u)):continue
            for delta in (1,-1):
                if q['mode']=='base' and delta!=int(S.kronecker_symbol(q['DC'],u)):continue
                if q['mode']=='mixed' and delta*(-1)**v!=int(S.kronecker_symbol(q['DCR'],u)):continue
                yield u,v,delta

def root_perm(d,u,cbit,w,swap=False):
    mod=2*d
    return Permutation([(1-i if swap else i)*mod+(u*j+cbit+2*w[i])%mod
                        for i in range(2) for j in range(mod)])

basecases=[(1,1,1),(1,1,-2),(2,1,2),(2,2,1),(2,2,-1),(2,2,2),
           (2,2,S.Rational(2,3)),(3,3,2),(3,3,-3),(4,4,2),(4,4,-2),
           (4,4,3),(4,4,4),(4,4,8),(4,4,16),(6,6,2),(6,6,3),
           (6,3,S.Rational(-8,27)),(8,8,2),(8,4,3),(10,10,5)]
Cs=[S.Rational(c) for c in [1,2,3,-1,-2,6,5,S.Rational(9,4)]]
rows=[]
for d,m,kappa in basecases:
    for C in Cs:
        q=data(d,m,kappa,C)
        const=list(constants(q))
        assert len(const)==q['degree'],q
        geom=[root_perm(d,1,0,(1%d,-1%d)),
              root_perm(d,1,0,(q['h']%d,0)),root_perm(d,1,0,(0,0),True)]
        G0=PermutationGroup(geom)
        expected_geo=2*d*d//q['h']
        assert G0.order()==expected_geo,q
        assert sorted(map(len,G0.orbits()))==[2*d,2*d]
        gs=geom[:]
        sigma=int(bool(q['kappa']<0))
        for u,v,delta in const:
            cbit=int(delta==-1)
            nu=(q['g']*v+sigma*((u-1)//2))%q['h']
            w=(0,(nu-cbit)%q['h'])
            gs.append(root_perm(d,u,cbit,w))
        G=PermutationGroup(gs)
        expected=expected_geo*q['degree']
        assert G.order()==expected,(q,G.order(),expected)
        rational_square=C>0 and all(e%2==0 for e in rational_valuations(C).values())
        expected_orbits=[2*d,2*d] if rational_square else [4*d]
        orbits=sorted(map(len,G.orbits()))
        assert orbits==expected_orbits,(q,orbits,expected_orbits)
        record={k:str(v) if isinstance(v,S.Basic) else v for k,v in q.items()}
        record.update(group_order=int(G.order()),geometric_order=int(G0.order()),
                      root_orbits=orbits)
        rows.append(record)
print(f'{len(rows)} exact Newton permutation groups and irreducible-factor orbits pass.',flush=True)

# These cases test both kinds of dependent quadratic fields and the subtle
# epsilon=2 fourth-root case, where no new rational quadratic is present.
fieldcases=[(1,1,1,-1),(2,2,2,1),(2,2,2,-2),(2,2,2,3),
            (2,2,S.Rational(2,3),-6),(3,3,2,-3),(3,3,2,3),
            (4,4,2,1),(4,4,2,2),(4,4,2,3),
            (4,4,3,3),(4,4,3,6),(4,4,3,-3),(4,4,4,3),
            (4,4,-2,-1)]
fields=[]
x=S.Symbol('x')
for args in fieldcases:
    q=data(*args)
    zeta=S.exp(2*S.pi*S.I/q['N'])
    rho=q['R']**S.Rational(1,q['H'])
    poly,coeffs=primitive_element([zeta,rho,S.sqrt(q['C'])],x)
    actual=int(S.degree(poly,x))
    assert actual==q['degree'],(q,actual)
    fields.append({'parameters':list(map(str,args)),'degree':actual,
                   'primitive_coefficients':list(map(str,coeffs)),
                   'minimal_polynomial':str(poly)})
    print(f'Constant field {args}: degree {actual}, exact primitive element.',flush=True)

out={'passed':True,'group_checks':rows,'constant_field_checks':fields,
     'counts':{'permutation_groups':len(rows),'independent_constant_degrees':len(fields)},
     'limitations':'Finite exact diagnostics. Infinite statements rely on the proof.'}
(HERE/'audit_newton_joint_groups.json').write_text(json.dumps(out,indent=2)+'\n')
