"""Independent lower bounds on the Kummer kernel at selected exponents.

A prime splitting the seed and cyclotomic fields yields an actual
translation via Frobenius. Reduction of ratios tests whether some
coordinate difference is a unit modulo ell. The product test measures
the simultaneous action on the product of the chosen radicals.
"""
from math import gcd, factorial, lcm
from sympy import factorint, isprime, totient
from flint import nmod_poly

def conductor(a):
    b = -1 if a < 0 else 1
    for p,v in factorint(abs(a)).items():
        if v % 2:
            b *= p
    return abs(b if b%4 == 1 else 4*b)


def witness(n, eps, c, d):
    if c == -144:
        assert n == 4
        delta = 160557
        if d % 2:
            seed = [144,eps,0,0,1]
            h,m,t,C = 4,d,d,144
        else:
            # eta = 1 or i multiplies every root. Ratios are unchanged
            # and eta^4 = 1. The radical exponent is d/2.
            seed = [12,-7,2,-2,1]
            h,m,t,C = 4,d//2,lcm(d,4 if eps==1 else 1),12
    else:
        assert c==2 and n in (4,6)
        delta = -83 if n==4 else 30533
        h,m,t,C = n-1,d,d if eps==1 else 2*d,-2*eps
        seed = [2*eps]+[eps**(h-i) for i in range(1,h+1)]
    primes = set(factorint(m))
    kappa = 2 if t%conductor(delta)==0 else 1
    J = 2 if m%2==0 and any(t%conductor(a)==0 for a in (C,C*delta)) else 1
    image = m//J
    phis = set(factorint(image))
    p_used = []
    for k in range(1,100000):
        p = k*t+1
        if not isprime(p) or (2*C*delta)%p==0:
            continue
        roots = nmod_poly(seed,p).roots()
        if len(roots)!=h:
            continue
        rr = [int(r) for r,_ in roots]
        if kappa==2:
            assert pow(delta,(p-1)//2,p)==1
        y = pow(C,(p-1)//m,p)
        assert pow(y,image,p)==1
        found = {q for q in primes if len({pow(r,(p-1)//q,p) for r in rr})>1}
        prod = {q for q in phis if pow(y,image//q,p)!=1}
        if found or prod or not p_used:
            p_used.append((p,tuple(sorted(found)),tuple(sorted(prod))))
        primes -= found
        phis -= prod
        if not (primes or phis):
            break
    assert not primes and not phis and p_used,(n,eps,c,d,primes,phis)
    order = factorial(h)*int(totient(t))*m**h//(kappa*J)
    return kappa,J,order,p_used


if __name__ == '__main__':
    tested = count = 0
    for n,c,extra in [(4,-144,[160557,214076,321114,642228]),(4,2,[83,166,332,664]),(6,2,[30533,61066,122132,244264])]:
        for eps in (-1,1):
            for d in list(range(1,101))+extra:
                kappa,J,order,proof=witness(n,eps,c,d)
                count += len(proof)
                tested += 1

    print('Passed',tested,'levels with',count,'split-prime witnesses.')
