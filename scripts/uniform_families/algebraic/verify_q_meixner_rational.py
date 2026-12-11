#!/usr/bin/env python3
"""Exact low-degree identities and resultant certificates for q-Meixner.

The all-degree conclusions use the uniform proofs in the accompanying text.
"""
import json
import sympy as sp
q,B,v,u,w,Z,Y,T,z=sp.symbols("q B v u w Z Y T z")
checks=[]


def check(name,expr):
    value=sp.cancel(expr)
    if value!=0:
        raise AssertionError((name,sp.factor(value)))
    checks.append(name)


S=q*q+q+1
P=9*q**4+10*q**3+6*q*q+3*q-1
A5=5*q**5+13*q**4+27*q**3+25*q*q+8*q+3
Pr=sp.expand(q**4*P.subs(q,1/q))
Ar=sp.expand(q**5*A5.subs(q,1/q))
Sigma=-B**3*q**9*(q+1)*Pr+B*B*q**6*A5+B*q**3*Ar-(q+1)*P
E=S*S*(v+1)*(v-1)**2+9*q*q*(v+1)**2-3*q*S*(v+2)
L=3*q*q*(v+2)*(1-B*q)-(q+1)*S*(v+1)*(v-1)**2*(1-B*q*q)
check("cubic_shape_locus_resultant",sp.resultant(E,L,v)
      -243*q**3*(q-1)**3*(q+1)**2*S*Sigma)
check("cubic_qCharlier_specialization",Sigma.subs(B,0)+(q+1)*P)
check("cubic_bad_v_minus2",E.subs(v,-2)+9*(q+1)**2*(q*q+1))
check("cubic_bad_v_minus1",E.subs(v,-1)+3*q*S)
check("cubic_bad_v_plus1",L.subs(v,1)-9*q*q*(1-B*q))

ell=-((q+1)*(v**3-3*v)+2)/q
C=(q-1)*(ell-2)
r=(u-1)*(u-v)
res_cubic=sp.resultant(u**3-3*u-w,Z-r,u)
expected_cubic=Z**3-3*(v+2)*Z**2+3*(v+1)*(w+2)*Z+(w+2)*(v**3-3*v-w)
check("cubic_parameter_characteristic_polynomial",res_cubic-expected_cubic)
check("cubic_ell_nonconstant_denominator",ell-2+(q+1)*(v-1)**2*(v+2)/q)
J2=(q+1)*(v+1)*(v-1)**2/(3*q*(v+2))
J3=(q+1)*(v-1)**4/(27*q*q*(v+2))
K=sp.factor(J2*S/q)
Bv=(K-1)/(q*(K*q-1))
d1=1-Bv*q;d2=1-Bv*q*q;d3=1-Bv*q**3
check("cubic_first_ratio_match",q*d1/(S*d2)-J2)
diff=sp.together(q**3*d1*d1/(S**3*d2*d3)-J3).as_numer_denom()[0]
assert sp.rem(sp.Poly(diff,v,domain=sp.QQ.frac_field(q)),sp.Poly(E,v,domain=sp.QQ.frac_field(q))).is_zero
checks.append("cubic_second_ratio_mod_shape_equation")
kappa=S*C/(3*q*q*d1*(v+2))
check("cubic_scale_match",kappa*(-3*(v+2)/C)+S/(q*q*d1))

norm_numerator=(u-1)*(u+2)*(u*u+u*v+v*v-3)
trace_numerator=3*(v+2)-r
check("cubic_residual_norm",sp.cancel(-(w+2)*(v**3-3*v-w)/r).subs(w,u**3-3*u)-norm_numerator)
check("cubic_residual_discriminant",trace_numerator**2-4*norm_numerator
      +3*(u-2)*(u+2)*(u+v+1)**2)
check("cubic_v2_pole_denominator",(u**3-3*u+q*ell+2-2*q).subs(v,2)
      -(u**3-3*u-4*q-2))
check("cubic_v2_pole_discriminant",sp.discriminant(u**3-3*u-4*q-2,u)
      +432*q*(q+1))

# Quartic normal form and scale-independent coefficients.
h=u*(u-3)*(u-v)
res_quartic=sp.resultant(u**4-4*u**3-w,Z-h,u)
expected_quartic=Z**4+4*(v-4)*Z**3-2*w*(v*v+2*v+3)*Z*Z
expected_quartic+=4*w*v*(w+27)*Z+w*(w+27)*(v**4-4*v**3-w)
check("quartic_parameter_characteristic_polynomial",res_quartic-expected_quartic)
C4=27*(q*q-1)
gam1=4*(v-4)/C4
gam2=54*(v*v+2*v+3)*(q+1)/(q*C4**2)
gam3=2916*v*(q+1)/(q*q*C4**3)
gam4=19683*(q+1)**2/(q**3*S*C4**4)
check("quartic_J2",gam2/gam1**2-27*(q+1)*(v*v+2*v+3)/(8*q*(v-4)**2))
check("quartic_J3",gam3/gam1**3-729*v*(q+1)/(16*q*q*(v-4)**3))
check("quartic_J4",gam4/gam1**4-19683*(q+1)**2/(256*q**3*S*(v-4)**4))

W=v*v+2*v+3
N=27*z*(z+2)*W
D=8*(z+1)*(v-4)**2
V=(z+1)*(v**4-4*v**3)+27*(z+2)
E3=2*(z+2)*(v-4)*W*W-v*(z+1)*(D-N)
E4=32*(z+2)*(v-4)**2*W**3-z*(D-N)*((z+1)*D-(z+2)*N)
res3=sp.resultant(V,E3,v)
res4=sp.resultant(V,E4,v)
P13=sp.cancel(res3/(19683*(z+2)**2))
P25=sp.cancel(res4/(531441*(z+2)**3))
assert sp.denom(P13)==1 and sp.denom(P25)==1
P13=sp.Poly(P13,z);P25=sp.Poly(P25,z)
assert P13.degree()==13 and P25.degree()==25
assert P13.LC()==17537553 and P25.LC()==307565765227809
checks.append("quartic_two_integer_resultants")
c13=[int(a) for a in P13.all_coeffs()]
c25=[int(a) for a in P25.all_coeffs()]
assert [a%5 for a in c13]==[3,4,1,3,1,3,4,1,0,3,0,4,3,3]
assert [a%5 for a in c25]==[4,3,0,2,1,0,1,0,2,3,2,3,1,3,0,3,1,4,0,3,1,0,2,2,3,3]
checks.append("quartic_resultant_reductions_mod5")


def conv(a,b):
    result=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j]+=x*y
    return result


bezA=[2,-2,0,0,-2,0,2,-2,1,-1,-2,0,-1,-2,-2,-1,2,0,0,-1,0,-1,-2]
bezB=[1,0,-1,-2,0,-1,-1,0,2,-1,-1]
lhs=[(a+b)%5 for a,b in zip(conv(bezA,c13),conv(bezB,c25))]
assert lhs==[0]*(len(lhs)-1)+[1]
checks.append("quartic_Bezout_pure_integer_convolution_mod5")

# Exact degree-two discriminant degeneration.
bb=q*(q+1)/(1-B*q)
cc=q**4/((1-B*q)*(1-B*q*q))
check("quadratic_degenerate_shape",(bb*bb-4*cc).subs(B,(3*q+1)/(q*q*(1-q))))

print(json.dumps({"status":"PASS","exact_check_count":len(checks),
                  "checks":checks,"quartic_P13_coefficients":c13,
                  "quartic_P25_coefficients":c25,
                  "sympy_version":sp.__version__},indent=2))
