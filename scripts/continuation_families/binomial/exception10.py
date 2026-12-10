"""Elementary integer certificate for the exceptional sextic n=10."""
from itertools import combinations, permutations
from math import comb,isqrt
from pathlib import Path
from third_certificates import check_factor
from flint import nmod_poly

if not __debug__:
    raise RuntimeError('Run this certificate verifier without Python optimization (-O).')

F=[84,56,35,20,10,4,1]
def prime(p):return p>=2 and all(p%q for q in range(2,isqrt(p)+1))
def val(f,a):
    z=0
    for b in reversed(f):z=z*a+b
    return z

def matchings(S):
    if not S:
        yield ()
        return
    a=S[0]
    for j in range(1,len(S)):
        b=S[j]
        for tail in matchings(S[1:j]+S[j+1:]):
            yield ((a,b),)+tail
M=list(matchings(tuple(range(6))))
assert len(M)==15
P=[c for c in combinations(range(15),5) if len({e for i in c for e in M[i]})==15]
assert len(P)==6

def image_perm(c,s):
    return frozenset(frozenset(tuple(sorted((s[a],s[b]))) for a,b in M[i]) for i in c)
Psets=[image_perm(c,tuple(range(6))) for c in P]
H=[s for s in permutations(range(6)) if image_perm(P[0],s)==Psets[0]]
assert len(H)==120
# Identify the pentad action with S_6 and its point stabilizer with S_5.
actions=[]
for s in permutations(range(6)):
    actions.append(tuple(Psets.index(image_perm(c,s)) for c in P))
assert len(set(actions))==720
# Explicitly identify a pentad stabilizer with the Mobius action of PGL_2(5).
PG=set()
for a in range(5):
 for b in range(5):
  for c in range(5):
   for e in range(5):
    if (a*e-b*c)%5==0:continue
    action=[]
    for x in range(6):
     top,bottom=(a,c) if x==5 else ((a*x+b)%5,(c*x+e)%5)
     action.append(5 if bottom==0 else top*pow(bottom,-1,5)%5)
    PG.add(tuple(action))
assert len(PG)==120
assert sum(all(image_perm(c,s)==Psets[i] for s in PG) for i,c in enumerate(P))==1

p=next(p for p in range(7,30000) if prime(p) and len(nmod_poly(F,p).roots())==6)
roots=sorted(int(x) for x,e in nmod_poly(F,p).roots())
assert len(set(roots))==6
D=[i*F[i] for i in range(1,len(F))]
B=5*8**6 # all roots have |alpha|<=4 by Enestrom-Kakeya
bound=(1+B)**6
mod=p
k=1
while mod<=2*bound:
    roots=[a+mod*((-val(F,a)//mod)*pow(val(D,a),-1,p)%p) for a in roots]
    mod*=p
    k+=1
assert all(val(F,a)%mod==0 for a in roots)
BV=[]
for c in P:
    b=0
    for i in c:
        z=1
        for a,e in M[i]:z=z*(roots[a]-roots[e])**2%mod
        b=(b+z)%mod
    BV.append(b)
R=[1]
for b in BV:
    S=[0]*(len(R)+1)
    for i,a in enumerate(R):S[i]=(S[i]-b*a)%mod;S[i+1]=(S[i+1]+a)%mod
    R=S
R=[a if 2*a<=mod else a-mod for a in R]
assert all(abs(a)<=bound for a in R)
assert R==[10518419310612480000000,13815105005260800000,7490217744000000,2144949120000,342072000,28800,1]
z=-6480
assert val(R,z)==0 and sum((a-z)%mod==0 for a in BV)==1
assert k==14
print('split prime',p,'modulus exponent',k)
print('integer resolvent coefficients ascending:',R)
print('unique integer resolvent root:',z)
for q in (11,13,17,19):
    f=nmod_poly(F,q)
    if f.gcd(f.derivative()).degree()==0:
        product=nmod_poly([1],q)
        lengths=[]
        for h,e in f.factor()[1]:
            assert e==1
            check_factor(h,q)
            product*=h
            lengths.append(h.degree())
        assert product==f
        print('Frobenius prime',q,'cycle lengths',sorted(lengths))
