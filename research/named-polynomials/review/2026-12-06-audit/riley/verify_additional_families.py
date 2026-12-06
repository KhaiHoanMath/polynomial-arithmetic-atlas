#!/usr/bin/env python3
"""Exact finite checks supporting the independently audited family notes.

This is not a replacement for the all-degree proofs in additional-family-audit.md.
"""
import json
from pathlib import Path
import sympy as S

x, u, v, t, alpha = S.symbols('x u v t alpha')

def heat(p):
    terms = []
    for (degree,), coefficient in S.Poly(p, x).terms():
        for k in range(degree//2+1):
            terms.append(coefficient*(-1)**k*S.factorial(degree)
                         /(4**k*S.factorial(k)*S.factorial(degree-2*k))
                         *x**(degree-2*k))
    return S.expand(sum(terms))

def h(n):
    return S.Poly(heat(x**n), x, domain=S.QQ)

record = {'heat_raising': [], 'hermite_ratio': [], 'balanced': [],
          'chihara_coefficients': []}

indices = [(1,1),(1,2),(2,1),(2,2),(2,3),(3,2),(1,1,1),(1,2,1),(2,2,2)]
for ns in indices:
    aa = S.symbols('a0:'+str(len(ns)))
    product = S.prod((x-a)**n for a,n in zip(aa,ns))
    direct = heat(product)
    raised = S.Integer(1)
    for a,n in zip(aa,ns):
        for _ in range(n):
            raised = S.expand((x-a)*raised-S.diff(raised,x)/2)
    assert S.expand(direct-raised) == 0
    assert S.expand(direct.subs(dict.fromkeys(aa,0))-h(sum(ns)).as_expr()) == 0
    record['heat_raising'].append(list(ns))
print('Passed heat/raising identities.', flush=True)

for n in range(2,31):
    p, q = h(n), h(n-1)
    assert S.gcd(p,q).degree() == 0
    assert S.gcd(p,p.diff()).degree() == 0
    wronskian = p.diff()*q-p*q.diff()
    assert wronskian == 2*p*p-2*S.Poly(x,x)*p*q+n*q*q
    assert wronskian.degree() == 2*n-2
    assert S.gcd(wronskian,wronskian.diff()).degree() == 0
    pencil = heat(x**(n-1)*(x-u))
    assert S.expand(pencil-(p.as_expr()-u*q.as_expr())) == 0
    record['hermite_ratio'].append(n)
print('Passed Hermite Riccati, critical-point, and pencil checks.', flush=True)

for m in range(1,11):
    p = heat((x*x-v*v)**m)
    assert S.expand(p.subs(x,-x)-p) == 0
    assert S.expand(p.subs(v,0)-h(2*m).as_expr()) == 0
    record['balanced'].append(m)
print('Passed balanced symmetry checks.', flush=True)

for m in range(1,11):
    for j in range(m+1):
        closed = ((-1)**(m+j)*S.binomial(m,j)*S.rf(alpha+j+1,m-j)
                  /S.prod(1+t*t*(m+alpha+1+ell) for ell in range(j,m)))
        # Exact rational spot checks of the unsimplified hypergeometric
        # coefficient avoid expensive symbolic fraction expansion.
        for aa in (S.Integer(0),S.Rational(1,3),S.Rational(-3,7)):
            for tt in (S.Rational(1,2),S.Rational(2,5)):
                beta = tt**-2
                direct = ((-1)**m*S.rf(aa+1,m)/S.rf(m+aa+beta+1,m)
                          *S.rf(-m,j)*S.rf(m+aa+beta+1,j)
                          /(S.rf(aa+1,j)*S.factorial(j)) *tt**(2*j-2*m))
                assert direct == closed.subs({alpha:aa,t:tt})
        laguerre_coefficient = ((-1)**(m+j)*S.factorial(m)
                                *S.prod(m+alpha-k for k in range(m-j))
                                /(S.factorial(m-j)*S.factorial(j)))
        assert S.expand(closed.subs(t,0)-laguerre_coefficient) == 0
    record['chihara_coefficients'].append(m)

record['status'] = 'passed'
record['chihara_rational_samples_per_coefficient'] = 6
target = Path(__file__).with_name('additional_families_certificate.json')
target.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'status':'passed','heat_indices':len(indices),
                  'hermite_degrees':[2,30], 'balanced_m':[1,10],
                  'chihara_m':[1,10], 'certificate':str(target)}))
