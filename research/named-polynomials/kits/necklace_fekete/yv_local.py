"""Exact mod-2 factor-degree formulas for the scaled Yablonskii–Vorob'ev polynomials.
Use python atlas4_yv_local.py n to print the factor-degree counts of U_n and V_n.
Optional regression check: python atlas4_yv_local.py --check n h (requires python-flint).
"""
from math import gcd
from collections import Counter
import sys

def count(n,h,folded=True):
    """Number of roots of V_n (or U_n) in the degree-h extension of F_2."""
    m=2*n+1
    def total(s):
        if h%2:
            a=(-2)**((h-1)//2); b=2**h+1
            v=4*gcd(s,b)+2*gcd(s,b-2*a)+2*gcd(s,b+2*a)
            return 3*v if folded else v
        a=(-2)**(h//2); b=a*a+1
        v=gcd(s,a-1)**2+gcd(s,a+1)**2+6*gcd(s,b)
        return v+8*gcd(s,b-a)+8*gcd(s,b+a) if folded else v
    order=24 if folded else 8
    removed=gcd(m,3) if folded else 1
    num=total(m)-total(removed)
    assert num%order==0 and num>=0
    return num//order

def factor_degrees(n,folded=True):
    from sympy import divisors, mobius
    if n==0:return {}
    m=2*n+1; residue=2%m; k=1
    while residue not in (1,m-1):
        residue=2*residue%m; k+=1
    hmax=2*k
    profile={}
    for h in divisors(hmax):
        roots=sum(int(mobius(h//j))*count(n,j,folded) for j in divisors(h))
        assert roots%h==0 and roots>=0
        if roots:profile[h]=roots//h
    expected=n*(n+1)//2
    if folded:expected//=3
    assert sum(h*v for h,v in profile.items())==expected
    return profile

def check(nmax,hmax):
    from flint import nmod_poly
    t=nmod_poly([0,1],2); prev=t**0; curr=t
    for n in range(1,nmax+1):
        D=n*(n+1)//2; eps=D%3
        v=nmod_poly([int(curr[eps+3*j]) for j in range(D//3+1)],2)
        for f,fold in [(curr,False),(v,True)]:
            assert f.gcd(f.derivative()).degree()==0
            tpow=t%f
            for h in range(1,hmax+1):
                tpow=tpow*tpow%f
                assert (tpow-t).gcd(f).degree()==count(n,h,fold),(n,h,fold)
            found=Counter()
            for a,e in f.factor()[1]:
                assert e==1
                found[a.degree()]+=1
            assert found==factor_degrees(n,fold),(n,fold,found,factor_degrees(n,fold))
        nex,rem=divmod(t*curr**2+curr.derivative()**2,prev)
        assert not rem
        prev,curr=curr,nex
    print('Verified U and V profiles for n=1..%d and point counts for h=1..%d'%(nmax,hmax))
if __name__=='__main__':
    if sys.argv[1]=='--check':check(int(sys.argv[2]),int(sys.argv[3]))
    else:
        n=int(sys.argv[1]); print('U',factor_degrees(n,False)); print('V',factor_degrees(n,True))
