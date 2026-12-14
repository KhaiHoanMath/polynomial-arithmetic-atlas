#!/usr/bin/env python3
"""Targeted exact checks for the extremal-branch Morse theorem."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S

HERE=Path(__file__).resolve().parent
x,t,T=S.symbols('x t T')
cases=[]
for c in [6,2]:
    G=x**3-3*x+c
    assert S.expand(S.diff(G,x)-3*(x-1)*(x+1))==0
    critical=sorted([G.subs(x,-1),G.subs(x,1)])
    assert critical==([4,8] if c==6 else [0,4])
    disc=S.factor(S.discriminant(G-T,x))
    assert S.expand(disc+27*((T-c)**2-4))==0
    for exponent in [1,2,3,6]:
        prior=[];steps=[]
        for j in range(4):
            delta=S.Integer(2)**j
            discriminant=S.Poly(disc.subs(T,delta*t**exponent),t)
            private=S.Poly(delta*t**exponent-4,t)
            assert private.eval(0)!=0
            assert S.gcd(private,private.diff()).degree()==0
            assert S.rem(discriminant,private).is_zero
            assert S.gcd(discriminant,private**2).monic()==private.monic()
            assert all(S.gcd(private,previous).degree()==0 for previous in prior)
            overlaps=[i for i,previous in enumerate(prior)
                      if S.gcd(discriminant,previous).degree()>0]
            steps.append({'level':str(delta),'private_simple_factor':str(private.as_expr()),
                          'earlier_discriminant_overlap_indices':overlaps})
            prior.append(discriminant)
        if c==6:assert steps[1]['earlier_discriminant_overlap_indices']==[0]
        else:assert all(pp.eval(0)==0 for pp in prior)
        cases.append({'polynomial':str(G),'critical_values':list(map(str,critical)),
                      'parameter_power':exponent,'steps':steps,
                      'zero_inertia_after_power':'transposition' if c==2 and exponent%2 else
                          ('trivial' if c==2 else 'unramified already')})

U=x**3+x;V=x**2+2
critical_numerator=S.expand(S.diff(U,x)*V-U*S.diff(V,x))
assert critical_numerator==x**4+5*x**2+2
assert S.gcd(U,V)==1
assert S.gcd(critical_numerator,S.diff(critical_numerator,x))==1
assert S.gcd(critical_numerator,V)==1
branch=S.Poly(S.discriminant(U-T*V,x),T)
assert branch.as_expr()==-8*T**4-71*T**2-4
assert S.gcd(branch,branch.diff()).degree()==0
assert branch.eval(0)!=0
assert S.gcd(V,S.diff(V,x))==1
assert S.degree(U,x)-S.degree(V,x)==1
rational_example={'numerator':str(U),'denominator':str(V),
    'critical_numerator':str(critical_numerator),'branch_polynomial':str(branch.as_expr()),
    'finite_branch_values_simple_and_nonzero':True,'all_poles_unramified':True}

out={'passed':True,'case_count':len(cases),'private_branch_steps':sum(len(c['steps']) for c in cases),
     'rational_map_example':rational_example,
     'cases':cases,'manuscript_sha256':sha256((HERE/'morse_scaled_fibers.tex').read_bytes()).hexdigest(),
     'scope':'Exact discriminant and private-branch diagnostics only. The manuscript proves the full unbounded theorem.'}
(HERE/'morse_extremal_branch_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({key:out[key] for key in ['passed','case_count','private_branch_steps']},indent=2))
