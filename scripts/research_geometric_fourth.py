#!/usr/bin/env python3
"""Exact checks for the all-rank symmetric-family continuation.

The infinite statements are proved in the companion note. This verifier checks
its universal determinant calculation, all finite exceptional group witnesses,
and the two-coordinate Hall initial form. No floating point or network input.
"""
import itertools
from functools import lru_cache
import sympy as S

X=S.symbols('X')

@lru_cache(None)
def permutations(lam):
    return tuple(sorted(set(itertools.permutations(lam))))

@lru_cache(None)
def B_action(lam):
    """Orbit coefficients of sum_(i<j)(xi²di-xj²dj)/(xi-xj)."""
    n=len(lam);out={lam:0}
    for pp in permutations(lam):
        for i in range(n):
            for j in range(i+1,n):
                aa,bb=pp[i],pp[j]
                if aa<bb:continue
                if aa==bb:
                    if pp==lam:out[lam]+=aa
                    continue
                for k in range(aa-bb+1):
                    mu=list(pp);mu[i],mu[j]=aa-k,bb+k;mu=tuple(mu)
                    if all(mu[r]>=mu[r+1] for r in range(n-1)):
                        out[mu]=out.get(mu,0)+(aa if k in (0,aa-bb) else aa-bb)
    assert out[lam]==sum((n-1-i)*v for i,v in enumerate(lam))
    return out

@lru_cache(None)
def mono_evaluate(lam,ys=(2,3,5)):
    out=S.Poly(0,X,domain=S.QQ)
    for pp in permutations(lam):
        out+=S.Poly(S.prod(S.Integer(y)**j for y,j in zip(ys,pp[1:]))*X**pp[0],X)
    return out


@lru_cache(None)
def jack_coefficients(lam,alpha):
    seen={lam};todo=[lam]
    while todo:
        for mu in B_action(todo.pop()):
            if mu not in seen:seen.add(mu);todo.append(mu)
    n=len(lam)
    eig=lambda mu:alpha*sum(j*(j-1) for j in mu)+2*sum((n-1-i)*j for i,j in enumerate(mu))
    top=eig(lam);acc={lam:S.Integer(1)};co={}
    for mu in sorted(seen,reverse=True):
        c=S.Integer(1) if mu==lam else S.cancel(acc.get(mu,0)/(top-eig(mu)))
        co[mu]=c
        if c:
            for nu,b in B_action(mu).items():
                if nu!=mu:acc[nu]=acc.get(nu,0)+2*b*c
    return co


def jack_evaluate(lam,alpha,ys=(2,3,5)):
    return sum((mono_evaluate(mu,ys)*c for mu,c in jack_coefficients(lam,alpha).items()),S.Poly(0,X,domain=S.QQ))


def hall_evaluate(lam,t,ys=(2,3,5)):
    n=len(lam);vs=(X,)+tuple(map(S.Integer,ys));num=0
    den=S.prod(vs[i]-vs[j] for i in range(n) for j in range(i+1,n))
    assert len(set(lam))==n
    for pp in itertools.permutations(range(n)):
        inv=sum(pp[i]>pp[j] for i in range(n) for j in range(i+1,n))
        num+=S.expand((-1)**inv*S.prod(vs[pp[i]]**lam[i] for i in range(n))
             *S.prod(vs[pp[i]]-t*vs[pp[j]] for i in range(n) for j in range(i+1,n)))
    return S.Poly(S.cancel(num/den),X,domain=S.QQ)


def integral(f):
    return f.clear_denoms()[1].primitive()[1]


def pattern(f,p):
    g=S.Poly(f,X,modulus=p)
    if g.degree()!=f.degree() or S.gcd(g,g.diff()).degree():return None
    return tuple(sorted(h.degree() for h,e in S.factor_list(g)[1] for _ in range(e)))


def collision_identity():
    """Expand the six confluent determinants with independent exponent symbols."""
    e1,e2,e3,v1,v2,v3,w,z=S.symbols('e1 e2 e3 v1 v2 v3 w z')
    ee=[e1,e2,e3,S.Integer(0)];vv=[v1,v2,v3,S.Integer(1)]
    n=0
    for i in range(4):
        for j in range(i+1,4):
            ss=[0]*4;ss[i]=-1;ss[j]=1
            n-=S.det(S.Matrix([[z**s for s in ss],[1]*4,
                    [e+s for e,s in zip(ee,ss)],
                    [v*w**s for v,s in zip(vv,ss)]]))
    a=(e1*v2*w-e1*v3*w-e1*v3+e1*w-e2*v1*w+2*e2*v3*w
       +e2*v3-2*e2*w+2*e3*v1*w-2*e3*v2*w-e3*v2+e3*w
       -v1*w+v2*w-v3*w+w)
    b=-w*(-e1*v2+e1*v3*w+e1*v3-e1+e2*v1-e2*v3*w
          -2*e2*v3+2*e2-2*e3*v1+e3*v2*w+2*e3*v2-e3
          -v1+v2-v3+1)
    assert S.cancel(n-(z-1)*(a*z+b)/(w*z))==0
    d=e1-2*e2+e3
    zero={v1:0,v2:0,v3:0}
    assert S.expand(a.subs(zero)-(d+1)*w)==0
    assert S.expand(b.subs(zero)-(d-1)*w)==0
    assert S.expand(a+b).coeff(v3).subs(w,0)==e2-e1
    assert S.expand((a+b).subs(zero)-2*d*w)==0
    # Check the sign in the y=z confluence against the original alternants.
    # Here lambda=(3,2,1,0), E=(6,4,2,0), zeta=-1, w=2.
    zz=S.symbols('zz');vs=[X,S.Integer(1),zz,S.Integer(2)]
    den=S.prod(vs[i]-vs[j] for i in range(4) for j in range(i+1,4))
    numerator=0
    for i in range(4):
        for j in range(i+1,4):
            es=[6,4,2,0];es[i]-=1;es[j]+=1
            numerator-=S.det(S.Matrix([[v**e for e in es] for v in vs]))
    ft=S.cancel(S.diff(numerator,zz).subs(zz,1)/S.diff(den,zz).subs(zz,1)).subs(X,-1)
    assert ft==7
    nn=n.subs({e1:6,e2:4,e3:2,v1:64,v2:16,v3:4,w:2,z:-1})
    assert nn==84
    assert ft/(36/S.Integer(2))==-nn/(8*(1-S.Integer(2)**2)**3)==S.Rational(7,18)
    print('Universal confluent determinant and asymptotic coefficients PASS',flush=True)


