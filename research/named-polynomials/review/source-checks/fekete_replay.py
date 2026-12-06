"""Recompute the four unramified Frobenius types for each prime 11 through 631."""
import json
from pathlib import Path
from math import isqrt
from flint import fmpz_poly, nmod_poly

def isprime(n):
    return n >= 2 and all(n % r for r in range(2, isqrt(n)+1))

def reduced(p):
    x = fmpz_poly([0, 1])
    full = fmpz_poly([0] + [1 if pow(a, (p-1)//2, p)==1 else -1 for a in range(1,p)])
    divisor = x*(1-x) if p%4==3 else x*(1-x)**2*(x+1)
    quotient, remainder = divmod(full, divisor)
    assert not remainder
    return list(map(int, quotient.coeffs()))

def shapes(coefficients,q):
    f = nmod_poly(coefficients,q)
    fac = f.factor()[1]
    if any(e != 1 for _,e in fac):
        return [False]*4
    ds = sorted(h.degree() for h,_ in fac)
    d = len(coefficients)-1
    return [ds == [d], ds == [1,1,d-2], 2 in ds and sum(h%2==0 for h in ds)==1,
            4 in ds and sum(h%2==0 for h in ds)==1]

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('fekete-witnesses.json').read_text())
    assert sorted(map(int,data)) == [p for p in range(11,632) if isprime(p)]
    for k,primes in data.items():
        p=int(k);f=reduced(p)
        for i,q in enumerate(primes):
            assert isprime(q) and shapes(f,q)[i], (p,i,q)
    print('Four squarefree factorization certificates verified for every prime from 11 through 631.')
