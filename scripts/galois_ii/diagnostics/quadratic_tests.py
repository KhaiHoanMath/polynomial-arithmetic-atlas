"""Verify all normalized quadratic coefficient and discriminant formulas."""
from sympy import symbols, rf, factorial, prod, discriminant, cancel, Rational, factor
A,B,x,Z,q,r,v=symbols("A B x Z q r v")
def check(p,k,rho):
    assert cancel(p-(1-x*Z+x*(x-1)*(k*Z**2-rho*Z)))==0
def j(jj):return rf(-2,jj)*rf(-x,jj)/factorial(jj)
check(sum(j(i)*rf(-A*B*Z/2,i)/(rf(A,i)*rf(B,i)) for i in range(3)), A*B/(4*(A+1)*(B+1)), 1/(2*(A+1)*(B+1)))
check(sum(j(i)*(-A*Z/2)**i/rf(A,i) for i in range(3)), A/(4*(A+1)), 0)
check(sum(j(i)*(-Z/2)**i for i in range(3)), Rational(1,4), 0)
def poch(x,i):return prod(1-x*q**h for h in range(i))
def j2(i):return poch(q**-2,i)*poch(1-(1-1/q)*x,i)*q**i/(poch(A,i)*poch(q,i))
Y=1-(1-A)*(1-B)/(1-q**-2)*Z
check(sum(j2(i)*poch(Y,i)/poch(B,i) for i in range(3)), q**3*(1-A)*(1-B)/((1+q)**2*(1-A*q)*(1-B*q)), (q-1)**2/((1+q)*(1-A*q)*(1-B*q)))
check(sum(j2(i)*((1-A)*Z/(1-q**-2))**i for i in range(3)), q**2*(1-A)/((1+q)**2*(1-A*q)), 0)
D=x*(1+r*(x-1))**2-4*(r+v)*(x-1)
P=1-x*Z+x*(x-1)*((r+v)*Z**2-r*Z)
assert cancel(discriminant(P,Z)-x*D)==0
assert cancel(P.subs(Z,1)-(1-x)*(1-v*x))==0
assert cancel(D.subs(x,1/v)-(r*v-r+2*v**2-v)**2/v**3)==0
Q=cancel((D/(v*x-1)).subs(r,v*(1-2*v)/(v-1)))
assert cancel(discriminant(Q,x)+(2*v-1)**2*(4*v**2-4*v-1)/(v-1)**4)==0
assert cancel(discriminant(D.subs(v,1),x)-16*r**2*(r+1)*(r+9))==0
print('Verified the five quadratic normalizations and all discriminant tests.')
