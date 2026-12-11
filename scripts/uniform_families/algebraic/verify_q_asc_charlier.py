#!/usr/bin/env python3
"""Exact certificates for the all-rational q-ASC/q-Charlier classification.

Uniform geometric arguments are in the accompanying chapter. This script
audits the finite identities and the quartic coprimality certificate exactly.
"""
import json
import sympy as sp

Y,A,q,Z,t = sp.symbols("Y A q Z t")
checks=[]


def qb(n,k):
    return sp.cancel(sp.prod(1-q**j for j in range(1,n+1)) /
           (sp.prod(1-q**j for j in range(1,k+1))*
            sp.prod(1-q**j for j in range(1,n-k+1))))


def U(n):
    return sp.expand(sum(qb(n,k)*sp.prod(Y-q**j for j in range(k))
          *(-A)**(n-k)*q**((n-k)*(n-k-1)//2) for k in range(n+1)))


def C(n):
    return sp.expand(sum(qb(n,k)*q**(k*(k+1)//2)
          *sp.prod(1-Y*q**j for j in range(k))*A**(n-k)
          for k in range(n+1)))


def check(name, expression):
    value=sp.cancel(expression)
    if value!=0:
        raise AssertionError((name,sp.factor(value)))
    checks.append(name)


for n in range(1,7):
    f=U(n)
    check(f"projective_ASC_qCharlier_n{n}",C(n)-q**(n*(n+1)//2)*Y**n*
          f.subs({Y:1/Y,A:-A/(q**n*Y)}, simultaneous=True))
    check(f"projective_ASC_symmetry_n{n}",f-A**n*
          f.subs({Y:Y/A,A:1/A}, simultaneous=True))
    top=sp.Poly(f,Y,A).terms()
    top=sum(c*Y**m[0]*A**m[1] for m,c in top if sum(m)==n)
    check(f"homogeneous_leading_part_n{n}",top-sp.prod(Y-q**j*A for j in range(n)))

P=9*q**4+10*q**3+6*q**2+3*q-1
h=(-9*q**3+8*q**2+5*q+5)/9
f=U(3)
check("cubic_discriminant_on_symmetry_line",sp.discriminant(f.subs(A,1),Y)
      -4*q**3*(q-1)**3*P)
check("cubic_exception_polynomial_discriminant",sp.discriminant(P,q)+807003)
assert sp.gcd(P,sp.expand(q**4*P.subs(q,1/q)))==1
checks.append("cubic_exception_no_unit_circle_roots")
for name,expr in [("F",f),("FY",sp.diff(f,Y)),("FA",sp.diff(f,A))]:
    check(f"singular_point_{name}",sp.rem(sp.expand(expr.subs({Y:h,A:1})),P,q))

B=(Z-1)*(Z-q)*(Z-q*q)
N=(Z-h+1)*(Z-h+q)*(Z-h+q*q)
R=h*B+Z*(N-B)
S=q*q+q+1
identity=-q**3*N**3+q*S*(R-B)*N**2-S*(R-B)*(R-q*B)*N+(R-B)*(R-q*B)*(R-q*q*B)
check("cubic_rational_parametrization",sp.rem(sp.expand(identity),P,q))
disc_res=sp.discriminant(sp.cancel(f.subs(Y,q*q)/A),A)
check("cubic_residual_fiber_discriminant",disc_res-
      q*q*(q-1)**2*(q+1)*(q*q+q+1)*(q**3-2*q*q+2*q+1))
assert sp.gcd(P,q**3-2*q*q+2*q+1)==1
checks.append("cubic_residual_fiber_nondegenerate_at_all_four_exceptions")

# Reconstruct the quartic residual from the polynomial definition.
f=U(4)
delta=sp.discriminant(f,A)
scale=q**8*(q-1)**6*(q+1)**2*(Y-1)**3*(Y-q)**2*(Y-q*q)
res=sp.cancel(delta/scale)
assert sp.denom(res)==1
coeff=[sp.factor(sp.expand(res).coeff(Y,j)) for j in range(7)]
check("quartic_residual_leading",coeff[6]-(q-1)**6*(q+1)**2*(q*q+q+1)**2)
v2=sp.cancel(coeff[5]/(2*coeff[6]))
v1=sp.cancel((coeff[4]/coeff[6]-v2*v2)/2)
v0=sp.cancel((coeff[3]/coeff[6]-2*v2*v1)/2)
cond0=sp.factor(sp.together(coeff[2]/coeff[6]-v1*v1-2*v2*v0).as_numer_denom()[0])
cond1=sp.factor(sp.together(coeff[1]/coeff[6]-2*v1*v0).as_numer_denom()[0])
E17=[405,2187,7087,17039,32012,49944,64233,70793,66356,53532,
     36481,21057,9808,3684,967,135,-5,-3]
E20=[243,1026,2361,2788,-151,-10440,-27054,-47148,-63160,-71788,
     -68548,-57356,-41140,-26072,-14066,-6452,-2419,-630,-85,8,3]


def poly(coeffs):
    return sum(c*q**(len(coeffs)-j-1) for j,c in enumerate(coeffs))


check("quartic_first_square_obstruction",cond0+(q-1)**8*(q+1)**4*(q*q+q+1)**4*poly(E17))
check("quartic_second_square_obstruction",cond1-(q-1)**5*(q+1)**3*(q*q+q+1)*poly(E20))

# This part uses elementary integer convolution, independently of symbolic gcd.
bezA=[35,-25,8,46,-35,17,10,41,-42,20,-15,11,-28,-12,41,-3,-1,-24,-39,39]
bezB=[9,-42,-28,-13,-23,-13,-29,27,-46,-35,2,-12,14,10,12,-34,-28]


def conv(c,d):
    result=[0]*(len(c)+len(d)-1)
    for i,x in enumerate(c):
        for j,y in enumerate(d):
            result[i+j]+=x*y
    return result


lhs=[(a+b)%101 for a,b in zip(conv(bezA,E17),conv(bezB,E20))]
assert lhs==[0]*(len(lhs)-1)+[1]
assert E17[0]%101 and E20[0]%101
checks.append("quartic_integer_convolution_Bezout_mod101")

check("ASC_quadratic_discriminant",sp.discriminant(U(2),A)
      -(q-1)*(Y-1)*((q-1)*Y+3*q+1))
check("qCharlier_quadratic_discriminant",sp.discriminant(C(2),A)
      +q*q*(q-1)*(Y-1)*((3*q+1)*Y+q-1))
classical=((sp.Rational(9,4)*A)**2-2*((1-Y)/4)*(sp.Rational(9,4)*A)
           +((1-Y)/4)*((1-Y)/4-1))
check("qCharlier_unique_quadratic_degeneration",C(2).subs(q,sp.Rational(-1,3))
      -sp.Rational(16,81)*classical)

print(json.dumps({"status":"PASS","exact_check_count":len(checks),
                  "checks":checks,"quartic_certificate_modulus":101,
                  "sympy_version":sp.__version__},indent=2))
