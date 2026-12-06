"""Independent symbolic checks of the rational identities in the proof notes.
Requires SymPy. All identities are over number fields or rational functions.
"""
from sympy import I, cancel, discriminant, resultant, sqrt, symbols
x,t,z=symbols('x t z')

def equal(a,b):assert cancel(a-b,extension=True)==0

# Klein's two maps and Hesse's choice of tetrahedral coordinate.
A=x**12-33*x**8-33*x**4+1
B=x*(x**4-1)
C=x**8+14*x**4+1
tet=A/B**2;octa=C**3/B**4
for y in [-x,1/x,(x+I)/(x-I)]:equal(tet.subs(x,y),tet)
for y in [I*x,(x+1)/(x-1)]:equal(octa.subs(x,y),octa)
hes=27*x**3*(x**3+8)**3/(x**3-1)**3
for y in [(-1+I*sqrt(3))*x/2,(x+2)/(x-1)]:equal(hes.subs(x,y),hes)
L=(4-x**3)/(3*x**2)
H=(4-x)**3/(27*x**2)
equal(H.subs(x,x**3),L**3)
equal(H.subs(x,hes/1728),hes.subs(x,L)/1728)

# Weber cubic and its quotient map.
U=[16/(t*(1-t)),-16*t**2/(1-t),-16*(1-t)**2/t]
J=256*(1-t+t**2)**3/(t**2*(1-t)**2)
for u in U:equal((u-16)**3/u,J)
equal(U[0]*U[1]*U[2],2**12)
for a,b in zip(U,[1,-t,t-1]):equal(a/U[0],b**3)

# The normalized period-three and period-four multiplier maps.
h3=x**3-x**2+7*x+1-z
h4=x**6+2*x**5+4*x**4+6*x**3+(z-5)*x**2-8*x-16
D3=-27*z**2+176*z-1472
D4=16*z**6-619*z**5+23722*z**4-366579*z**3+2799652*z**2-12598144*z+60081152
equal(discriminant(h3,x),D3)
equal(discriminant(h4,x),2**10*D4)
equal(h4.subs(z,1),(x+2)*(x**2+4)*(x**3-2))
equal(resultant(x**3-2,(t+x**2+3)*x+4,x),2*((t+3)**3+108))
assert int(discriminant(D4,z))%5

# The generic Bluher parametrization, reduced modulo its characteristic.
from sympy import Poly
for p,q in [(2,2),(2,4),(3,3),(5,5)]:
    w=x**q-x
    # L/(L-1) inserted into X^(q+1)/(X-1) equals L^(q+1)/w^(q*(q-1)).
    left=(x**(q*q)-x)**(q+1)*w**(q*(q-1))
    right=(1+w**(q-1))**(q+1)*w**(q*q+1)
    assert Poly(left-right,x,modulus=p).is_zero
print('All rational-function, discriminant and parametrization identities verified.')
