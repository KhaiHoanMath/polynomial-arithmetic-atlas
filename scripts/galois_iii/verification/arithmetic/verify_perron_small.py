"""Independent exact replay for Perron coefficients 3,4,5.

Uses only Python's standard library. The shared finite-field arithmetic is
in verify_even_five.py; no factorization or Galois-group oracle is invoked.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json
import time
from verify_even_five import prime, irreducible, mul


def coefficients(n,a,b):
    c=[0]*(n+1)
    c[0]=b;c[1]=a;c[n]=1
    return c


def discriminant(n,a,b):
    return (-1)**(n*(n-1)//2)*(n**n*b**(n-1)
              +(-1)**(n-1)*(n-1)**(n-1)*a**n)


def choices(q,den,budget,trace,target):
    # Cost is the sum of the squares of the two real conjugates.
    # The search box follows from cost <= budget, so enumeration is complete.
    bound=den*isqrt(2*budget+1)+1
    ans=set()
    for u in range(-bound,bound+1):
        for v in range(-bound,bound+1):
            if den==2 and (u-v)%2:
                continue
            cost=Q(2*(u*u+q*v*v),den*den)
            if cost<=budget and trace(u,v)==target:
                ans.add((u,v))
    return ans


def budget_checks():
    # Constant terms forced by trace, norm -1, and the Perron root bound.
    assert [(u,v) for u in [-2,-1] for v in range(-5,0)
            if u*u-2*v*v==-1]==[(-1,-1)]
    assert [(u,v) for u in range(-5,0) for v in range(-5,0)
            if (u-v)%2==0 and u*u-5*v*v==-4]==[(-4,-2),(-1,-1)]
    tr2=lambda u,v:-2*u+4*v
    assert choices(2,1,12,tr2,4)=={(-2,0),(0,1)}
    assert choices(2,1,4,tr2,-4)=={(0,-1)}
    assert choices(2,1,8,tr2,2)=={(-1,0),(1,1)}
    assert choices(2,1,2,tr2,4)==set()
    assert choices(2,1,6,tr2,0)=={(0,0)}
    assert all(tr2(u,v)%2==0 for u in range(-10,11) for v in range(-10,11))
    tr5big=lambda u,v:-2*u+5*v
    tr5=lambda u,v:Q(-u+5*v,2)
    assert choices(5,2,9,tr5big,5)==set()
    assert choices(5,2,14,tr5big,5)==set()
    assert choices(5,2,15,tr5big,5)=={(-5,-1)}
    assert choices(5,2,24,tr5,5)=={(-5,1),(0,2)}
    assert choices(5,2,9,tr5,-5)==set()
    assert choices(5,2,14,tr5,5)=={(0,2)}
    assert choices(5,2,34,tr5,10)==set()
    assert choices(5,2,35,tr5,10)=={(-5,3)}


def main():
    start=time.monotonic()
    data=json.loads(Path(__file__).with_name('perron_small_certificates.json').read_text())
    cases=[(a,b) for a in [-5,-4,-3,3,4,5] for b in [-1,1]]
    records=data['records']
    assert [(r['n'],r['a'],r['b']) for r in records]==[
        (n,a,b) for n in range(2,51) for a,b in cases]
    checks=0
    for r in records:
        n,a,b=r['n'],r['a'],r['b']
        D=discriminant(n,a,b)
        assert D!=0 and str(D)==r['discriminant']
        criterion=r['criterion']
        if criterion=='quadratic':
            assert n==2 and D>0 and isqrt(D)**2!=D and r['group']=='S_2'
        elif criterion=='square_cubic':
            assert n==3 and a==-3 and D==81 and r['group']=='C_3'
        elif criterion=='quadratic_norm_quartic':
            assert n==4 and abs(a)==4 and b==-1 and r['group']=='D_4'
            # (X^2+1)^2-2(X-a/4)^2 = X^4+aX-1.
            assert [1-2,4*(a//4),2-2,0,1]==coefficients(n,a,b)
            assert D<0
        else:
            assert criterion=='long_cycle_transposition' and r['group']==f'S_{n}'
            ds=[]
            for w in r['witnesses']:
                p=w['prime'];assert prime(p)
                product=[1];degrees=[]
                for f in w['factors']:
                    assert all(0<=x<p for x in f)
                    irreducible(f,p)
                    product=mul(product,f,p)
                    degrees.append(len(f)-1)
                    checks+=1
                assert len(set(tuple(f) for f in w['factors']))==len(w['factors'])
                assert degrees==w['degrees'] and sum(degrees)==n
                assert product==[c%p for c in coefficients(n,a,b)]
                ds.append(degrees)
            assert len(ds)==2 and n-1 in ds[0]
            assert [d for d in ds[1] if d%2==0]==[2]
    budget_checks()
    assert 1+Q(2,51)<Q(4,3)
    assert 2+Q(3,51)<Q(5,2)
    assert 1+Q(4,51)<Q(11,10)
    assert 2**5<Q(5989,1000)**2
    assert 5**11<Q(5989,1000)**10
    print('VERIFIED:',len(records),'complete groups;',checks,
          'irreducible modular factors; both quadratic coefficient exclusions;',
          'all root-discriminant cutoff comparisons.')
    print('Elapsed seconds:',round(time.monotonic()-start,3))


if __name__=='__main__':
    main()
