#!/usr/bin/env python3
"""Independent bounded exact replay of the proved integer classification."""
import json
from pathlib import Path
import sympy as s

X=s.symbols('X')

def normalized(factors):
    return sorted((tuple(s.Poly(f,X).all_coeffs()), int(e)) for f,e in factors)

def predicted_quartic(a):
    if a==0:
        return [(X*X+1,2)]
    if a==4:
        return [(X-1,1),(X**3-3*X*X-X-1,1)]
    if a==-4:
        return [(X+1,1),(X**3+3*X*X-X+1,1)]
    return [((X*X+1)**2-a*X**3,1)]

def predicted_octic(a):
    if a==0:
        return [(X**4+1,2)]
    if a==4:
        return [(X-1,1),(X+1,1),(X**3-X*X-X-1,1),(X**3+X*X-X+1,1)]
    if a==-4:
        return [(X*X+1,1),(X**6+3*X**4-X*X+1,1)]
    if a>0 and s.integer_nthroot(a,2)[1]:
        h=s.integer_nthroot(a,2)[0]
        return [(X**4+h*X**3+1,1),(X**4-h*X**3+1,1)]
    w=1
    while w**6-4*w*w<=a:
        if w**6-4*w*w==a:
            g=X**4+w**3*X**3+2*w*w*X*X+2*w*X+1
            return [(g,1),(g.subs(X,-X),1)]
        w+=1
    return [((X**4+1)**2-a*X**6,1)]

counts={'quartic':0,'octic':0}
reducible={'quartic':[],'octic':[]}
for a in range(-500,501):
    for name, poly, expected in [
        ('quartic',(X*X+1)**2-a*X**3,predicted_quartic(a)),
        ('octic',(X**4+1)**2-a*X**6,predicted_octic(a))]:
        coeff,actual=s.factor_list(poly,X)
        assert coeff==1
        assert normalized(actual)==normalized(expected),(a,name,actual,expected)
        assert s.expand(s.prod(f**e for f,e in expected)-poly)==0
        counts[name]+=1
        if sum(e for f,e in actual)>1:
            reducible[name].append(a)

result={
    'status':'PASS',
    'integer_parameter_range':[-500,500],
    'complete_factorization_checks':counts,
    'exact_product_checks':sum(counts.values()),
    'reducible_parameters_in_range':reducible,
    'scope':'Bounded independent verification only; the manuscript proves every integer parameter.'
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
