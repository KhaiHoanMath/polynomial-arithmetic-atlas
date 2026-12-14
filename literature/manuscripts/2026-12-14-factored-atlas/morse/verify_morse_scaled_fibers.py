#!/usr/bin/env python3
"""Exact diagnostics for scaled Morse fibers; no floating-point tests."""
from pathlib import Path
from math import factorial
import json
import sympy as S
from sympy.polys.numberfields import galois_group

HERE=Path(__file__).resolve().parent
x,t,c,T=S.symbols('x t c T')

symbolic=[]
for d in range(2,17):
    f=x**d-x+c-T
    actual=S.discriminant(f,x)
    branch=d**d*(T-c)**(d-1)-(-1)**(d-1)*(d-1)**(d-1)
    expected=(-1)**(d*(d-1)//2+d-1)*branch
    assert S.expand(actual-expected)==0,d
    symbolic.append({'degree':d,'discriminant':str(S.factor(actual))})
print(len(symbolic),'symbolic discriminant identities passed.',flush=True)

qs=list(map(S.Rational,[2,-2,S.Rational(1,2),S.Rational(-1,2),
                       S.Rational(3,2),S.Rational(-3,2),
                       S.Rational(2,3),S.Rational(-2,3),1,-1]))
branch_rows=[]
D=S.Rational(-2,3)
n=4
for d in range(2,11):
    for q in qs:
        if abs(q)==1:cc=3
        else:
            Q=max(abs(q),1/abs(q))
            cc=max(3,int(S.ceiling((Q+1)/(Q-1))))
        for cval in [cc,-cc]:
            for s in [1,4]:
                levels=list(dict.fromkeys(D*q**j for j in range(n)))
                polys=[]
                for delta in levels:
                    pp=S.Poly(d**d*(delta*t**s-cval)**(d-1)
                              -(-1)**(d-1)*(d-1)**(d-1),t,domain=S.QQ)
                    assert pp.degree()==s*(d-1)
                    assert pp.eval(0)!=0
                    assert S.gcd(pp,pp.diff()).degree()==0
                    polys.append(pp)
                for i in range(len(polys)):
                    for j in range(i):
                        assert S.gcd(polys[i],polys[j]).degree()==0,(d,q,cval,s,i,j)
                expected_r=1 if q==1 else (min(n,2) if q==-1 else n)
                assert len(levels)==expected_r
                branch_rows.append({'d':d,'q':str(q),'c':cval,'s':s,
                                    'D':str(D),'n':n,'distinct_levels':len(levels),
                                    'each_branch_degree':s*(d-1)})
print(len(branch_rows),'exact scaled-branch and power tests passed.',flush=True)

# The strengthened theorem removes every modulus bound. Check small
# coefficients, bases near 1, and the exact odd-polynomial overlap.
small_rows=[]
for d in range(2,11):
    for q in map(S.Rational,[S.Rational(3,2),S.Rational(-3,2),
                            S.Rational(11,10),S.Rational(-11,10),1,-1]):
        for cval in [S.Rational(0),S.Rational(1,7),S.Rational(1,4)]:
            if d==2 and cval==S.Rational(1,4):continue
            for s in [1,4]:
                levels=list(dict.fromkeys(D*q**j for j in range(n)))
                polys=[S.Poly(d**d*(delta*t**s-cval)**(d-1)
                              -(-1)**(d-1)*(d-1)**(d-1),t,domain=S.QQ)
                       for delta in levels]
                overlaps=[]
                for pp in polys:
                    assert pp.eval(0)!=0
                    assert S.gcd(pp,pp.diff()).degree()==0
                for i in range(len(polys)):
                    for j in range(i):
                        shared=(cval==0 and d%2==1 and levels[i]==-levels[j])
                        degree=S.gcd(polys[i],polys[j]).degree()
                        assert degree==(s*(d-1) if shared else 0),(d,q,cval,s,i,j,degree)
                        if shared:
                            assert polys[i].monic()==polys[j].monic()
                            assert S.expand((-x)**d-(-x)+(x**d-x))==0
                            overlaps.append([i,j])
                small_rows.append({'d':d,'q':str(q),'c':str(cval),'s':s,
                                   'distinct_levels':len(levels),'equal_branch_pairs':overlaps})
print(len(small_rows),'small-coefficient and shared-field checks passed.',flush=True)

mobius=[]
H=(2*x+1)/(x+1)
for d in range(2,7):
    for delta in [S.Rational(1),S.Rational(-2,3)]:
        cleared=S.cancel((x+1)**d*(H**d-H+3-delta*t**3))
        num,den=S.fraction(cleared)
        assert not den.has(x,t)
        pp=S.Poly(num,x)
        assert pp.degree()==d
        assert S.expand(pp.eval(-1))!=0
        mobius.append({'d':d,'delta':str(delta),'degree_after_clearing':pp.degree(),
                       'value_at_source_pole':str(pp.eval(-1))})
print(len(mobius),'source fractional-linear identities passed.',flush=True)

def rational_square(v):
    v=S.Rational(v)
    if v<0:return False
    nn,dd=v.as_numer_denom()
    return S.integer_nthroot(int(nn),2)[1] and S.integer_nthroot(int(dd),2)[1]

# In particular check the j=0 singleton convention, and both parities
# of the quadratic-square boundary by direct rational factorization.
boundary=[]
for n0,s0,q0,D0 in [(1,2,3,2),(1,1,3,2),(4,2,2,2),(4,2,-1,-1),
                    (4,1,-1,2),(4,1,4,2),(4,4,S.Rational(1,4),1),
                    (4,2,S.Rational(3,2),S.Rational(6,5))]:
    q0=S.Rational(q0);D0=S.Rational(D0);all_degrees=[]
    for j in range(n0):
        delta=D0*q0**j
        pp=(x-S.Rational(1,2))**2-delta*t**s0
        factors=S.factor_list(pp,x)[1]
        degrees=sorted(int(S.degree(ff,x)) for ff,ee in factors for _ in range(ee))
        expected=[1,1] if s0%2==0 and rational_square(delta) else [2]
        assert degrees==expected
        all_degrees.append(degrees)
    boundary.append({'n':n0,'s':s0,'q':str(q0),'D':str(D0),
                     'rational_factor_degrees_by_index_j':all_degrees})
print(len(boundary),'quadratic-square boundary factorization checks passed.',flush=True)

specializations=[]
for d in range(2,7):
    records=[];discs=[]
    for constant in [2,1]:
        pp=S.Poly(x**d-x+constant,x)
        assert pp.is_irreducible
        group,in_alternating=galois_group(pp,x,max_tries=100)
        assert group.order()==factorial(d),(d,constant,group.order())
        delta=S.discriminant(pp.as_expr(),x)
        assert not rational_square(delta)
        records.append({'polynomial':str(pp.as_expr()),'order':int(group.order()),
                        'alternating':bool(in_alternating),'discriminant':str(delta)})
        discs.append(delta)
    assert not rational_square(discs[0]/discs[1])
    specializations.append({'degree':d,'polynomials':records,
                            'distinct_quadratic_discriminant_fields':True,
                            'joint_specialized_group_order':factorial(d)**2,
                            'field_disjointness_reason':
                            'Every nontrivial quotient of S_d for 2<=d<=6 has a C2 quotient; '
                            'its quadratic field is the discriminant field. These two fields differ.'})
    print('Actual specialized Galois groups',d,'joint order',factorial(d)**2,flush=True)

out={'passed':True,'symbolic_discriminants':symbolic,'branch_tests':branch_rows,
     'small_coefficient_branch_tests':small_rows,'quadratic_square_boundary':boundary,
     'mobius_tests':mobius,'specialized_galois_groups':specializations,
     'counts':{'symbolic_discriminants':len(symbolic),'branch_tests':len(branch_rows),
               'small_coefficient_tests':len(small_rows),'quadratic_boundary_checks':len(boundary),
               'mobius_tests':len(mobius),'actual_specialized_pairs':len(specializations)},
     'limitations':'Finite exact diagnostics. Full function-field statements rely on the manuscript proof.'}
(HERE/'morse_scaled_fibers_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
