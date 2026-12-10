"""All x>=2 with x^2-1 supported on 2,3,5,7."""
from math import isqrt,prod
if not __debug__:raise RuntimeError("Enable assertions.")
primes=(2,3,5,7)
res=[]
for i in range(1,16):
    d=prod(p for j,p in enumerate(primes) if i>>j&1)
    y=1
    while isqrt(1+d*y*y)**2!=1+d*y*y:y+=1
    x=isqrt(1+d*y*y)
    u,v=x,y
    C=1
    seen=set()
    for k in range(1,33):
        a=v
        for p in primes:
            if a%p==0:
                while a%p==0:
                    a//=p
                    if p not in seen:C*=p
                seen.add(p)
        if a==1:res.append(u)
        u,v=u*x+d*v*y,v*x+u*y
    assert len(seen)==4 and v>33*C
print("Smooth pair centers:",sorted(res))
assert sorted(res)==[2,3,4,5,6,7,8,9,11,13,15,17,19,26,29,31,41,49,55,71,97,99,127,161,244,251,449,4801,8749]
def is_prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
assert all(is_prime(n) for n in [251,449,4801,4799,83,149])
assert 8749==13*673 and 249==3*83 and 447==3*149
assert 4802==2*7**4 and (4799*4798)%7
assert all(x%4!=3 for x in res if x>397)
assert all((x-1)&(x-2) for x in res if x>=200)
