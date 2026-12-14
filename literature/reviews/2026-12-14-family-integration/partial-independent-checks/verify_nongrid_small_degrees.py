#!/usr/bin/env python3
"""Independent exact reconstruction of the retained n=2,3,4 shift lemma.

Mathematical method: the Atlas small-degree remainder/resultant certificate.
This implementation is newly written for this article. It uses no numerical
parameter samples and removes only factors certified nonzero at all admissible complex shapes.
"""
from pathlib import Path
import json
import sympy as sy
from flint import fmpq_mpoly_ctx

x, p, shape, shift = sy.symbols('x p shape shift')
ring = fmpq_mpoly_ctx.get(['shift', 'shape'])
expected = {
    2: shape*(shape+1),
    3: shape**16*(shape+1)**3,
    4: shape**81*(shape+1)**25*(shape+2)**3,
}

def nonvanishing_on_admissible_shapes(polynomial, degree):
    for factor, multiplicity in sy.factor_list(polynomial, shape)[1]:
        f = sy.Poly(factor, shape).monic().as_expr()
        assert any(sy.expand(f-(shape+j)) == 0 for j in range(degree))
    return polynomial != 0

def into_fast_ring(polynomial):
    terms = sy.Poly(polynomial, shift, shape).terms()
    assert all(c.q == 1 for powers,c in terms)
    return ring.from_dict({powers:int(c) for powers,c in terms})

records = []
for degree in (2,3,4):
    polynomial = sy.expand(sum(
        sy.binomial(degree,j)*sy.ff(x,j)*sy.rf(shape+j,degree-j)*p**(degree-j)
        for j in range(degree+1)))
    norm = polynomial.subs(x,shift)
    discriminant = sy.discriminant(polynomial,x)
    remainder = sy.rem(discriminant,norm,p)
    primitive_coefficients = []
    normalization = []
    for coefficient in sy.Poly(remainder,p).all_coeffs():
        numerator,denominator = sy.fraction(sy.cancel(coefficient))
        assert not denominator.has(shift)
        for factor,multiplicity in sy.factor_list(denominator)[1]:
            assert nonvanishing_on_admissible_shapes(factor, degree)
        retained = sy.Integer(1)
        dropped = []
        for factor,multiplicity in sy.factor_list(numerator)[1]:
            if factor.has(shift):
                retained *= factor**multiplicity
            else:
                assert nonvanishing_on_admissible_shapes(factor, degree)
                dropped.append([str(factor),multiplicity])
        primitive_coefficients.append(sy.expand(retained))
        normalization.append({'denominator':str(denominator),
                              'removed_factors':dropped})
    fast = [into_fast_ring(q) for q in primitive_coefficients]
    resultants = [fast[0].resultant(q,0) for q in fast[1:]]
    assert all(not r.is_zero() and r.degrees()[0] == 0 for r in resultants)
    common = resultants[0]
    for r in resultants[1:]: common=common.gcd(r)
    expression = sy.sympify(str(common).replace('^','**'),locals={'shape':shape})
    monic = sy.Poly(expression,shape).monic().as_expr()
    assert sy.expand(monic-expected[degree]) == 0
    records.append({
        'degree':degree,
        'remainder_coefficients':[str(q) for q in primitive_coefficients],
        'normalizations':normalization,
        'resultants':[str(r).replace('^','**') for r in resultants],
        'monic_resultant_gcd':str(sy.factor(monic)),
    })
    print(f'n={degree}: exact resultant gcd {sy.factor(monic)}; '
          'all normalization factors nonzero at every admissible complex shape',flush=True)

Path(__file__).with_name('nonexceptional_small_degree_certificates.json').write_text(
    json.dumps(records,indent=2)+'\n')
print('All retained small-degree identities independently reconstructed.',flush=True)
