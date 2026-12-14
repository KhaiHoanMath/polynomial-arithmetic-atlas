#!/usr/bin/env python3
"""Exact finite certificates for the rational quartics and sextic."""
import os
os.environ['SYMPY_GROUND_TYPES']='python'
import hashlib,json,pathlib
import sympy as S
x,y,z=S.symbols('x y z'); checks=[]
def test(name,condition):
    assert condition,name
    checks.append({'name':name,'pass':True})
def zero_mod(f,p):return S.Poly(f,x,modulus=p).is_zero
f1=x**4-4*x**3+28;f2=x**4-4*x**3+31
cubic=x**3+x**2-x+1
for i,f in enumerate([f1,f2],1):
    test(f'quartic {i} modulo 3 product',zero_mod(f-(x+1)*cubic,3))
test('cubic modulo 3 irreducible',all(int(cubic.subs(x,j))%3 for j in range(3)))
for name,f,p,q1,q2 in [
    ('first',f1,13,x*x+3*x+5,x*x+6*x+3),
    ('second',f2,23,x*x+9*x+5,x*x+10*x-3)]:
    test(name+' quadratic product',zero_mod(f-q1*q2,p))
    for i,q in enumerate([q1,q2]):
        test(name+f' quadratic {i} irreducible',S.legendre_symbol(S.discriminant(q,x),p)==-1)
test('first quartic discriminant',S.discriminant(f1,x)==448**2)
test('second quartic discriminant',S.discriminant(f2,x)==992**2)
r1=z**3-7*z-7;r2=z**3-31*z-62
test('first cubic resolvent',S.expand((y**3-112*y-448).subs(y,4*z)-64*r1)==0)
test('second cubic resolvent',S.expand((y**3-124*y-496).subs(y,2*z)-8*r2)==0)
test('first cyclic cubic discriminant',S.discriminant(r1,z)==49)
test('second cyclic cubic discriminant',S.discriminant(r2,z)==124**2)
for name,poly,p in [('first',r1,7),('second',r2,31)]:
    coefficients=S.Poly(poly,z).all_coeffs()
    test(name+' cubic Eisenstein at '+str(p),
         coefficients[0]%p!=0 and all(c%p==0 for c in coefficients[1:])
         and coefficients[-1]%(p*p)!=0)
f=x**6-6*x**5+3124;h=x**3-11*x**2+5*x+14;r=13*x*x+8*x-4
test('sextic discriminant',S.discriminant(f,x)==(216*3124**2)**2)
test('sextic factorization modulo 31',zero_mod(f-(x+1)*(x+14)*(x-10)*h,31))
test('cubic Frobenius remainder',S.rem(x**31-x-r,h,domain=S.GF(31))==0)
test('cubic Bezout identity',zero_mod((8*x-10)*h+(-3*x*x+7*x-12)*r-1,31))
test('linear factors modulo 31 distinct',len({-1%31,-14%31,10})==3)
test('valuation data',3124%4==0 and 3124%8!=0 and 3124%11==0 and 3124%121!=0)
test('block stabilizers exclude order five',48%5!=0 and 72%5!=0)
HERE=pathlib.Path(__file__).resolve().parent
out={'status':'PASS','check_count':len(checks),'checks':checks,
     'source_sha256':hashlib.sha256((HERE/'explicit_rational_specializations.tex').read_bytes()).hexdigest(),
     'verifier_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()}
(HERE/'explicit_specializations_verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','check_count':len(checks)}))
