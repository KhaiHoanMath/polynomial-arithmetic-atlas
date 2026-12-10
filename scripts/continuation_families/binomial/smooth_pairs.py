"""Exact Pell certificates for all 7-smooth consecutive-even pairs."""
from math import isqrt, prod
if not __debug__: raise RuntimeError('Run without -O')
S=(2,3,5,7)
def smooth(a,primes):
    for p in primes:
        while a%p==0:a//=p
    return a==1

def prime(a):return a>=2 and all(a%d for d in range(2,isqrt(a)+1))
found=[]
for mask in range(1,1<<len(S)):
    D=prod(p for i,p in enumerate(S) if mask>>i&1)
    v=1
    while isqrt(1+D*v*v)**2 != 1+D*v*v:v+=1
    u=isqrt(1+D*v*v)
    x,y=u,v
    first={}
    for k in range(1,33):
        z=y
        for p in S:
            e=0
            while z%p==0:z//=p;e+=1
            if e and p not in first:first[p]=(k,e)
        if z==1:found.append(x)
        x,y=x*u+D*y*v,x*v+y*u
    assert set(first)==set(S)
    C=prod(p**first[p][1] for p in S)
    assert y>33*C
    # y_{s+1}>2 y_s, and y_s<=Cs for every smooth y_s.
expected=[2,3,4,5,6,7,8,9,11,13,15,17,19,26,29,31,41,49,55,71,97,99,127,161,244,251,449,4801,8749]
assert sorted(found)==expected
print('All 7-smooth pair centers:',expected)
five=[x for x in expected if smooth(x*x-1,(2,3,5))]
print('All 5-smooth pair centers:',five)
threeblocks=[x+1 for x in expected if (x+1)%2==0 and (x+1)%3==1 and prime(x-2)]
assert threeblocks==[10,16,100]
print('Possible n=p+3 with p=1 mod3 and three blocks:',threeblocks)
projective=[x+1 for x in five if prime(x) and prime(x-4)]
print('Possible projective n=p+1:',projective)
assert projective==[8,12,18]
