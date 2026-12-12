from sympy import primerange
from flint import nmod_poly
def coeff(n):
    c=[1,2]+[3]*(n-2)+[1]
    if n%2==0:
        d=[1]
        for v in c[1:-1]: d.append(v-d[-1])
        assert d[-1]==1
        c=d
    return c
def verify(n):
    c=coeff(n)
    d=len(c)-1
    primes=set(primerange(d//2+1,d-2))
    for q in primerange(2,158):
        f=nmod_poly(c,q)
        fs=f.factor()[1]
        if any(e>1 for g,e in fs): continue
        if primes.intersection(g.degree() for g,e in fs):
            return q
    return 0
if __name__=='__main__':
    results=[(n,verify(n)) for n in range(9,171)]
    assert all(q for n,q in results) and max(q for n,q in results)==157
    for n,q in enumerate([5,5,7,3,3,7],3):
        fs=nmod_poly(coeff(n),q).factor()[1]
        assert all(e==1 for g,e in fs)
        assert sorted(g.degree() for g,e in fs)==sorted([2,len(coeff(n))-3])
    print('Stern offset seven passed for 3 <= n <= 170. Largest initial witness 157.')
