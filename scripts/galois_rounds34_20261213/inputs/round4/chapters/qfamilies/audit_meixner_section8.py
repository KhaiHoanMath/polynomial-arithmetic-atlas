#!/usr/bin/env python3
"""Independent reconstruction of Section 8's exact shift certificates."""
import json
from pathlib import Path
import sympy as S
from flint import fmpq_mpoly_ctx,fmpq

Y,p,a,B=S.symbols('Y p a B')
ctx=fmpq_mpoly_ctx.get(['B','a'])
records=[]
expected={2:a*(a+1),3:a**16*(a+1)**3,4:a**81*(a+1)**25*(a+2)**3}
def supported_at_excluded(expr,n):
    expr=S.factor(expr)
    for factor,multiplicity in S.factor_list(expr,a)[1]:
        monic=S.Poly(factor,a).monic().as_expr()
        assert any(S.expand(monic-a-j)==0 for j in range(n)),(n,expr,factor)
    return True
def fast(expr):
    poly=S.Poly(expr,B,a,domain=S.QQ)
    return ctx.from_dict({powers:fmpq(int(coef.p),int(coef.q)) for powers,coef in poly.terms()})

for n in (2,3,4):
    # Newton sum reconstructed independently, using explicit products.
    Q=S.expand(sum(S.binomial(n,j)*S.prod(Y-h for h in range(j))
        *S.prod(a+j+h for h in range(n-j))*p**(n-j) for j in range(n+1)))
    NB=Q.subs(Y,B)
    delta=S.discriminant(Q,Y)
    field=S.QQ.frac_field(a,B)
    remainder=S.Poly(delta,p,domain=field).rem(S.Poly(NB,p,domain=field))
    primitive=[]; normalizations=[]
    for coefficient in remainder.all_coeffs():
        numerator,denominator=S.fraction(S.cancel(coefficient))
        assert numerator!=0 and not denominator.has(B)
        supported_at_excluded(denominator,n)
        # Content in Q[a][B], rather than the author's factor-by-factor removal.
        poly=S.Poly(numerator,B,domain=S.QQ.poly_ring(a))
        content,prim=poly.primitive()
        supported_at_excluded(content,n)
        prim_expr=S.expand(prim.as_expr())
        primitive.append(prim_expr)
        normalizations.append({'denominator':str(S.factor(denominator)),
                               'content':str(S.factor(content))})
    pp=[fast(f) for f in primitive]
    resultants=[pp[0].resultant(f,0) for f in pp[1:]]
    assert all(not f.is_zero() and f.degrees()[0]==0 for f in resultants)
    common=resultants[0]
    for result in resultants[1:]:common=common.gcd(result)
    gcd_expr=S.sympify(str(common).replace('^','**'),locals={'a':a})
    gcd_monic=S.Poly(gcd_expr,a).monic().as_expr()
    assert S.expand(gcd_monic-expected[n])==0
    records.append({'n':n,'primitive_coefficient_count':len(primitive),
                    'primitive_coefficients':[str(v) for v in primitive],
                    'normalizations':normalizations,
                    'resultant_gcd':str(S.factor(gcd_monic))})
    print('n='+str(n)+': independent content/resultant certificate PASS',flush=True)

# Independently check the characteristic-polynomial recurrence and grid endpoints.
grid_checks=[]
for N in range(3,12):
    Q=[S.Integer(1),Y-N*p]
    for n in range(1,N):
        Q.append(S.expand((Y-n-(N-2*n)*p)*Q[-1]-n*(N-n+1)*p*(1-p)*Q[-2]))
    for n in range(2,N):
        finite=S.expand(sum(S.binomial(n,j)*S.prod(Y-h for h in range(j))
            *S.prod(-N+j+h for h in range(n-j))*p**(n-j) for j in range(n+1)))
        assert S.expand(finite-Q[n])==0
        assert S.expand(finite.subs(p,0)-S.prod(Y-j for j in range(n)))==0
        assert S.expand(finite.subs(p,1)-S.prod(Y-N+j for j in range(n)))==0
        for parameter in (S.Rational(1,3),S.Rational(1,2),S.Rational(2,3)):
            pp=S.Poly(finite.subs(p,parameter),Y)
            assert S.gcd(pp,pp.diff()).degree()==0
            assert pp.count_roots(-S.oo,S.oo)==n
        grid_checks.append([N,n])

report={'status':'PASS','reviewed_section':'Section 8, complex_meixner_krawtchouk.tex',
        'certificates':records,'strict_cutoff_grid_checks':grid_checks,
        'method':'Exact rational polynomial remainder; primitive content in Q[a][B]; independent resultant gcd reconstruction. Finite checks accompany an unbounded proof audit.'}
path=Path(__file__).with_suffix('.json')
path.write_text(json.dumps(report,indent=2)+'\n')
print('All Section 8 independent certificates PASS: '+str(path),flush=True)
