#!/usr/bin/env python3
"""Exact finite corroboration of the all-degree Hall local-monodromy proof.

The proof itself is in the second continuation's geometric chapter. This script
independently constructs Hall polynomials from the six Weyl symmetrization terms
and checks the coefficient identities, including the exceptional b=2 correction.
Requires SymPy; uses no network or floating-point approximations.
"""
import itertools
import math
import sympy as S

X,y,t=S.symbols('X y t')
vs=(X,y,S.Integer(1))

def L(n):
    return y**n+1+(1-t)*sum(y**i for i in range(1,n))

def hall(a,b):
    lam=(a,b,0)
    V=S.prod(vs[i]-vs[j] for i in range(3) for j in range(i+1,3))
    numerator=0
    for p in itertools.permutations(range(3)):
        inv=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        numerator+=(-1)**inv*S.prod(vs[p[i]]**lam[i] for i in range(3))*S.prod(vs[p[i]]-t*vs[p[j]] for i in range(3) for j in range(i+1,3))
    return S.Poly(S.cancel(numerator/V),X).as_expr().expand()

def vanish_at_primitive(f,d):
    numerator=S.cancel(f).as_numer_denom()[0]
    return S.rem(S.Poly(numerator,y),S.Poly(S.cyclotomic_poly(2*d,y),y)).is_zero

# Coefficient formulas restricted to ell=y^b L_(a-b)=0.
for a in range(3,13):
    for b in range(1,a-1):
        n=a-b
        f=hall(a,b)
        p=S.Poly(f,X)
        assert S.expand(p.nth(0)-y**b*L(n))==0
        assert S.rem(S.Poly(p.nth(b)-t*L(a),y),S.Poly(L(n),y)).is_zero,(a,b,'X^b')
        candidate=(t-1)*(y**a*(y-t)**2-(1-t*y)**2)
        assert S.rem(S.Poly(y*(y-1)*p.nth(b+1)-candidate,y),S.Poly(L(n),y)).is_zero,(a,b,'X^(b+1)')
print('Hall coefficient identities on ell=0, 3<=a<=12, PASS',flush=True)

# d>1: first derivatives along ell=0, including the n=2 boundary.
for a,b in [(6,4),(10,4),(9,6),(15,6),(15,12),(14,4),(14,8),(14,12),(21,14),(18,12)]:
    n=a-b
    d=math.gcd(a,b)
    assert (a//d)%2==1 and (b//d)%2==0
    p=S.Poly(hall(a,b),X)
    yu=y*(1+y)/(n*(y-1))
    derivative=lambda c:S.diff(c,t).subs(t,1)+S.diff(c,y).subs(t,1)*yu
    c=S.Rational(b,n)*(1+y)/(y-1)
    e=2*(y-1)/y
    assert vanish_at_primitive(derivative(p.nth(b))+c,d),(a,b,'c')
    assert vanish_at_primitive(derivative(p.nth(b+1))+e,d),(a,b,'e')
print('Hall d>1 critical-value separation coefficients PASS',flush=True)

# d=1: exact odd polynomial on y=-1, and the implicit denominator.
for a in range(3,18,2):
    for b in range(2,a-1,2):
        n=a-b
        k=b+1
        r=n-1
        f=hall(a,b)
        expected=(1+t)*X**a-(t-1)*(1+t)**2*sum(X**(k+2*j) for j in range(r//2))
        assert S.expand(f.subs(y,-1)-expected)==0,(a,b,'odd identity')
        fell=S.diff(f,y).subs({y:-1,t:1})/n
        assert S.expand(fell-1-S.Rational(a,n)*X**b+S.Rational(b,n)*X**a)==0,(a,b,'implicit denominator')
        if b==2 and a>=9:
            gu=S.diff(f,t).subs({y:-1,t:1})
            Fu=S.series(-gu/fell,X,0,6).removeO()
            assert S.expand(Fu-4*X**3+S.Rational(8,n)*X**5)==0,(a,b,'b=2 correction')
print('Hall odd specialization and exceptional b=2 implicit correction PASS',flush=True)

# t=-1 blowups for even a. These also prove transitivity for noncoprime shapes.
v=S.symbols('v')
for a in range(4,15,2):
    for b in range(1,a):
        f=hall(a,b)
        assert f.subs({y:-1,t:-1})==0
        if b%2:
            got=S.diff(f,y).subs({y:-1,t:-1})+v*S.diff(f,t).subs({y:-1,t:-1})
            expect=X**a-1-v*X**b
        else:
            assert S.diff(f,y).subs({y:-1,t:-1})==0
            got=S.diff(f,y,2).subs({y:-1,t:-1})/2+v*S.diff(f,t).subs({y:-1,t:-1})
            expect=(v+S.Rational(b,2))*X**a-(v+S.Rational(a,2))*X**b+v+S.Rational(a-b,2)
        assert S.expand(got-expect)==0,(a,b,'t=-1 blowup')
print('Hall t=-1 first-order and weighted second-order blowups, a<=14, PASS',flush=True)
