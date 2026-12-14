#!/usr/bin/env python3
"""Independent exact audit of the singular Meixner joint-field report.

This does not import its verification programs.  In particular, constant-field
degrees are computed by the primitive-element algorithm, and the small-degree
private-branch witness is rederived and checked by its coefficient signs rather
than by reproducing the author's resultant gcd calculation.
"""
from pathlib import Path
from itertools import product
from math import gcd, prod
from hashlib import sha256
import json
import sympy as S
from flint import fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
OTHER = HERE.parent / 'graph'
x, y, p, a, z, B = S.symbols('x y p a z B')

def Q(n, shape):
    return S.expand(sum(S.binomial(n, r)*S.ff(y, r)*S.rf(shape+r, n-r)*p**(n-r)
                        for r in range(n+1)))

def fundamental(h):
    return h if h % 4 == 1 else 4*h

def relation_masks(M, N):
    primes = list(S.primerange(2, M+1))
    out = []
    for mask in range(1 << len(primes)):
        h = prod(q for j,q in enumerate(primes) if mask & (1 << j))
        if N % fundamental(h) == 0:
            out.append((mask, h))
    return primes, out

def claimed_degree(M, d, N):
    ps, rel = relation_masks(M, N)
    denominator = len(rel) if d % 2 == 0 else 1
    return int(S.totient(N))*d**len(ps)//denominator

report = {
    'status': 'running',
    'source_hashes': {
        f: sha256((OTHER/f).read_bytes()).hexdigest()
        for f in ('meixner_singular_joint_groups.tex',
                  'meixner_positive_retained_appendix.tex')
    },
    'seed_symbolic_identities': 0,
    'singular_factor_identities': 0,
    'primitive_element_degrees': [],
    'constant_action_closures': [],
    'small_degree_private_branch': [],
}

# Seed differential/difference equations and geometric facts from the defining
# finite sum, with the shape indeterminate throughout.
for n in range(1, 9):
    f = Q(n, a)
    tests = [
        p*(y+a)*f.subs(y,y+1)+(p-1)*y*f.subs(y,y-1)
            -(n+(2*p-1)*y+a*p)*f,
        p*(1-p)*S.diff(f,p,2)+(1+y-n+(a+2*n-2)*p)*S.diff(f,p)
            -n*(n+a-1)*f,
        f.subs(p,0)-S.ff(y,n),
        f.subs(p,1)-S.rf(y+a,n),
        f-(-1)**n*f.subs({y:-a-y,p:1-p}, simultaneous=True),
        S.Poly(f,y).coeff_monomial(y**(n-1))
            +S.Rational(n*(n-1),2)-n*(a+n-1)*p,
    ]
    for expression in tests:
        assert S.Poly(S.expand(expression), y, p, a).is_zero, (n,expression)
    report['seed_symbolic_identities'] += len(tests)
    top = sum(c*y**i*p**j for (i,j),c in S.Poly(f,y,p).terms() if i+j == n)
    expected = S.factorial(n)*p**n*S.assoc_laguerre(n,a-1,-y/p)
    assert S.expand(top-expected) == 0
    report['seed_symbolic_identities'] += 1
    coeffs = S.Poly(f,p).all_coeffs()
    assert S.expand(coeffs[0]-S.rf(a,n)) == 0
    assert all(S.Poly(c,y).eval(0) == 0 for c in coeffs[1:])
    assert S.diff(coeffs[-1],y).subs(y,0) != 0
    report['seed_symbolic_identities'] += 3
print('Seed equations, trace, Laguerre form and Eisenstein valuations verified.', flush=True)

for n in range(1, 12):
    for j in range(n):
        residual = n-j-1
        difference = Q(n,-j)-S.ff(y,j+1)*Q(residual,j+2).subs(y,y-j-1)
        assert S.Poly(S.expand(difference),y,p).is_zero
        report['singular_factor_identities'] += 1
print('Singular factor identity independently verified.', flush=True)

# Compute actual compositum degrees from algebraic numbers, independently of
# the Kummer rank argument.  Includes odd exponent, all 2-adic boundaries,
# negative-grid cyclotomic enlargement, and nontrivial quadratic overlaps.
cases = []
for d in (1,2,3,4,5,6,8,10,12,16):
    for N in (d,2*d):
        for M in (0,2,3,5,7):
            expected = claimed_degree(M,d,N)
            if expected <= 128:
                cases.append((d,N,M,expected))
