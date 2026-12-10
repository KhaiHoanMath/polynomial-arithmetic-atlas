#!/usr/bin/env python3
"""Exact first-jet obstructions to Carlitz monomial-perturbation block systems.
No root approximations, nonstandard libraries or external data are used.
Run from the repository root: python scripts/check_perturbed_blocks.py
"""
from fractions import Fraction as F
from itertools import combinations, chain
from math import isqrt
from collections import Counter
import json


def configurations(n):
    D=n-1
    p=next(i for i in range(D,1,-1) if all(i%a for a in range(2,isqrt(i)+1)))
    r,m=n-p,D//2
    assert 1<=r<m
    L=tuple(range(r,m+1))
    H=tuple(range(n-m,p+1))
    assert len(L)==len(H)
    sizes=[b for b in range(len(L),D) if D%b==0]
    separated_halves=D%2==0 and 2*len(L)>m
    if separated_halves:
        assert p>n//2 and D%p
        assert m in sizes
        sizes.remove(m)
    return dict(n=n,p=p,L=L,H=H,proper_sizes_except_separated_halves=sizes,
                separated_halves=separated_halves)


def partitions(n,b,L,H):
    """Generate each partition exactly once by assigning the first remaining atom."""
    atoms=[L,H]+[(i,) for i in range(1,n) if i not in L+H]
    def rec(rem):
        if not rem:
            yield ()
            return
        head,*tail=rem
        # Every block has between one and b atoms, and total cardinality b.
        for t in range(min(len(tail),b-len(head))+1):
            for C in combinations(tail,t):
                block=head+tuple(chain.from_iterable(C))
                if len(block)!=b:continue
                for rest in rec([u for u in tail if u not in C]):
                    yield (tuple(sorted(block)),)+rest
    yield from rec(atoms)


def summary(n,B,inv=False):
    """(valuation, leading, next coefficient) for product over one subset."""
    lead=F(1)
    corr=F(0)
    for i in B:
        ri=F(n-i,i)
        ji=F(n*n*(n-2*i),i*i*(i+1)*(n-i+1))
        lead*=ri
        corr+=ji/ri
    if inv:
        return -sum(B),1/lead,-corr/lead
    return sum(B),lead,corr*lead


def first_two(n,subsets,inv=False):
    jets=[summary(n,S,inv) for S in subsets]
    w=min(v for v,_,_ in jets)
    r=sum(x for v,x,y in jets if v==w)
    j=sum(y for v,x,y in jets if v==w)+sum(x for v,x,y in jets if v==w+1)
    assert r>0
    return w,r,j


def tests(n,B):
    for d in range(1,len(B)):
        # e_d( products within blocks )
        yield 'E'+str(d),first_two(n,[tuple(chain.from_iterable(C)) for C in combinations(B,d)])
    for l in range(2,len(B[0])):
        # sum of e_l within each block for roots and their inverses
        S=[C for block in B for C in combinations(block,l)]
        for inv in (False,True):
            yield ('I' if inv else 'J')+str(l),first_two(n,S,inv)


def check(n,b,L,H):
    rows=[]
    for B in partitions(n,b,L,H):
        row=dict(blocks=B)
        for name,(w,x,y) in tests(n,B):
            if x.denominator!=1 or y.denominator!=1:
                row.update(obstruction=name,weight=w,first=str(x),second=str(y))
                break
        else:
            # In the surviving partition, the two stars belong to different
            # blocks. Their leading block products cannot both be p-units.
            assert len(B)==2 and not any(set(H+L)<=set(bl) for bl in B)
            p=max(H)
            assert (n-1)%p!=0
            P=[summary(n,bl)[1] for bl in B]
            assert any(z.denominator%p==0 for z in P)
            row.update(obstruction='separate_halves',prime=p,products=list(map(str,P)))
        rows.append(row)
    return dict(n=n,b=b,number=len(rows),outcomes=Counter(z['obstruction'] for z in rows),witnesses=rows)


def main():
    runs=[configurations(n) for n in range(6,30)]
    results=[check(a['n'],b,a['L'],a['H']) for a in runs
             for b in a['proper_sizes_except_separated_halves']]
    expected={
        (7,2):(1,1,0,0),
        (10,3):(20,17,3,0),
        (11,2):(15,15,0,0),
        (11,5):(26,25,0,1),
        (16,5):(1,1,0,0),
        (28,9):(1,1,0,0),
    }
    actual={(res['n'],res['b']):(res['number'],res['outcomes']['E1'],
               res['outcomes']['E2'],res['outcomes']['separate_halves'])
            for res in results}
    assert expected==actual
    assert all(sum(res['outcomes'].values())==res['number'] for res in results)
    print(json.dumps(dict(configurations=runs,results=results),indent=2))


if __name__=='__main__':main()
