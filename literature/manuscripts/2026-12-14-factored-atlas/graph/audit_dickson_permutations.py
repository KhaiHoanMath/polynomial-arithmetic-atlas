#!/usr/bin/env python3
"""Independent exact permutation audit of the Dickson compositum chapter.

The groups are generated from rotations, reflections, and cyclotomic lifts;
Schreier--Sims computes their orders and root orbits independently of the
closed group-order formula.  This is a finite consistency check, not the
proof of the unbounded theorem.
"""
from itertools import product
from math import gcd,lcm
from pathlib import Path
import json
from sympy import divisors,totient
from sympy.combinatorics import Permutation,PermutationGroup

HERE=Path(__file__).resolve().parent

def unit_group(N):return [u for u in range(1,N+1) if gcd(u,N)==1]
def cyclic_units(a,N):
    out={1};v=a%N
    while v not in out:out.add(v);v=v*a%N
    return sorted(out)

def perm(labels,fn):
    pos={x:i for i,x in enumerate(labels)}
    out=[pos[fn(x)] for x in labels]
    assert sorted(out)==list(range(len(labels)))
    return Permutation(out)

rows=[]
for e in range(3,10):
    for n in range(1,10):
        if n%2:
            r=n;M=e;labels=[(i,j) for i in range(n) for j in range(e)]
            def lift(h,x):
                i,j=x;return h*i%n,h*j%e
            step=1;mod=e
        else:
            r=n//2;M=2*e;labels=[(i,j) for i in range(r) for j in range(2*e)]
            def lift(h,x):
                i,j=x;pi=h*i%r;ci=((h*i%n)-pi)//r
                return pi,(h*j+ci)%(2*e)
            step=2;mod=2*e
        L=lcm(n,M)
        generators=[]
        for block in range(r):
            generators.append(perm(labels,lambda x,k=block:(x[0],(x[1]+step)%mod)
                                   if x[0]==k else x))
            generators.append(perm(labels,lambda x,k=block:(x[0],-x[1]%mod)
                                   if x[0]==k else x))
        geometric=PermutationGroup(generators)
        assert geometric.order()==(2*e)**r
        geometric_orbits=sorted(map(len,geometric.orbits()))
        assert geometric_orbits==[e]*n
        generators += [perm(labels,lambda x,h=h:lift(h,x)) for h in unit_group(L)]
        arithmetic=PermutationGroup(generators)
        epsilon=2 if 2%gcd(n,M)==0 else 1
        expected=(2*e)**r*int(totient(L))//epsilon
        assert arithmetic.order()==expected,(e,n,arithmetic.order(),expected)
        orbits=sorted(map(len,arithmetic.orbits()))
        expected_orbits=sorted(e*int(totient(d)) for d in divisors(n))
        assert orbits==expected_orbits,(e,n,orbits,expected_orbits)
        # Directly enumerate cyclotomic kernel choices by congruences.
        fixing=[h for h in unit_group(L) if h%n==1%n and h%M in (1,M-1)]
        assert len(fixing)==epsilon
        rows.append({'e':e,'n':n,'L':L,'r':r,'kernel_size':epsilon,
                     'geometric_order':int(geometric.order()),
                     'arithmetic_order':int(arithmetic.order()),'factor_degrees':orbits})
print(f'{len(rows)} rational-family groups: exact orders and all factor orbits pass.',flush=True)

general=[]
for e in range(3,9):
    for r in range(1,4):
        patterns=[(0,)*r]+list(product((0,1),repeat=r))[1:]
        for paired in patterns:
            M=2*e if any(paired) else e
            mod=M;step=2 if M==2*e else 1
            labels=[]
            for i,ispaired in enumerate(paired):
                js=range(M) if ispaired or M==e else range(0,M,2)
                labels.extend((i,j) for j in js)
            geometric=[]
            for block in range(r):
                geometric.append(perm(labels,lambda x,k=block:(x[0],(x[1]+step)%mod)
                                      if x[0]==k else x))
                geometric.append(perm(labels,lambda x,k=block:(x[0],-x[1]%mod)
                                      if x[0]==k else x))
            unitsets={tuple(unit_group(M)),(1,)}
            unitsets.update(tuple(cyclic_units(a,M)) for a in unit_group(M))
            for Gamma in sorted(unitsets):
                gs=geometric+[perm(labels,lambda x,h=h:(x[0],h*x[1]%mod)) for h in Gamma]
                group=PermutationGroup(gs)
                eps=2 if M-1 in Gamma else 1
                expected=(2*e)**r*len(Gamma)//eps
                assert group.order()==expected,(e,paired,Gamma,group.order(),expected)
                expected_orbits=[e]*(r+sum(paired))
                assert sorted(map(len,group.orbits()))==expected_orbits
                general.append({'e':e,'paired':paired,'Gamma':Gamma,
                                'order':int(group.order()),'kernel_size':eps})
print(f'{len(general)} general-fiber groups, mixed paired blocks and cyclotomic subgroups pass.',flush=True)

out={'passed':True,'method':'Exact Schreier-Sims order and orbit calculations',
     'rational_family':rows,'general_family':general,
     'counts':{'rational':len(rows),'general':len(general)}}
(HERE/'audit_dickson_permutations.json').write_text(json.dumps(out,indent=2)+'\n')