def monomial_pairing_identity():
    """Check the cubic coefficients and a smooth divisor point for inertia."""
    u,y,z,w=S.symbols('u y z w')
    def mono(lam,vs):
        return sum(S.prod(v**e for v,e in zip(vs,pp)) for pp in permutations(lam))
    aa=mono((2,1,0),(y,z,w));bb=mono((3,1,0),(y,z,w));cc=mono((3,2,0),(y,z,w))
    ff=mono((3,2,1,0),(u,y,z,w))
    assert S.expand(ff-(aa*u**3+bb*u**2+cc*u+y*z*w*aa))==0
    cyclotomic=w**2+w+1
    rem=lambda expr:S.rem(S.expand(expr.subs({y:1,z:1})),cyclotomic,w)
    assert rem(aa)==0
    assert rem(bb)==4+2*w
    assert rem(cc)==2-2*w
    assert rem(bb*cc)==12
    assert rem(S.diff(aa,w))==2+4*w
    print('Monomial cubic, unit middle coefficients, and smooth inertia divisor PASS',flush=True)


def two_small_initial_forms():
    """Independent initial-form checks for both polynomial constructions."""
    u,z=S.symbols('u z');t=S.Rational(1,2);alpha=S.Integer(2)
    for lam in [(3,2,1,0),(5,2,1,0),(6,4,2,0)]:
        c=lam[-2];vs=(z*u,S.Integer(2),S.Integer(3),z)
        num=0
        for pp in itertools.permutations(range(4)):
            inv=sum(pp[i]>pp[j] for i in range(4) for j in range(i+1,4))
            num+=S.expand((-1)**inv*S.prod(vs[pp[i]]**lam[i] for i in range(4))
                 *S.prod(vs[pp[i]]-t*vs[pp[j]] for i in range(4) for j in range(i+1,4)))
        den=S.prod(vs[i]-vs[j] for i in range(4) for j in range(i+1,4))
        hall=S.Poly(S.cancel(num/den),z)
        top=hall_evaluate(lam[:2],t,ys=(3,)).eval(2)
        small=hall_evaluate((c,0),t,ys=(1,)).as_expr().subs(X,u)
        assert all(hall.nth(i)==0 for i in range(c))
        assert S.expand(hall.nth(c)-top*small)==0
        initial=0
        for mu,cc in jack_coefficients(lam,alpha).items():
            for pp in permutations(mu):
                assert not cc or pp[0]+pp[3]>=c
                if pp[0]+pp[3]==c:
                    initial+=cc*u**pp[0]*S.Integer(2)**pp[1]*S.Integer(3)**pp[2]
        top=jack_evaluate(lam[:2],alpha,ys=(3,)).eval(2)
        small=jack_evaluate((c,0),alpha,ys=(1,)).as_expr().subs(X,u)
        assert S.expand(initial-top*small)==0
    print('Two-small-coordinate Hall and Jack initial forms PASS',flush=True)

if __name__=='__main__':
    import warnings
    from sympy.utilities.exceptions import SymPyDeprecationWarning
    warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
    collision_identity()
    monomial_pairing_identity()
    two_small_initial_forms()
    cases={
      (5,2,1,0):[(13,(5,)),(17,(1,1,1,2))],
      (5,4,1,0):[(47,(5,)),(11,(1,1,1,2))],
      (5,4,3,0):[(19,(5,)),(53,(2,3))],
      (7,4,1,0):[(19,(7,)),(43,(2,5))],
      (7,4,3,0):[(31,(7,)),(23,(2,5))],
      (7,6,3,0):[(13,(7,)),(43,(2,5))]}
    for lam,witness in cases.items():
        assert jack_evaluate(lam,S.Integer(1))==hall_evaluate(lam,S.Integer(0))
        f=integral(hall_evaluate(lam,S.Rational(1,2)))
        for p,expected in witness:assert pattern(f,p)==expected,(lam,p)
        print('Hall',lam,witness,flush=True)
    print('Jack alpha=1 / Hall t=0 and all six finite exceptional witnesses PASS',flush=True)
    stairs={
      ('Hall',2):[(13,(6,)),(7,(1,5)),(31,(1,2,3))],
      ('Hall',3):[(23,(9,)),(19,(1,8)),(13,(2,7))],
      ('Hall',4):[(43,(12,)),(101,(1,11)),(61,(2,3,7))],
      ('Jack',2):[(61,(6,)),(17,(1,5)),(43,(1,2,3))],
      ('Jack',4):[(11,(12,)),(37,(1,11)),(29,(1,2,9))]}
    for (family,d),witness in stairs.items():
        lam=(3*d,2*d,d,0)
        f=integral(hall_evaluate(lam,S.Rational(1,2)) if family=='Hall' else jack_evaluate(lam,S.Integer(2)))
        for p,expected in witness:assert pattern(f,p)==expected,(family,d,p)
        print(family,'staircase',d,witness,flush=True)
    print('All five staircase certificates PASS',flush=True)
