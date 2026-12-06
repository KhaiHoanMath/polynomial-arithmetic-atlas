"""Exact rational Galois-group decision for Stern indices 2^k+1 and 2^k-3.
The proofs of the signed congruences and alternating containment are in
atlas4_stern_plus_group.md. Uses only standard Python.
"""
from functools import lru_cache
from math import isqrt
import argparse

def power_linear(k,modulus=None):
    c=k-2
    a=k-1
    bc=k*c
    exponent=k
    u,v=1,0
    s,t=0,1
    while exponent:
        if exponent&1:
            u,v=u*s+bc*v*t,u*t+v*s+a*v*t
            if modulus:
                u%=modulus
                v%=modulus
        exponent//=2
        if exponent:
            s,t=s*s+bc*t*t,2*s*t+a*t*t
            if modulus:
                s%=modulus
                t%=modulus
    return u,v

def discriminant(k):
    assert k>=4
    c=k-2
    u,v=power_linear(k)
    term=c**(k-2)
    u+=2*c*term
    v+=term
    sign=(-1)**(k*(k-1)//2+1)
    answer,remainder=divmod(sign*(u*u+(k-1)*u*v-k*c*v*v),term*c*c)
    assert not remainder
    return answer

@lru_cache(maxsize=250000)
def modular_discriminant(k,p):
    # Callers use a positive exponent representative at least 4. The
    # quadratic ring calculation only requires k modulo p and bounded
    # powers modulo p^2-1, together with k mod p in the non-semisimple case.
    c=k-2
    if c%p==0:
        value=(pow(-2,k,p)+5)%p
    else:
        u,v=power_linear(k,p)
        t=pow(c,k-2,p)
        u=(u+2*c*t)%p
        v=(v+t)%p
        value=((u*u+(k-1)*u*v-k*c*v*v)*pow(pow(c,k,p),-1,p))%p
    return (value if (k*(k-1)//2)%2 else -value)%p

def primes(bound):
    for p in range(3,bound+1,2):
        if all(p%i for i in range(3,isqrt(p)+1,2)):
            yield p

def fast_symmetric(k,qs):
    if k%4 in (0,1):return 'real'
    if k%8 in (2,7):return 'dyadic'
    for p in qs:
        period=p*(p*p-1)
        n=k%period
        if n<4:n+=period
        if pow(modular_discriminant(n,p),(p-1)//2,p)==p-1:
            return p
    return None

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--index',type=int,help='index exponent k in 2^k+1 or 2^k-3')
    mode.add_argument('--verify-through',type=int,help='verify symmetric-group witnesses for 4<=k<=N in the plus branch')
    parser.add_argument('--branch',choices=['plus','minus'],default='plus')
    parser.add_argument('--print-discriminant',action='store_true')
    parser.add_argument('--prime-limit',type=int,default=251)
    args=parser.parse_args()
    if args.index is not None:
        k=args.index
        if args.branch=='minus':
            if k<3:parser.error('minus branch requires k>=3')
            print('Symmetric',k-2)
        elif k<1:parser.error('plus branch requires k>=1')
        elif k<=3:print('Trivial')
        else:
            d=k-1-(k%2)
            w=fast_symmetric(k,tuple(primes(args.prime_limit)))
            if w and not args.print_discriminant:
                print('Symmetric',d,'certificate',w)
            else:
                D=discriminant(k)
                print('Alternating' if D>=0 and isqrt(D)**2==D else 'Symmetric',d)
                if args.print_discriminant:print(D)
    else:
        qs=tuple(primes(args.prime_limit))
        counts={}
        left=[]
        for k in range(4,args.verify_through+1):
            witness=fast_symmetric(k,qs)
            if witness is None:
                left.append(k)
            else:
                label=witness if isinstance(witness,str) else 'odd prime'
                counts[label]=counts.get(label,0)+1
        print('verified through',args.verify_through,'prime limit',args.prime_limit,counts)
        print('unresolved by witnesses:',left)
        if left:raise SystemExit(1)
