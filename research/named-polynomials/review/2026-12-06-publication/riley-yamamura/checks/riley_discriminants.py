"""Exact polynomial identities in the Riley discriminant supplement.

Requires python-flint. With no arguments checks degrees through 240.
Pass the largest |q| as first command-line argument to change the range.
"""
from math import gcd
import sys
from flint import fmpz_poly

X=fmpz_poly([0,1])
A=X*X+2

def check(q,f):
    h=4*q-1;d=f.degree()
    expected=(h*X+2)**2
    derivative_term=X*(X*X+4)**2*f.derivative()**2
    assert (derivative_term-expected)%f==0
    # Evaluate the integer homogeneous form H^d P(-2/H) by Horner.
    a=list(map(int,f.coeffs()))
    numerator=a[-1];power=1
    for c in a[-2::-1]:
        power*=h
        numerator=-2*numerator+c*power
    disc=int(f.discriminant())
    assert abs(disc)*(h*h+1)==2*abs(numerator)
    assert (disc>0)==(d//2%2==0)
    if q==-46:
        assert disc%(71**2)==0 and (disc//71**2)%71==39
    assert gcd(disc,2*h*(h*h+1))==1
    assert int(f.resultant(X*X+4))==(h*h+1)//2

if __name__=='__main__':
    bound=int(sys.argv[1]) if len(sys.argv)>1 else 120
    for sign in (-1,1):
        prev=fmpz_poly([1])
        cur=(1-X if sign==1 else A-(1-X))
        for k in range(1,bound+1):
            check(sign*k,cur)
            prev,cur=cur,A*cur-prev
    print(f'{2*bound} twist parameters checked through degree {2*bound}.')

