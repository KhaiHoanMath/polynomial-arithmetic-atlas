"""Character tests of Article 11, section 6, for natural coefficient multipliers.

Example: python3 exponential_section.py 3 0 3 3
The inputs, in order, are the factorial step D, residue r, folded degree n
and substitution exponent d. Only d is factored. Large d can take time.
"""
import argparse
from math import factorial, isqrt
from sympy import factorint
from flint import fmpz_poly

def is_square(t):
    return t >= 0 and isqrt(t)**2 == t

def character(t, d, primes):
    """Fundamental discriminant if sqrt(t) belongs to Q(zeta_d), else None."""
    assert t != 0
    a=abs(t)
    c=1 if t>0 else -1
    for p in primes:
        parity=0
        while a%p==0:
            a//=p
            parity ^= 1
        if parity:
            c*=p
    if not is_square(a):
        return None
    m=c if c%4==1 else 4*c
    return m if d%abs(m)==0 else None

def classify(D,r,n,d,negative=False):
    if not (2<=D<=12 and 0<=r<=D and n>=3 and d>=1):
        raise ValueError("Require 2 <= D <= 12, 0 <= r <= D, n >= 3 and d >= 1.")
    N=D*n+r
    M=factorial(N)
    c=[M//factorial(D*j+r) for j in range(n+1)]
    if negative:
        c=[(-1)**(n-j)*a for j,a in enumerate(c)]
    f=fmpz_poly(c)
    delta=(-1)**(n*(n-1)//2)*int(f.resultant(f.derivative()))
    lam=(-1)**n*c[0]
    alternating=is_square(delta)
    primes=[int(x) for x in factorint(d)]
    phi=d
    for p in primes:
        phi=phi//p*(p-1)
    h=character(delta,d,primes)
    restriction='none'
    if h is not None and not alternating:
        restriction=f'sign(sigma) = Kronecker({h},u)'
    J=1
    parity='none'
    if d%2==0:
        a=character(lam,d,primes)
        b=character(lam*delta,d,primes)
        if a is not None:
            parity=f'(-1)^sum(v) = Kronecker({a},u)'
            J=2
        elif b is not None:
            parity=f'(-1)^sum(v) = sign(sigma) * Kronecker({b},u)'
            J=2
    index=(2 if alternating or restriction!='none' else 1)*J
    size=factorial(n)*phi*d**n//index
    return dict(degree=n*d,base=('A' if alternating else 'S')+str(n),
                order=size,sign_constraint=restriction,rotation_constraint=parity)

if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__)
    for name in 'Drnd':
        q.add_argument(name,type=int)
    q.add_argument('--negative',action='store_true',help='replace the inner variable Y by -Y')
    args=q.parse_args()
    print('Labels (i,j) map to (sigma(i), u*j+v_i) with u a unit modulo d.')
    for k,v in classify(**vars(args)).items():
        print(k,'=',v)
