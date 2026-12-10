"""Independent checks of the Lommel formulas and small signed actions.

Requires python-flint (tested with 0.9.0). Only the three-term recurrence,
elementary signed-cycle tests, and direct arithmetic are used. No inputs.
"""
from math import factorial, comb, gcd, isqrt, lcm
from flint import fmpz_poly,nmod_poly

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def formulas(t,n):
    # t=2a. Return h_n / X^e as a polynomial in Y=X^2.
    e=n%2
    m=n//2
    for i in range(m+1):
        j=2*i+e
        if t==2:
            absolute=(1<<j)*comb(m+i+e,j)**2*factorial(j)
        else:
            N=n+t//2
            absolute=factorial(N+j)//((1<<j)*factorial(N-j)*factorial(j))
        yield (-1)**(m-i)*absolute

def check_signed(coeff,n,t,primes):
    m=n//2
    # At one good prime, determine the sign action via finite-field norms
    # of the irreducible factors rather than pulling the polynomial back.
    flags=[False]*4
    for p in primes:
        if p<=(n if t==2 else 2*(n+t//2)):continue
        F=nmod_poly([x%p for x in coeff],p)
        if F.degree()!=m or F[0]==0:continue
        _,factors=F.factor()
        if any(e>1 for f,e in factors):continue
        d=[f.degree() for f,e in factors]
        assert sum(d)==m
        M=lcm(*d)
        count=0
        for f,e in factors:
            u=f.degree()
            # The norm of a single root of monic f is (-1)^u f(0).
            assert int(f[u])==1
            if (M//u)%2 and pow((-1)**u*int(f[0]),(p-1)//2,p)==p-1:
                count+=u
        flags[0]|=(0<count<m)
        flags[1]|=any(prime(u) and 2*u>m and u<=m-3 for u in d)
        flags[2]|=m-1 in d
        flags[3]|=([u for u in d if u%2==0]==[2])
        if flags[0] and (flags[1] or (flags[2] and flags[3])):
            return p
    raise AssertionError((n,t,flags))

def run():
    if not __debug__:raise RuntimeError("Use assertions.")
    X=fmpz_poly([0,1]); ps=[p for p in range(3,1000) if prime(p)]
    for t in (1,3,2):
        max_m=156 if t==2 else 15
        v,h=fmpz_poly([]),fmpz_poly([1])
        mx=0; num=0
        for j in range(2*max_m+1):
            v,h=h,(2*j+t)*X*h-v
            n=j+1
            if n<2:continue
            values=[int(h[i]) for i in range(n%2,n+1,2)]
            assert h.degree()==n and all(not h[i] for i in range((n+1)%2,n,2))
            assert values==list(formulas(t,n))
            if n<4:
                from fractions import Fraction
                y=Fraction(-values[0],values[1])
                assert y>0 and isqrt(y.numerator*y.denominator)**2!=y.numerator*y.denominator
                continue
            mx=max(mx,check_signed(values,n,t,ps))
            num+=1
        assert mx<= (467 if t==2 else 223)
        print('2a =',t,'signed cases',num,'largest retained prime',mx,flush=True)

if __name__=="__main__": run()
