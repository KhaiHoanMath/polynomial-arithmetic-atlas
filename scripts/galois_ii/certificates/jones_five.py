"""Frobenius witnesses for folded Jones polynomials at winding five."""
from sympy import primerange
from flint import nmod_poly
def check(n):
    coeff=[-1,-1,-1]+[0]*(n-2)
    coeff[n-1]+=1
    coeff[n]+=1
    large=set(primerange(n//2+1,n-2))
    long=swap=None
    for q in primerange(2,152):
        fac=nmod_poly(coeff,q).factor()[1]
        if any(e!=1 for _,e in fac):
            continue
        L=[g.degree() for g,_ in fac]
        if large.intersection(L):
            return q
        if n-1 in L:long=q
        if [a for a in L if not a%2]==[2]:swap=q
        if long and swap:return q
    raise ValueError(n)
if __name__=='__main__':
    vals={n:check(n) for n in range(3,401)}
    assert vals[3] and len(vals)==398
    print('Folded Jones checks',len(vals),'last prime',max(vals.values()))
