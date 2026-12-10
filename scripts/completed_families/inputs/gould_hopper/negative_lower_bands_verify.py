#!/usr/bin/env python3
"""Exact finite terminal-gap and coprime-cluster checks, no CAS calls."""
from math import gcd, isqrt, factorial
import json
if not __debug__:
    raise RuntimeError('Run without -O: assertions are part of verification.')

def prime(n):
    return n >= 2 and all(n % a for a in range(2, isqrt(n)+1))

def vp_factorial(n,p):
    ans=0
    while n:
        n//=p
        ans+=n
    return ans

expected={2:[],3:[(3,1)],4:[(2,1)],5:[(2,0),(3,1),(5,3)],6:[(4,3)]}
counts={}
for m in range(2,7):
    bound=112 if m==6 else 26
    gaps=[]
    count=0
    for d in range(2,bound):
        for r in range(d):
            n=m*d+r
            count+=1
            if not any(prime(p) for p in range(n-d+1,n+1)):
                gaps.append((d,r))
    assert gaps==expected[m], (m,gaps,expected[m])
    counts[m]=count

witnesses=[(3,3,1,7,2),(4,2,1,7,3),(5,3,1,13,4),(5,5,3,23,4),(6,4,3,23,5)]
for m,d,r,p,k in witnesses:
    n=m*d+r
    vals=[vp_factorial(n,p)-vp_factorial(m-i,p)-vp_factorial(d*i+r,p) for i in range(m+1)]
    assert prime(p) and p>m and p>d
    assert vals==[1]*k+[0]*(m+1-k), (m,d,r,vals)
    assert gcd(d,k)==1 and k==m-1
assert factorial(10)//factorial(5)==210*12**2
assert isqrt(6)**2!=6
assert isqrt(210)**2!=210
print(json.dumps({'terminal_gap_lists':expected,'finite_parameter_counts':counts,'coprime_cluster_witnesses':witnesses,'quintic_norm_classes':[-210,210],'core_discriminant_class':35},indent=2))
