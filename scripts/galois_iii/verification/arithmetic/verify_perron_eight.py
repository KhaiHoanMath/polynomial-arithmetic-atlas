"""Exact standard-library proof replay for every Perron coefficient-eight case.

The finite modular bridge covers every degree2..100 and all four signs.
The coefficient-budget recursion is exhaustive and proves a uniform
quadratic-subfield obstruction in every even degree greater than14.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
import time
from verify_even_five import prime, irreducible, mul
from verify_perron_small import coefficients, discriminant

def coefficient_tree():
    # Endpoint normalization gives c=u+v*sqrt(2), c<-1, norm(c)=-1.
    # Cost c^2+c'^2 <=66 implies -8<=2u<0.
    assert [(u,v) for u in range(-4,0) for v in range(-10,0)
            if u*u-2*v*v==-1]==[(-1,-1)]
    frontier=[(((-1,-1),),60)]
    counts=[]
    for j in range(1,8):
        next_frontier=[]
        for hs,budget in frontier:
            interior=sum(hs[i][0]*hs[j-i][0]-2*hs[i][1]*hs[j-i][1]
                         for i in range(1,j))
            target=(8 if j==1 else 0)-interior
            # -2u+4v=target, 2u^2+4v^2<=budget.
            # The v range follows directly from the cost, hence is exhaustive.
            for v in range(-isqrt(budget//4),isqrt(budget//4)+1):
                if (4*v-target)%2:continue
                u=(4*v-target)//2
                cost=2*u*u+4*v*v
                if cost<=budget:
                    next_frontier.append((hs+((u,v),),budget-cost))
        frontier=next_frontier
        counts.append(len(frontier))
        if j==6:
            assert frontier==[
              (((-1,-1),(0,2),(-2,1),(-2,1),(-1,1),(-2,0),(-1,-1)),0),
              (((-1,-1),(0,2),(-2,1),(-2,1),(-1,1),(-2,0),(1,0)),4),
              (((-1,-1),(0,2),(-2,1),(-2,1),(-1,1),(0,1),(-1,1)),4)]
    assert counts==[4,8,13,3,2,3,0]
    assert not frontier

def main():
    start=time.monotonic()
    records=json.loads(Path(__file__).with_name('perron_eight_certificates.json').read_text())['records']
    assert [(r['n'],r['a'],r['b']) for r in records]==[
        (n,a,b) for n in range(2,101) for a in [-8,8] for b in [-1,1]]
    count=0
    for rec in records:
        n,a,b=rec['n'],rec['a'],rec['b']
        assert rec['group']==f'S_{n}'
        assert str(discriminant(n,a,b))==rec['discriminant']
        if n==2:
            assert rec['criterion']=='quadratic'
            d=discriminant(n,a,b)
            assert d>0 and isqrt(d)**2!=d
            continue
        assert rec['criterion']=='long_cycle_transposition'
        patterns=[]
        for w in rec['witnesses']:
            p=w['prime'];assert prime(p)
            product=[1];degrees=[]
            for f in w['factors']:
                assert all(0<=x<p for x in f)
                irreducible(f,p)
                product=mul(product,f,p)
                degrees.append(len(f)-1)
                count+=1
            assert len(set(map(tuple,w['factors'])))==len(w['factors'])
            assert degrees==w['degrees'] and sum(degrees)==n
            assert product==[c%p for c in coefficients(n,a,b)]
            patterns.append(degrees)
        assert len(patterns)==2 and n-1 in patterns[0]
        assert [d for d in patterns[1] if d%2==0]==[2]
    coefficient_tree()
    assert Q(8423,8000)**101>2**7
    print('VERIFIED:',len(records),'complete symmetric groups;',count,
          'irreducible modular factors; exhaustive degree-independent coefficient tree;',
          'exact root-discriminant cutoff.')
    print('Elapsed seconds:',round(time.monotonic()-start,3))

if __name__=='__main__':main()
