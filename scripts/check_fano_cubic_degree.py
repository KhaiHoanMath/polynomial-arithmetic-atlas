#!/usr/bin/env python3
"""Exact Debarre--Manivel coefficient for 3-planes on a cubic sevenfold.
No floating point and no external dependencies.
"""
from itertools import combinations
from collections import defaultdict
TARGET=(8,7,6,5)
p={(0,0,0,0):1}
counts=[]
def multiply(coeff):
    global p
    out=defaultdict(int)
    for exp,value in p.items():
        for i,c in enumerate(coeff):
            if c and exp[i]<TARGET[i]:
                e=list(exp); e[i]+=1
                out[tuple(e)]+=value*c
    p={e:c for e,c in out.items() if c}
    counts.append(len(p))
for i,j in combinations(range(4),2):
    c=[0]*4; c[i]=1; c[j]=-1; multiply(c)
for a in range(4):
    for b in range(4-a):
        for c in range(4-a-b):
            d=3-a-b-c
            multiply((a,b,c,d))
assert len(counts)==26
assert p=={TARGET:321489}, p
print({"target":TARGET,"coefficient":p[TARGET],"linear_factors":len(counts),"max_intermediate_monomials":max(counts),"monomial_counts":counts})
