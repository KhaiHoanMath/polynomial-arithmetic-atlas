#!/usr/bin/env python3
"""Exact transcription certificates, not a replacement for the unbounded proofs."""
from __future__ import annotations
import json
import math
from pathlib import Path
from datetime import datetime, timezone
import sympy as S

OUT = Path(__file__).resolve().parent
Y, a, q, z, B, A, D, t, X, rho = S.symbols('Y a q z B A D t X rho')
checks = []

def check(name, condition, **metadata):
    if not bool(condition):
        raise AssertionError((name, metadata))
    checks.append({'name': name, 'passed': True, **metadata})

def zero(expr):
    return S.cancel(expr) == 0

def poch(b, base, length):
    return S.sympify(S.prod(1-b*base**j for j in range(length)))

def wall_sum(n, base, shape=a, coord=Y):
    return S.cancel((-1)**n*base**(n*(n-1)//2)*sum(
        poch(base**(-n),base,j)*base**j/poch(base,base,j)
        *poch(shape*base**(j+1),base,n-j)*coord**j
        for j in range(n+1)))

def wall_recurrence(n, base, shape=a, coord=Y):
    previous, current = S.Integer(1), coord-1+shape*base
    if n == 0:
        return previous
    for j in range(1,n):
        aj=base**j*(1-shape*base**(j+1))
        cj=shape*base**j*(1-base**j)
        ej=shape*base**(2*j-1)*(1-base**j)*(1-shape*base**j)
        previous,current=current,S.expand((coord-aj-cj)*current-ej*previous)
    return current

def charlier_sum(n, base, shape=a, coord=Y):
    return S.expand(sum(poch(base**(-n),base,j)*poch(coord,base,j)
        /poch(base,base,j)*(-base**(n+1))**j*shape**(n-j)
        for j in range(n+1)))

def laguerre_sum(n, base, shape=a, coord=Y):
    return S.expand(sum(poch(base**(-n),base,j)*poch(-coord,base,j)
        /poch(base,base,j)*base**((n+1)*j)*shape**(n-j)
        for j in range(n+1)))

