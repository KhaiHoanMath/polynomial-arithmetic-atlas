"""Exact short calculations in Articles 2, 6 and 9."""
import sympy as s
from math import comb
Y,B,t,Z=s.symbols("Y B t Z")
def Ch(n,y,t):
    return sum(comb(n,j)*s.ff(y,j)*(-t)**(n-j) for j in range(n+1)).expand()
Ds=[4*t+1,108*t**3+81*t**2+36*t+4,16*(1728*t**6+2592*t**5+2628*t**4+1800*t**3+628*t**2+132*t+9)]
for n,D in enumerate(Ds,2):
    assert s.discriminant(Ch(n,Y,t),Y)==D.expand()
    assert s.degree(s.gcd(D,D.diff(t)),t)==0
    R=s.Poly(s.rem(D,Ch(n,B,t),t),t)
    assert s.Poly(s.gcd_list(R.all_coeffs()),B).monic().as_expr()==1
for p in [2,3]:
    F=Ch(6,B+Z,B)
    g=Z**(6//p)
    for k in range(1,6//p+1):
        g+=s.expand(F-g**p).coeff(Z,6-k)/p*Z**(6//p-k)
    r=s.Poly(F-g**p,Z).all_coeffs()
    assert s.Poly(s.gcd(*r[:2]),B).degree()==0
    print('Charlier n=6, p=',p,'forced root',g,'first obstructions',list(map(s.factor,r[:2])))
assert s.discriminant(Y**3-Y**2+7*Y+1-Z,Y)==-27*Z**2+176*Z-1472
assert s.discriminant(Y**4-Y-t,Y)==-256*t**3-27
print('Symbolic checks passed.')
