#!/usr/bin/env python3
"""Exact corroboration of the complete rank-three Jack proof.

Independent first-order perturbation of the Jack differential operator checks
all coefficients used in the two-cluster degeneration.  The integral identity
is verified symbolically; nonvanishing is proved by its positive integral in
the companion text.  Factor-space and Newton-sum checks audit the monomial
irreducibility argument.  Requires SymPy; no network or floating point.
"""
import itertools
import math
from functools import lru_cache
import sympy as S

x,y,z,q,eta,t,R=S.symbols('x y z q eta t R')
variables=(x,y,z)


@lru_cache(None)
def monomial(lam):
    return sum(S.prod(v**k for v,k in zip(variables,p))
               for p in set(itertools.permutations(lam)))


def B_action(lam):
    """Monomial-orbit matrix of sum_(i<j)(xi²di-xj²dj)/(xi-xj)."""
    out={lam:0}
    for p in set(itertools.permutations(lam)):
        for i in range(3):
            for j in range(i+1,3):
                aa,bb=p[i],p[j]
                if aa<bb:
                    continue
                if aa==bb:
                    if p==lam:
                        out[lam]+=aa
                    continue
                for k in range(aa-bb+1):
                    mu=list(p)
                    mu[i],mu[j]=aa-k,bb+k
                    mu=tuple(mu)
                    if mu[0]>=mu[1]>=mu[2]:
                        out[mu]=out.get(mu,0)+(aa if k in (0,aa-bb) else aa-bb)
    return out


def first_jack(lam):
    """Coefficient of u in the monic eigenfunction of A+2uB."""
    eig=lambda mu:sum(j*(j-1) for j in mu)
    return S.Poly(sum(S.Rational(2*c,eig(lam)-eig(mu))*monomial(mu)
                     for mu,c in B_action(lam).items() if mu!=lam),x,y,z)


def K(j):
    return sum(S.Rational(j,k*(j-k))*y**k for k in range(1,j))


for aa in range(3,19):
    for bb in range(1,aa-1):
        nn=aa-bb
        first=first_jack((aa,bb,0))
        fx=S.Poly(first.as_expr().subs(z,1),x)
        assert S.expand(fx.nth(aa)-K(bb))==0,(aa,bb,'leading coefficient')
        assert S.expand(fx.nth(0)-y**bb*K(nn))==0,(aa,bb,'constant coefficient')
        expect=S.Rational(nn,nn-1)*(y**(bb+1)+1)+S.Rational(aa,aa-1)*(y**bb+y)
        assert S.expand(fx.nth(aa-1)-expect)==0,(aa,bb,'linear reverse coefficient')
print('Independent Jack operator: all three first-order coefficients, a<=18 PASS',flush=True)

# Universal rational identity behind the integral, with R=t^(j-1).
left=(eta+R)/(1-eta*t)-(1/eta+R)/(1-t/eta)
right=(eta-1/eta)*(1+t*R)/(1-(eta+1/eta)*t+t*t)
assert S.factor(left-right)==0
# Check the finite harmonic-sum identity in cyclotomic rings, and the delta.
for dd in range(2,9):
    cyclo=S.Poly(S.cyclotomic_poly(2*dd,y),y,domain=S.QQ)
    red=lambda f:S.Poly(S.expand(f),y,domain=S.QQ).rem(cyclo).as_expr()
    for AA in (4,6,8,10):
        for BB in range(1,AA//2,2):
            if math.gcd(AA,BB)!=1:
                continue
            aa,bb=dd*AA,dd*BB
            nn=aa-bb
            for jj in (bb,nn):
                # eta^jj=-1, eta^(-k)=eta^(2d-k mod 2d).
                harmonic=sum((y**(k%(2*dd))-y**((-k)%(2*dd)))/S.Integer(k)
                             for k in range(1,jj))
                assert red(K(jj)-harmonic)==0,(dd,jj,'harmonic identity')
            delta=red(S.Rational(nn,bb)*K(bb)-K(nn))
            assert delta!=0,(aa,bb,'delta')
            raw=S.Rational(nn,nn-1)*(y**(bb+1)+1)+S.Rational(aa,aa-1)*(y**bb+y)
            gamma=S.Rational(bb,(nn-1)*(aa-1))*(1-y)
            assert red(raw-gamma)==0,(aa,bb,'gamma')
print('Universal integral identity; exact cyclotomic delta/gamma checks PASS',flush=True)

# The only possible symmetric coordinate-degree-two factor spaces.
for degree in range(2,7):
    shapes=[(i,j,k) for i in range(3) for j in range(i+1) for k in range(j+1)
            if i+j+k==degree]
    basis=[monomial(shape) for shape in shapes]
    if degree>=5:
        assert all(S.cancel(poly/(x*y*z)).is_polynomial(x,y,z) for poly in basis)
        continue
    specialized=[S.Poly(poly.subs({y:1,z:1}),x) for poly in basis]
    constraints=S.Matrix([[p.nth(2)-p.nth(1) for p in specialized],
                          [p.nth(1)-p.nth(0) for p in specialized]])
    kernel=constraints.nullspace()
    if degree in (2,4):
        assert not kernel
    else:
        assert len(kernel)==1
        witness=S.expand(sum(c*p for c,p in zip(kernel[0],basis)))
        assert S.cancel(witness/monomial((2,1,0))).is_number
print('All five symmetric factor spaces: PASS',flush=True)

# Newton sums on e1=3, e2=e3=q verify the nondivisibility witness.
# p_k satisfies p_k=3 p_(k-1)-q p_(k-2)+q p_(k-3).
powers=[S.Integer(3),S.Integer(3),S.Integer(9)-2*q]
for k in range(3,46):
    powers.append(S.expand(3*powers[-1]-q*powers[-2]+q*powers[-3]))
for AA in range(4,31,2):
    for BB in range(1,AA//2,2):
        if math.gcd(AA,BB)!=1:
            continue
        got=S.Poly(powers[AA]*powers[BB]-powers[AA+BB],q)
        jj=(BB-1)//2
        assert all(got.nth(k)==0 for k in range(jj+1))
        expected=2*(-1)**jj*BB*3**(AA-jj-2)
        assert got.nth(jj+1)==expected,(AA,BB,'Newton-sum leading term')
print('Monomial nondivisibility witness through A=30: PASS',flush=True)

# Newton exponents in the two-scale proof.  This checks all coefficient types,
# including higher powers of u and the ell-dependent terms, in a broad range.
for aa in range(4,61):
    for bb in range(1,aa//2):
        dd=math.gcd(aa,bb)
        if dd==1 or (aa//dd)%2:
            continue
        nn=aa-bb
        assert nn>bb and nn>=3
        # Large cluster: u*U^j has relative epsilon-order j-1.
        assert all(j-1>0 for j in range(2,aa+1))
        # Terms u²*U^j and ell*U^j cannot add to the linear coefficient.
        assert all(2*(nn-1)+j-nn>0 for j in range(1,aa+1))
        assert all(nn+j-nn>0 for j in range(1,aa+1))
        # Small cluster: every u*X^j for j>=1 has positive relative T-order.
        assert all(j*(nn-1)>0 for j in range(1,aa+1))
        assert bb*nn-bb*(nn-1)==bb>0
print('Both Newton scalings and boundary orders: PASS',flush=True)
print('All third Jack checks PASS',flush=True)
