"""Independent enumeration for Section 6 with an integer product as the final test.

Requires only Python 3.9 or later.  There is no bound on the block count besides
s*k=n, k even and s>1 odd.  All odd endpoint pairs and all such sizes are tested.
"""
from fractions import Fraction as Q
from math import gcd, isqrt, prod

def divisors(n):
    return {v for u in range(1,isqrt(n)+1) if n%u==0 for v in (u,n//u)}

def odd_factorizations(limit):
    # Append each prime power to the odd integers it divides exactly.
    factors={t:[] for t in range(1,limit,2)}
    for p in range(3,limit,2):
        if factors[p]:
            continue
        power,r=p,1
        while power<limit:
            for j in range(1,(limit-1)//power+1,2):
                if j%p:
                    factors[j*power].append((p,r))
            power*=p
            r+=1
    return factors

def retain(T,t,s,k,F):
    if F==[(T,1)]:
        return gcd(T-2,t)%s==0
    for p,r in F:
        g=gcd(r,t)
        if len(F)>1 and p>k:
            return False
        if (t//g)>k*(p-2):
            return False
        if g==1:
            if k%p:
                return False
            # The necessary relation (t+p-2) | k*gcd(t,p-2) suffices here.
            # We deliberately omit the additional test k | (t+p-2).
            if t>k and (k*gcd(t,p-2))%(t+p-2):
                return False
    return True

def lower_exponent(T,p,r):
    # Specialization of T*L_T to s=3.  Then J=0 and H dominates when r=2.
    if r==1:
        return 2*T//3-p
    if r==2:
        return (T*(Q(5,6)-Q(5,2*p)))//1
    return (T*(Q(2*r,3)-Q(p,p-1)))//1

def main():
    factors=odd_factorizations(2**19)
    checked=0
    hits=[]
    for u in range(3,20):
        a=2**u
        n=a-2
        sizes=[(s,n//s) for s in divisors(n//2) if s>1]
        for c in range(1,a//2,2):
            b=a-c
            for s,k in sizes:
                checked+=1
                if retain(b,c,s,k,factors[b]) and retain(c,b,s,k,factors[c]):
                    hits.append((a,c,s))
    print('triples checked',checked)
    if checked!=4852110 or len(hits)!=11:
        raise ArithmeticError(checked,hits)
    for a,c,s in hits:
        b,n=a-c,a-2
        if s!=3 or factors[c]!=[(c,1)] or factors[b]==[(b,1)]:
            raise ArithmeticError(a,c,s)
        exponents=[(p,lower_exponent(b,p,r)) for p,r in factors[b]]
        if min(e for p,e in exponents)<0 or prod(p**e for p,e in exponents)<=c*6**n:
            raise ArithmeticError(a,c,s,exponents)
        print(a,c,s,'exponents',exponents)
    print('survivors',len(hits),'all give W > log(6)')

if __name__=='__main__':
    main()
