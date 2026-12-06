"""Check the geometric subgroup data and integer identities for the height proofs."""
from fractions import Fraction
from itertools import permutations
from math import gcd
from verify_brioschi import cycles, shape

def compose(g, h):
    return tuple(g[h[i]] for i in range(len(g)))

def subgroup(*gens):
    group={tuple(range(5))}
    todo=list(group)
    while todo:
        g=todo.pop()
        for h in gens:
            t=compose(g,h)
            if t not in group:
                group.add(t);todo.append(t)
    return group

def check_subgroups():
    G=list(permutations(range(5)))
    e=tuple(range(5))
    a=(1,0,2,3,4);b=(0,1,3,2,4);c=(1,2,3,0,4)
    S4={g for g in G if g[4]==4}
    affine={tuple((s*i+t)%5 for i in e) for s in (1,2,3,4) for t in e}
    pair={g for g in G if {g[0],g[1]}=={0,1}}
    sub=[S4,affine,pair,subgroup(c,(0,3,2,1,4)),subgroup(c),subgroup(a,b)]
    even=lambda g:sum(g[i]>g[j] for i in e for j in range(i+1,5))%2==0
    A=set(filter(even,G))
    for U,index in zip(sub,(5,6,10,15,30,30)):
        V=A & U
        assert 2*len(V)==len(U) and len(G)//len(U)==index
        cosets=set(frozenset(compose(g,h) for h in V) for g in A)
        ram=0
        for g,k in [((1,0,3,2,4),2),((1,2,0,3,4),3),((1,2,3,4,0),5)]:
            fixed=sum(frozenset(compose(g,h) for h in C)==C for C in cosets)
            ram+=(index-fixed)*(k-1)//k
        assert ram==2*index-2

def check_sequences():
    for B in range(1,400,11):
        A=5*B-1
        c=Fraction(B**5,(5*B-A)*(A*A+20*B*B)**2)
        assert c.denominator==(A*A+20*B*B)**2
        assert shape(c.numerator*pow(c.denominator,-1,11),11)==(1,1,3)
    u,v=1,0
    for _ in range(18):
        u,v=161*u+360*v,72*u+161*v
        A,B=u+5*v//3,2*v//3
        assert v%3==0 and gcd(A,B)==1 and A*A-5*A*B-5*B*B==1
        z=Fraction((A*A-5*B*B)**5,64*(3*A*A+10*A*B+10*B*B)*(3*A*A+10*A*B+35*B*B)**2)
        assert z and z.denominator>B**5
    u,B=1,0
    for _ in range(20):
        u,B=9*u+20*B,4*u+9*B
        A=u-2*B
        assert gcd(A,B)==1 and A*A+4*A*B-B*B==1
        z=Fraction(-A*B**5,A*A+22*A*B+125*B*B)
        assert (A*A+22*A*B+125*B*B)//z.denominator in (1,5,25,125)

if __name__=='__main__':
    check_subgroups();check_sequences()
    print("Six subgroup covers and all three sharp-denominator sequences verified.")

