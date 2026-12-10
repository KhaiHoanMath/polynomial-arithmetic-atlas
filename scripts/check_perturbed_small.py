#!/usr/bin/env python3
"""Exact symbolic coefficient, discriminant, and resolvent checks at indices 3, 4, 5.
Requires SymPy. Run from the repository root with
python scripts/check_perturbed_small.py
"""
import json
from itertools import permutations
from sympy import symbols, expand, factor, symmetrize, discriminant, Poly, gcd, Rational

q,L,c,X,w,h,A,B,z,x,V,t=symbols('q L c X w h A B z x V t')

def carlitz(n):
    out=0
    for word in permutations(range(n)):
        desc=[i for i in range(1,n) if word[i-1]>word[i]]
        out+=x**len(desc)*q**sum(desc)
    return expand(out)

def test():
    C3,C4,C5=(carlitz(n) for n in range(3,6))
    assert expand(C3-Rational(3,2)*q**2*x-(1+2*q*x)*(1+q**2*x/2))==0
    A4=3*q+5*q**2+3*q**3
    assert expand(C4-(1+A4*x+q**2*A4*x**2+q**6*x**3))==0
    vals=[]
    for y in [3*q,q**2,q**3/3]:
        val=expand((y**3-A4*y**2+q**2*A4*y-q**6)/y**2)
        assert val==0 or len(Poly(val,q).terms())>1
        vals.append(str(val))
    assert expand(C4.subs(x,t/q**2)-(1+(3*(q+1/q)+5)*(t+t**2)+t**3))==0
    disc=discriminant(1+(L+c)*x+L*x*x+x**3,x)
    square=(L*L+(c-4)*L+1-2*c)**2
    diff=expand(disc-square)
    assert expand(diff+4*(2*L*(c**2-1)+c**3+c**2-c+7))==0
    assert gcd(Poly(diff.coeff(L),c), Poly(diff.subs(L,0),c)).degree()==0
    r1=disc.subs(L,-1)
    r2=disc.subs(L,11)-r1
    assert expand(r1+c*(4*c**2-13*c+32))==0
    assert expand(r2+24*(c-64)*(c+4))==0
    assert gcd(Poly(r1,c), Poly(r2,c)).degree()==0
    residue=(1+t)*(t**2+(1/V-2)*t+1)
    assert Poly(expand(V*(C4.subs(x,t/q**2).subs(q,3*V)-residue)),V,t,modulus=3).is_zero
    assert expand(V**2*discriminant(t**2+(1/V-2)*t+1,t)-(1-4*V))==0
    A5=4*q+9*q**2+9*q**3+4*q**4
    B5=6*q**3+16*q**4+22*q**5+16*q**6+6*q**7
    assert expand(C5-(1+A5*x+B5*x**2+q**5*A5*x**3+q**10*x**4))==0
    y1,y2,y3,y4=symbols("y1:5")
    R=(z-y1*y2-y3*y4)*(z-y1*y3-y2*y4)*(z-y1*y4-y2*y3)
    S,rem,E=symmetrize(R,y1,y2,y3,y4,formal=True)
    assert rem==0
    Rshift=expand(S.subs(dict(zip([e[0] for e in E],[A+h,B,X*A,X**2]))).subs(z,w+2*X))
    assert expand(Rshift+X**2*h**2-w**3-(6*X-B)*w**2-X*(A**2+A*h+8*X-4*B)*w)==0
    # Put h=q^3*c; c here can represent any polynomial of higher order.
    bracket=expand(w**2+(6*q**5-B5)*w+q**5*(A5**2+A5*q**3*c+8*q**5-4*B5))
    assert bracket.coeff(w,1).coeff(q,3)==-6
    assert bracket.coeff(w,1).coeff(q,4)==-16
    assert bracket.subs(w,0).coeff(q,7)==16
    assert bracket.subs(w,0).coeff(q,8)==48
    assert expand(bracket.subs(w,6*q**3)).coeff(q,7)==-80
    assert expand(bracket.subs(w,Rational(8,3)*q**4)).coeff(q,8)==Rational(112,9)
    assert Poly(expand((3**3*C5.subs({x:w/3**5,q:9*V})-w*(4*V+2*V**3*w+4*V**6*w**2))),V,w,modulus=3).is_zero
    assert expand(discriminant(4*V+2*V**3*w+4*V**6*w**2,w)-4*V**6*(1-16*V))==0
    return dict(indices=[3,4,5],cubic_candidates=vals,cubic_discriminant=str(disc),cubic_square_difference=str(factor(diff)),cubic_minus_one=str(factor(r1)),cubic_value_difference=str(factor(r2)),quartic_shifted_resolvent=str(Rshift),quartic_obstructions=['-80','112/9','48'])

if __name__=='__main__':
    print(json.dumps(test(),indent=2))