for base in (S.Rational(1,2), S.Rational(2,3), S.Rational(3,2), S.Integer(2)):
    for n in range(0,9):
        w=wall_recurrence(n,base)
        check('finite_sum_equals_recurrence',zero(w-wall_sum(n,base)),q=str(base),n=n)
        check('monic_in_Y',S.Poly(w,Y).LC()==1,q=str(base),n=n)
        check('constant_term',zero(w.subs(Y,0)-(-1)**n*base**(n*(n-1)//2)*poch(a*base,base,n)),q=str(base),n=n)
        check('value_at_one',zero(w.subs(Y,1)-a**n*base**(n*n)),q=str(base),n=n)
        check('leading_shape_coefficient',S.Poly(w,a).LC()==base**(n*n),q=str(base),n=n)
        for k in range(1,n+1):
            residual=wall_recurrence(n-k,base,base**k)
            check('grid_degeneration',zero(w.subs(a,base**(-k))-Y**k*residual),q=str(base),n=n,k=k)
            check('shape_derivative_nonzero',S.diff(w.subs(Y,0),a).subs(a,base**(-k))!=0,q=str(base),n=n,k=k)
        for k in (1,2,3):
            if n:
                wr=S.Poly(w.subs(a,base**k),Y)
                lo,hi=(0,1) if base<1 else (-S.oo,0)
                check('exact_sturm_residual_location',wr.count_roots(lo,hi)==n,q=str(base),n=n,k=k)
        if n<=6:
            inv=1/base
            h=(-1)**n*inv**(-n*(n-1)//2)*wall_recurrence(n,inv)
            check('ordinary_q_charlier_transfer',zero(charlier_sum(n,base)-base**(n*(n+1)//2)*h.subs(a,-a)),q=str(base),n=n)
            check('q_laguerre_transfer',zero(laguerre_sum(n,base)-(-1)**n*base**(n*(n+1)//2)*h.subs(Y,-Y)),q=str(base),n=n)

w2=(Y-1)*(Y-q)+q**2*(q+1)*a*(Y-1)+q**4*a**2
check('symbolic_quadratic_normalization',zero(w2-wall_sum(2,q)))
check('symbolic_quadratic_recurrence',zero(w2-wall_recurrence(2,q)))
delta=(q-1)*(q**4*(q+3)*a**2-2*q**2*(q+1)*a+q-1)
check('seed_discriminant',zero(S.discriminant(w2,Y)-delta))
check('discriminant_of_discriminant',zero(S.discriminant(delta,a)-16*q**4*(q-1)**2))
rr=q**2*(q+1); cc=q**4
aa=(q-1)*z/(z*z+rr*z+cc)
yy1=1+aa*z; yy2=1+aa*cc/z
check('conic_root_1',zero(w2.subs({Y:yy1,a:aa})))
check('conic_root_2',zero(w2.subs({Y:yy2,a:aa})))
check('conic_involution',zero(yy1.subs(z,cc/z)-yy2))
norm=cc*a*a+rr*(B-1)*a+(B-1)*(B-q)
bs=(q-1)/(q+3); ast=2*(q+1)/(q*q*(q+3))
check('norm_formula',zero(norm-w2.subs(Y,B)))
check('norm_discriminant',zero(S.discriminant(norm,a)-q**4*(q-1)*(q+3)*(B-1)*(B-bs)))
check('first_exception_norm',zero(norm.subs(B,1)-q**4*a*a))
check('second_exception_norm',zero(norm.subs(B,bs)-q**4*(a-ast)**2))
check('second_exception_seed_unramified',zero(delta.subs(a,ast)-(q-1)**2))
a1=(1-q*q)/(q*q)
check('grid_shift_nonzero_norm_root',zero(norm.subs(B,q)-q**4*a*(a-a1)))
check('collision_only_at_minus_two',zero(2*q-(q+1)*(1-q*q*a1)+q*(q-1)*(q+2)))
check('minus_one_boundary',zero(w2.subs(q,-1)-(Y*Y+a*a-1)))
check('plus_one_boundary',zero(w2.subs(q,1)-(Y-1+a)**2))
C2=lambda yy,bb: yy*yy-(2*bb+1)*yy+bb*bb
check('parabolic_charlier_identity',zero(w2.subs(q,-3)-16*C2((1-Y)/4,-9*a/4)))
check('charlier_conic_root_1',zero(C2(z*z,z*z-z)))
check('charlier_conic_root_2',zero(C2((1-z)**2,z*z-z)))
for e in range(1,7):
    factor=(A*X**(2*e)-9*D*t**3-2*rho*X**e)*(A*X**(2*e)-9*D*t**3+2*rho*X**e)
    target=w2.subs({q:-3,Y:A*X**(2*e)+1,a:D*t**3})
    check('parabolic_even_factorization',S.rem(S.Poly(S.expand(target-factor),rho),S.Poly(rho*rho+A,rho)).is_zero,e=e)

for e in range(2,22):
    me=X**e-e*X+e-1
    check('morse_derivative',zero(S.diff(me,X)-e*(X**(e-1)-1)),e=e)
    check('morse_critical_values',S.rem(me-(e-1)*(1-X),X**(e-1)-1,X)==0,e=e)
for e in range(3,20,2):
    check('chebyshev_parameterization',zero(S.chebyshevt(e,(z+1/z)/2)-(z**e+z**(-e))/2),e=e)
    check('chebyshev_finite_branch_values',S.rem(S.chebyshevt(e,X)**2-1,S.diff(S.chebyshevt(e,X),X),X)==0,e=e)

for d in range(1,101):
    for power in range(1,101):
        g=math.gcd(d,2)
        check('generic_intersection_gcd_identity',g*math.gcd(power,d//g)==math.gcd(d,2*power),d=d,s=power)
for e in range(1,16):
    for power in range(1,13):
        g=math.gcd(e,power)
        for eps in (0,1):
            for char in range(g):
                count=sum(1 for v1 in range(2*e) for v2 in range(2*e)
                    if v1%2==eps and v2%2==eps and (v1+v2-2*char)%(2*g)==0)
                check('parabolic_arithmetic_action_count',count==e*e//g,e=e,s=power,epsilon=eps,character=char)

report={
 'generated_utc':datetime.now(timezone.utc).isoformat(),
 'sympy_version':S.__version__,
 'repository_snapshot':'3dbfaf20f52651a565e2a64f83d87df665ec76b3',
 'purpose':'Exact finite transcription checks. The LaTeX manuscripts supply proofs for all degrees and parameters.',
 'total_checks':len(checks),'all_passed':True,'checks':checks}
(OUT/'verify_wall_theorems.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'all_passed':True,'total_checks':len(checks),'output':str(OUT/'verify_wall_theorems.json')}))