for d,N,M,expected in cases:
    values = [S.exp(2*S.pi*S.I/N)]
    values += [S.Integer(q)**S.Rational(1,d) for q in S.primerange(2,M+1)]
    f, linear_combination = S.primitive_element(values,x)
    actual = S.degree(f,x)
    assert actual == expected, (d,N,M,actual,expected)
    report['primitive_element_degrees'].append({
        'd':d,'N':N,'M':M,'degree':int(actual),
        'primitive_polynomial_sha256':sha256(str(f).encode()).hexdigest(),
        'linear_combination':[int(c) for c in linear_combination],
    })
print(f'{len(cases)} exact number-field compositum degrees verified.', flush=True)

# The displayed arithmetic tuples must be an actual group.  Exhaust every
# product in selected small groups, with the character signs computed from
# Kronecker symbols rather than from a chosen character basis.
for d,N,M in ((2,2,3),(2,4,3),(2,8,3),(3,6,3),
              (4,4,3),(4,8,3),(6,6,2),(6,12,2),(8,8,2)):
    ps, rel = relation_masks(M,N)
    units = [u for u in range(1,N+1) if gcd(u,N) == 1]
    allowed = []
    for u in units:
        for v in product(range(d),repeat=len(ps)):
            if d % 2 or all(
                (-1)**sum(v[i] for i in range(len(ps)) if mask & (1<<i))
                    == int(S.kronecker_symbol(fundamental(h),u))
                for mask,h in rel):
                allowed.append((u % N,v))
    group = set(allowed)
    assert len(group) == claimed_degree(M,d,N)
    for u,v in allowed:
        for u1,v1 in allowed:
            composed = ((u*u1)%N,tuple((r+u*s)%d for r,s in zip(v,v1)))
            assert composed in group
    report['constant_action_closures'].append({
        'd':d,'N':N,'M':M,'order':len(group),'products_checked':len(group)**2,
    })
print('Arithmetic constant actions closed under every tested product.', flush=True)

# A different exact witness for the retained n=2,3,4 private-branch lemma.
# Removing polynomial content in Q[a][B] and taking just the first resultant
# produces a polynomial all of whose nonzero coefficients have the same sign.
ring = fmpq_mpoly_ctx.get(['B','a'])
def fast(expression):
    return ring.from_dict({powers:int(c)
        for powers,c in S.Poly(expression,B,a).terms()})

for n in (2,3,4):
    f = Q(n,a)
    norm = f.subs(y,B)
    delta = S.discriminant(f,y)
    remainder = S.rem(delta,norm,p)
    hs=[]
    nonvanishing_factors=[]
    for c in S.Poly(remainder,p).all_coeffs():
        numerator,denominator=S.fraction(S.cancel(c))
        content,primitive=S.Poly(numerator,B).primitive()
        assert not denominator.has(B) and not content.has(B)
        for q in (denominator,content):
            if q == 0: raise AssertionError((n,'zero normalization'))
            # Exact Sturm count; no root of a normalization polynomial lies on
            # the strictly positive shape axis.
            pp=S.Poly(q,a)
            zero_multiplicity=min(power[0] for power,coefficient in pp.terms())
            pp=S.Poly(pp.as_expr()/a**zero_multiplicity,a)
            assert pp.count_roots(0,S.oo) == 0, (n,q)
            nonvanishing_factors.append(str(S.factor(q)))
        hs.append(S.expand(primitive.as_expr()))
    resultant=fast(hs[0]).resultant(fast(hs[1]),0)
    R=S.Poly(S.sympify(str(resultant).replace('^','**'),locals={'a':a}),a)
    nz=[c for c in R.all_coeffs() if c]
    assert nz and (all(c>0 for c in nz) or all(c<0 for c in nz))
    report['small_degree_private_branch'].append({
        'degree':n,'resultant_degree':int(R.degree()),
        'nonzero_coefficients':len(nz),
        'coefficient_sign':1 if nz[0]>0 else -1,
        'resultant_sha256':sha256(str(R.as_expr()).encode()).hexdigest(),
        'normalizations':nonvanishing_factors,
    })
    print(f'n={n}: first resultant has {len(nz)} coefficients of one sign.',flush=True)

report['status']='passed'
(HERE/'audit_meixner_independent.json').write_text(json.dumps(report,indent=2)+'\n')
print('Independent Meixner audit: every exact check passed.',flush=True)
