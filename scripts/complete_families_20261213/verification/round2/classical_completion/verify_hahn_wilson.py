#!/usr/bin/env python3
"""Exact identity checks for the complete fixed-pair theorems.
These check formulas, not substitutes for the uniform proofs.
"""
import json
from fractions import Fraction
from pathlib import Path
import sympy as s
Y,b,d,Z,q=s.symbols('Y b d Z q')
checks=[]
def ck(name,expr):
    assert s.cancel(s.expand(expr))==0,name
    checks.append(name)
def P(n,a): return s.prod(Y+(a+j)**2 for j in range(n))
def S(n,a,bb,c):
    return s.expand(sum(s.rf(-n,k)/s.factorial(k)*s.rf(a+bb+k,n-k)*s.rf(a+c+k,n-k)*P(k,a) for k in range(n+1)))
def W(n,a,bb,c,dd):
    T=n+a+bb+c+dd-1
    return s.expand(sum(s.rf(-n,k)*s.rf(T,k)/s.factorial(k)*s.rf(a+bb+k,n-k)*s.rf(a+c+k,n-k)*s.rf(a+dd+k,n-k)*P(k,a) for k in range(n+1)))
pairs=[(s.Rational(1,8),s.Rational(1,8)),(s.Rational(1,3),s.Rational(2,3)),(s.Rational(3,4),s.Rational(7,4)),(s.Integer(2),s.Integer(5)),(s.Rational(-1,8),s.Rational(11,8))]
for a,c in pairs:
    sig=a+c
    for n in range(1,7):
        f=S(n,a,b,c); mon=(-1)**n*f
        ck(f'hahn_symmetry_{a}_{c}_{n}', f-S(n,c,b,a))
        u=max(a,c)
        ck(f'hahn_split_fiber_{a}_{c}_{n}', mon.subs(b,-u-n+1)-P(n,u))
        ck(f'hahn_endpoint_{a}_{c}_{n}',f.subs(Y,-a*a)-s.rf(a+b,n)*s.rf(sig,n))
        z=s.Poly(s.expand(mon.subs(Y,b*Z)),b).coeff_monomial(b**n)
        ck(f'hahn_laguerre_slope_{a}_{c}_{n}',z-(-1)**n*s.factorial(n)*s.assoc_laguerre(n,sig-1,Z))
        f0=1;f1=Y-sig*b-a*c
        for j in range(1,n):
            Bj=b*(2*j+sig)+2*j*j+(2*sig-1)*j+a*c
            Cj=j*(j+sig-1)*(b+a+j-1)*(b+c+j-1)
            f0,f1=f1,s.expand((Y-Bj)*f1-Cj*f0)
        ck(f'hahn_recurrence_{a}_{c}_{n}',mon-f1)
        w0=W(n,a,b,c,0)
        ck(f'wilson_norm_{a}_{c}_{n}',w0.subs(Y,0)-s.rf(a,n)*s.rf(b,n)*s.rf(c,n))
        ck(f'wilson_zero_factor_{a}_{c}_{n}',w0.subs(b,0)+(n+sig-1)*Y*W(n-1,a,1,c,1))
        if n<=4:
            w=W(n,a,b,c,d)
            ck(f'wilson_split_fiber_{a}_{c}_{n}',w.subs(b,-a-n+1)-(-1)**n*s.rf(n+a+(-a-n+1)+c+d-1,n)*P(n,a))
            ck(f'wilson_endpoint_{a}_{c}_{n}',w.subs(Y,-a*a)-s.rf(a+b,n)*s.rf(sig,n)*s.rf(a+d,n))
    if a>0:
        # Specialize each boundary at its explicit squarefree grid fiber.
        for n in range(1,9):
            for j in range(n):
                bb=-a-j+1
                dd=-n-c
                # Here T=-j. Only k=j survives, with an explicit nonzero coefficient.
                scalar=s.rf(-n,j)*s.rf(-j,j)/s.factorial(j)*s.rf(1,n-j)*s.rf(sig+j,n-j)*s.rf(a-c-n+j,n-j)
                assert scalar!=0
                ck(f'wilson_degree_loss_grid_{a}_{c}_{n}_{j}',W(n,a,bb,c,dd)-scalar*P(j,a))
                roots=[-(a+i)**2 for i in range(j)]
                assert len(set(roots))==j
                checks.append(f'wilson_grid_distinct_{a}_{c}_{n}_{j}')
# The two exceptional arithmetic slopes.
a=s.Rational(11,8);c=s.Rational(-1,8)
f=S(2,a,b,c)
ck('hahn_exception_factors',f-(Y-s.Rational(3,4)*b+s.Rational(7,64))*(Y-s.Rational(15,4)*b-s.Rational(209,64)))
ck('hahn_exception_shifted_factors',f.subs(Y,Y-a*a)-(Y-s.Rational(3,4)*(b+s.Rational(19,8)))*(Y-s.Rational(15,4)*(b+s.Rational(11,8))))
sig=s.Rational(23,2);t=(sig*sig-q)/4
f0=s.Integer(1);f1=Y-sig*b-t
for j in range(1,3):
    Bj=b*(2*j+sig)+2*j*j+(2*sig-1)*j+t
    Cj=j*(j+sig-1)*(b*b+(sig+2*j-2)*b+t+(j-1)*sig+(j-1)**2)
    f0,f1=f1,s.expand((Y-Bj)*f1-Cj*f0)
rem=f1.subs(Y,s.Rational(15,2)*b+t-s.Rational(44,3))
ck('exceptional_cubic_remainder',rem-((35100-2592*q)*b+229325-15300*q)/54)
assert s.gcd(35100-2592*q,229325-15300*q)==1
checks.append('exceptional_cubic_no_common_zero')
A={Fraction(1,8),Fraction(1,6),Fraction(1,4),Fraction(1,3),Fraction(3,8),Fraction(1,2),Fraction(5,8),Fraction(2,3),Fraction(3,4),Fraction(5,6),Fraction(7,8),Fraction(1)}|{Fraction(2*r+3,4) for r in range(-1,46)}
Sigma={Fraction(1,4),Fraction(2,3),Fraction(3,4),Fraction(1),Fraction(5,4),Fraction(4,3),Fraction(7,4)}|{Fraction(2*r+3,2) for r in range(-1,46)}
assert len(A)==57 and len(Sigma)==54 and Sigma=={2*a for a in A}-{Fraction(1,3),Fraction(5,3),Fraction(2)}
checks.append('fifty_four_sum_lines')
report={'passed':len(checks),'checks':checks,'method':'Exact rational symbolic identities in SymPy; all-degree proof is separate.'}
p=Path(__file__).with_name('hahn_wilson_verification.json');p.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'passed':len(checks),'report':str(p)}))
