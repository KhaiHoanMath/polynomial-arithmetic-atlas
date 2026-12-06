"""Check the Stern full-symmetric sweep with an independent quadratic power-sum formula.
Usage: python3 atlas4_stern_sweep_verify.py [largest index exponent]
"""
from math import isqrt
import sys

def prime_list(bound):
    return [p for p in range(3,bound+1,2) if all(p%a for a in range(2,isqrt(p)+1))]

def unsigned_resultant(n,p):
    c=(n-2)%p
    if c==0:
        return (pow(-2,n,p)+5)%p
    a=(n-1)%p
    q=(-n*c)%p
    # If u,v are roots of the critical quadratic and w=c*u,
    # z=c*v, then q=w*z, a=w+z. Compute L_{n-1},L_n,
    # L_j=w^j+z^j, by reading binary digits and doubling.
    left,right,product=2,a,1
    for bit in bin(n-1)[2:]:
        even=(left*left-2*product)%p
        odd=(left*right-a*product)%p
        next_even=(right*right-2*product*q)%p
        product=(product*product)%p
        if bit=='0':
            left,right=even,odd
        else:
            left,right=odd,next_even
            product=product*q%p
    value=pow(-n,n,p)+5*pow(c,n-2,p)+(2*right-n*left)*pow(c,-1,p)
    return value%p

def verify(n,qs):
    # A negative discriminant gives an odd complex conjugation.
    if n%4 in (0,1):
        return True
    if n%8 in (2,7):
        return True
    for p,nonres in qs:
        # Here n=2 or 3 mod 4, so the sign (-1)^(n(n-1)/2+1) is positive.
        if unsigned_resultant(n,p) in nonres:
            return True
    return False

if __name__=='__main__':
    limit=int(sys.argv[1]) if len(sys.argv)>1 else 1000000
    qs=[]
    for p in prime_list(251):
        squares={i*i%p for i in range(p)}
        qs.append((p,set(range(p))-squares))
    for n in range(4,limit+1):
        assert verify(n,qs),n
    print('Independent exact checks passed for',max(0,limit-3),'indices through',limit)
