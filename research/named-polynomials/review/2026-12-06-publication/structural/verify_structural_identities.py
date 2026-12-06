"""Exact checks of the algebra used in the three structural proof notes.

These finite checks are supplementary. The uniform monodromy proofs are in the
notes; checking finitely many degrees does not establish their conclusions.
Run with Python 3 and SymPy, with assertions enabled.
"""
from math import isqrt
from pathlib import Path
import json
import sympy as s

x, lam, u = s.symbols('x lambda u')


def square_in_q(value):
    value = s.Rational(value)
    if value < 0:
        return False
    a, b = map(int, s.fraction(value))
    return isqrt(a)**2 == a and isqrt(b)**2 == b


def spectral_norm(n, t, b0, b1, b2, epsilon=0):
    """Rebuild T by differentiation, then take the eigenvector discriminant norm."""
    Q = x*(x-1)*(x-t)
    B = b2*x*x+b1*x+b0
    theta = n*(n-1+b2)
    T = lambda f: s.expand(Q*s.diff(f,x,2)+B*s.diff(f,x)-theta*x*f
                          +epsilon*x*s.diff(f,x,3))
    cols = [s.Poly(T(x**j),x) for j in range(n+1)]
    matrix = s.Matrix(n+1,n+1,lambda i,j:cols[j].nth(i))
    P = s.Poly(matrix.charpoly(lam).as_expr(),lam)
    coeff = [s.S.Zero]*(n+3)
    coeff[n] = s.S.One
    for k in range(n,0,-1):
        # Read coefficients from the independently differentiated matrix.
        remaining = sum(matrix[k,j]*coeff[j] for j in range(k,n+1))
        coeff[k-1] = s.expand((lam*coeff[k]-remaining)/matrix[k,k-1])
    F = sum(coeff[j]*x**j for j in range(n+1))
    residual = s.Poly(T(F)-lam*F,x)
    assert all(s.rem(residual.nth(j),P.as_expr(),lam)==0 for j in range(n+2))
    disc = s.rem(s.discriminant(F,x),P.as_expr(),lam)
    norm = s.factor(s.resultant(P.as_expr(),disc,lam))
    assert norm != 0
    return P.as_expr(), norm


def hermite_checks():
    def heat(f):
        n=s.degree(f,x)
        return s.expand(sum((-s.Rational(1,4))**k*s.diff(f,x,2*k)/s.factorial(k)
                            for k in range(n//2+1)))
    h=[heat(x**j) for j in range(13)]
    for n in range(2,13):
        R=h[n]/h[n-1]
        assert s.cancel(s.diff(R,x)-(2*R*R-2*x*R+n))==0
        assert heat(x**(n-1)*(x-u))==s.expand(h[n]-u*h[n-1])
    for m in range(1,7):
        f=heat((x*x-u*u)**m)
        assert s.expand(f.subs(x,-x)-f)==0
    return {'riccati_and_pencil_degrees':[2,12],'balanced_even_degrees':[2,12]}


def adler_checks():
    q3,q5,q7=s.symbols('q3 q5 q7')
    A=[s.S.One,x,x**3+q3,
       x**6+5*q3*x**3+q5*x-5*q3*q3,
       x**10+15*q3*x**7+7*q5*x**5+q7*x**3-35*q3*q5*x**2
       +175*q3**3*x-s.Rational(7,3)*q5*q5+q3*q7]
    for j in range(1,4):
        assert s.expand(s.diff(A[j+1],x)*A[j-1]-A[j+1]*s.diff(A[j-1],x)
                        -(2*j+1)*A[j]**2)==0
    samples=[]
    for values in [(1,2,3),(2,-1,4),(3,5,-2)]:
        subs=dict(zip([q3,q5,q7],values))
        for n in range(2,5):
            f=A[n].subs(subs)
            delta=s.prod((-1)**j*(2*j+1) for j in range(1,n) if j%2==(n-1)%2)
            disc=s.discriminant(f,x)
            assert disc != 0 and square_in_q(disc/delta)
            samples.append({'n':n,'parameters':list(values),'square_class':int(delta)})
    return {'recurrence_indices':[1,3],'discriminant_samples':samples}


if __name__=='__main__':
    out={'multiple_hermite':hermite_checks(),'adler_moser':adler_checks(),'heun':[]}
    for pars in [(-1,-1,0,3),(2,3,5,7)]:
        for n in [1,3,5]:
            p,d=spectral_norm(n,*pars)
            assert square_in_q(d)
            out['heun'].append({'n':n,'parameters':list(pars),'epsilon':0,
                                'norm_discriminant':str(d),'rational_square':True})
            print('Heun square norm verified:',n,pars,flush=True)
    p,d=spectral_norm(3,-1,-1,0,3,1)
    assert p==lam**4-126*lam**2-504*lam+945
    assert d==s.Rational(501575739156,346032180025)
    assert not square_in_q(d)
    out['heun'].append({'n':3,'parameters':[-1,-1,0,3],'epsilon':1,
                        'spectral_polynomial':str(p),'norm_discriminant':str(d),
                        'rational_square':False})
    p,d=spectral_norm(3,-1,-1,0,3,0)
    assert d==s.Rational(47775744,346032180025)
    target=Path(__file__).with_suffix('.json')
    target.write_text(json.dumps(out,indent=2)+'\n')
    print('All supplementary identity checks passed; report:',target.name)
