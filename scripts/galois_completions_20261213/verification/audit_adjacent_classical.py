#!/usr/bin/env python3
"""Independent coefficient identities for the adjacent classical theorem."""
from fractions import Fraction as Q
from math import factorial
import json
from pathlib import Path
from flint import fmpq, fmpq_poly

def rat(a):
    a=Q(a)
    return fmpq(a.numerator,a.denominator)
def const(a):return fmpq_poly([rat(a)])
X=fmpq_poly([0,1])
ONE=const(1)
def binom(a,k):
    b=Q(1)
    for j in range(k):b*=Q(a-j,j+1)
    return b
def lag(n,a):
    return fmpq_poly([rat((-1)**(n+j)*Q(factorial(n),factorial(j))*binom(n+a,n-j))
                      for j in range(n+1)])
def jac(n,a,b):
    f=const(0)
    for j in range(n+1):
        f+=rat(binom(n+a,j)*binom(n+b,n-j)/2**n)*(X-1)**(n-j)*(X+1)**j
    return f/f[n]
def he(n):
    f,g=ONE,X
    if not n:return f
    for j in range(1,n):f,g=g,X*g-j*f
    return g

def main():
    shapes=[Q(-9,10),Q(-1,2),Q(0),Q(1,3),Q(2),Q(10)]
    counts={"hermite_pairs":0,"laguerre_pairs":0,"jacobi_pairs":0}
    for n in range(2,10):
        f,g=he(n),he(n-1)
        assert f.derivative()==n*g
        assert g.derivative()==X*g-f
        assert f.gcd(g)==1 and f.gcd(f.derivative())==1 and g.gcd(g.derivative())==1
        counts["hermite_pairs"]+=1
        for a in shapes:
            f,g=lag(n,a),lag(n-1,a)
            assert X*f.derivative()==n*f+rat(n*(n+a))*g
            assert X*g.derivative()==(X-rat(n+a))*g-f
            assert f.derivative()(0)/f(0)-g.derivative()(0)/g(0)==rat(-1/(a+1))
            assert f.gcd(g)==1 and f.gcd(f.derivative())==1 and g.gcd(g.derivative())==1
            counts["laguerre_pairs"]+=1
            for b in shapes:
                f,g=jac(n,a,b),jac(n-1,a,b)
                q,d=a+b,a-b
                C=4*n*(n+q)*(n+a)*(n+b)/((2*n+q)**2*(2*n+q-1))
                assert (1-X**2)*f.derivative()==(-n*X+rat(n*d/(2*n+q)))*f+rat(C)*g
                assert (1-X**2)*g.derivative()==(rat(n+q)*X+rat((n+q)*d/(2*n+q)))*g-rat(2*n+q-1)*f
                assert f.derivative()(1)/f(1)-g.derivative()(1)/g(1)==rat((2*n+q)/(2*(a+1)))
                assert f.derivative()(-1)/f(-1)-g.derivative()(-1)/g(-1)==rat(-(2*n+q)/(2*(b+1)))
                assert f.gcd(g)==1 and f.gcd(f.derivative())==1 and g.gcd(g.derivative())==1
                counts["jacobi_pairs"]+=1
    out={"counts":counts,"degrees":list(range(2,10)),
         "shapes":[str(a) for a in shapes],"status":"passed"}
    Path(__file__).with_name('adjacent_classical_audit_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))
if __name__=='__main__':main()
