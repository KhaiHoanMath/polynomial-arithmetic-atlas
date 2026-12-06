"""Exact certificate of squarefreeness for principal F_{pq}, every prime p>q,
for the fixed q-values listed below. Requires Python 3, sympy and python-flint.
Use: python atlas4_fekete_squarefree.py [q ...]. No external data is read.
"""
from functools import lru_cache
from math import gcd, prod
import sys
import os
# Consistent exact polynomial backend, including moduli larger than a machine word.
os.environ['SYMPY_GROUND_TYPES']='python'
import sympy as sp
from flint import fmpz

X,Y = sp.symbols('X Y')
FACTORS = {}
FACTORS[3] = {
    2: 12, 3: 9,
}
FACTORS[5] = {
    2: 32, 5: 35, 11: 6, 17: 4,
}
FACTORS[7] = {
    2: 92, 3: 18, 5: 8, 7: 77,
    31: 6, 101: 4,
}
FACTORS[11] = {
    2: 234, 5: 70, 7: 6, 11: 209,
    13: 4, 61: 4, 67: 4, 97: 6,
    389: 4, 419: 4, 661: 4, 2348809: 4,
}
FACTORS[13] = {
    2: 384, 3: 108, 13: 299, 29: 6,
    41: 4, 3779: 6, 39775009: 4, 309200937907: 4,
    23123499382283: 4,
}
FACTORS[17] = {
    2: 1120, 13: 6, 17: 527, 53: 4,
    373: 4, 829: 6, 1867: 4, 1871: 6,
    5021: 4, 16631: 4, 18793: 4, 88721: 4,
    1493567: 4, 1909619: 4, 335827199402398547: 4, 372897360203158223: 4,
}
FACTORS[19] = {
    2: 700, 3: 540, 5: 8, 11: 4,
    19: 665, 31: 6, 79: 6, 197: 4,
    479: 4, 1601: 6, 1621: 4, 3041: 4,
    6379: 4, 94841: 4, 160081: 4, 1333467880001: 4,
    448489717662138584252011: 4, 9469883017969425542718096350521: 4,
}
FACTORS[23] = {
    2: 1052, 11: 418, 23: 989, 41: 8,
    61: 4, 73: 8, 191: 6, 193: 10,
    571: 4, 601: 4, 653: 4, 2351: 4,
    23857: 4, 25919: 6, 3495917: 4, 4826027: 4,
    301848731: 4, 11770575863: 4, 160517189354957: 4, 232535890524799589277569: 4,
    51737792865894078660835403: 4, 10250771325652408167116478350228447: 4,
}

@lru_cache(None)
def certify_prime(n):
    """Verify a Lucas primality certificate; FLINT only proposes factors of n-1."""
    if n==2: return
    assert n>2 and n%2
    factors = [(int(q),int(e)) for q,e in fmpz(n-1).factor()]
    assert prod(q**e for q,e in factors)==n-1
    for q,_ in factors: certify_prime(q)
    for a in range(2,n):
        if pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//q,n)-1,n)==1 for q,_ in factors):
            return
    raise AssertionError(('missing primality witness',n))

def polynomial_power(z,e,h):
    result = h.one
    z %= h
    while e:
        if e&1: result=result*z%h
        z=z*z%h
        e//=2
    return result

def lift_linear(p,q,h):
    """The rational triple root reduces to a double root of F/C."""
    a=int(-h.TC())%p
    assert a not in (0,1) and pow(a,q,p)!=1
    z = a if pow(a,p-1,p*p)!=1 else a+p
    assert pow(z,p-1,p*p)!=1
    modulus=p**3
    def geom(v,e):
        return (pow(v,e,modulus)-1)*pow(v-1,-1,modulus)%modulus
    value=(geom(z,p*q)-geom(pow(z,p,modulus),q)-geom(pow(z,q,modulus),p)+1)%modulus
    assert value%(p*p)==0 and value!=0
    return value//(p*p)

def lift_quadratic(p,q,h):
    """Evaluate F_{pq} in (Z/p²Z)[X]/lift(h), with degree only two."""
    a,b = map(int,h.all_coeffs()[1:])
    modulus=p*p
    one,zero,z = (1,0),(0,0),(0,1)
    def plus(v,w):return ((v[0]+w[0])%modulus,(v[1]+w[1])%modulus)
    def times(v,w):
        c=v[1]*w[1]
        return ((v[0]*w[0]-b*c)%modulus,(v[0]*w[1]+v[1]*w[0]-a*c)%modulus)
    def power_sum(u,n):
        acc_pow,acc_sum,block_pow,block_sum=one,zero,u,one
        while n:
            if n&1:
                acc_sum=plus(acc_sum,times(acc_pow,block_sum))
                acc_pow=times(acc_pow,block_pow)
            block_sum=plus(block_sum,times(block_pow,block_sum))
            block_pow=times(block_pow,block_pow)
            n//=2
        return acc_pow,acc_sum
    xp=power_sum(z,p)[0]
    xq=power_sum(z,q)[0]
    a0,b0=power_sum(z,p*q)[1]
    a1,b1=power_sum(xp,q)[1]
    a2,b2=power_sum(xq,p)[1]
    A=(a0-a1-a2+1)%modulus
    B=(b0-b1-b2)%modulus
    assert A%p==B%p==0 and (A or B)
    return (A//p,B//p)

def check(q):
    certify_prime(q)
    pencil = X**q-1-Y*sum(X**j for j in range(1,q))
    W = sp.Poly(sp.discriminant(pencil,X),Y,domain=sp.ZZ)
    assert W.degree()==2*q-2 and abs(W.LC())==(q-1)**(q-3) and abs(W.TC())==q**q
    factors=FACTORS[q]
    for p in factors:certify_prime(p)
    assert prod(p**e for p,e in factors.items())==abs(W.discriminant())
    lifts=[]
    for p in sorted(factors):
        if p<=q: continue
        B=sp.Poly(W,Y,modulus=p)
        D=B.gcd(B.diff())
        if D.degree()==0: continue
        y=sp.Poly(Y,Y,modulus=p)
        E=D.gcd(polynomial_power(y,p,D)-y).monic()
        roots=E.ground_roots()
        assert list(roots.values())==[1]*E.degree()
        for mu in roots:
            m=int(mu)%p
            assert m
            H=sp.Poly(X**(q+1)-(1+m)*X**q+(m-1)*X+1,X,modulus=p)
            G=H.gcd(H.diff())
            for h,e in G.factor_list()[1]:
                h=h.monic()
                if h.degree()==1 and e==1: continue
                if (h.degree(),e)==(1,2): evidence=lift_linear(p,q,h)
                elif (h.degree(),e)==(2,1): evidence=lift_quadratic(p,q,h)
                else: raise AssertionError(('unexpected factor',q,p,m,h,e))
                lifts.append((p,m,h.degree(),e,evidence))
    print('q',q,'possible primes',sum(p>q for p in factors),'lift checks',len(lifts),flush=True)
    for row in lifts: print(' ',row,flush=True)

if __name__=='__main__':
    for q in (map(int,sys.argv[1:]) if sys.argv[1:] else sorted(FACTORS)): check(q)
