"""Small exact checks supporting the Heun/Eulerian audit, not a large search."""

from math import factorial
import sympy as sp


def heun_cubic_norm():
    x, lam, eps = sp.symbols("x lam eps")
    q = x**3-x
    b = 3*x*x-1
    n = 3
    matrix = sp.zeros(n+1)
    for j in range(n+1):
        f = x**j
        image = sp.expand(q*sp.diff(f,x,2)+b*sp.diff(f,x)-15*x*f
                          +eps*x*sp.diff(f,x,3))
        for k in range(n+1):
            matrix[k,j] = image.coeff(x,k)
    spectral = matrix.charpoly(lam).as_expr()
    assert spectral == lam**4-126*lam**2-504*eps*lam+945
    solution = x**3-lam*x*x/7+(lam*lam/sp.Integer(84)-sp.Rational(3,4))*x \
        -lam**3/sp.Integer(1260)+sp.Rational(37,420)*lam+sp.Rational(2,5)*eps
    equation = sp.expand(q*sp.diff(solution,x,2)+b*sp.diff(solution,x)
                         -15*x*solution+eps*x*sp.diff(solution,x,3)-lam*solution)
    assert sp.rem(equation,spectral,lam) == 0
    disc = sp.discriminant(solution,x)
    norms = [sp.resultant(spectral.subs(eps,e),disc.subs(eps,e),lam) for e in (0,1)]
    assert norms == [sp.Rational(47775744,346032180025),
                     sp.Rational(501575739156,346032180025)]
    assert sp.sqrt(norms[0]).is_Rational
    assert sp.factorint(int(sp.numer(norms[1])))[3] == 7
    assert int(sp.denom(norms[1])) % 3
    print("Verified cubic Heun discriminant norms with and without the third derivative.")


def eulerian_three_families():
    x = sp.Symbol("x")
    polynomials = {1: sp.Poly(1,x)}
    for n in range(1,26):
        a = polynomials[n].as_expr()
        polynomials[n+1] = sp.Poly(sp.expand((1+n*x)*a+x*(1-x)*sp.diff(a,x)),x)
    for p in (3,5,7,11,13):
        for n in (p,p+1,2*p-1):
            a = polynomials[n]
            residual = a if n%2 else a.exquo(sp.Poly(x+1,x))
            shifted = sp.Poly(residual.as_expr().subs(x,x+1).expand(),x)
            assert shifted.LC() == 1
            assert all(int(c)%p == 0 for c in shifted.all_coeffs()[1:])
            constant = int(shifted.TC())
            assert constant%p == 0 and constant%(p*p)
            assert constant == factorial(n)//(1 if n%2 else 2)
    print("Verified the three Eulerian Eisenstein families for p=3,5,7,11,13.")


if __name__ == "__main__":
    heun_cubic_norm()
    eulerian_three_families()
