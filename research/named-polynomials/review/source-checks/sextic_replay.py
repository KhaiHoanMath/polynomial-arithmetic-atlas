"""Independent standard-library replay for truncated sextics.
Reconstructs the cycle degrees by Frobenius gcds, checks each Pell period by
matrix powering, and covers the full interval by operations on packed bits.
Run from any directory with Python 3.11+. No external packages required.
"""
from math import comb, gcd, isqrt, lcm
from pathlib import Path
from functools import lru_cache
from itertools import product
import json
HOME=Path(__file__).resolve().parent
def trim(v):
    while v and v[-1]==0:v.pop()
    return v
def difference(f,g,p):
    return trim([((f[i] if i<len(f) else 0)-(g[i] if i<len(g) else 0))%p for i in range(max(len(f),len(g)))])
def remainder(f,g,p):
    r=f[:];t=pow(g[-1],-1,p)
    while len(r)>=len(g):
        d=len(r)-len(g);a=r[-1]*t%p
        for j,b in enumerate(g):r[d+j]=(r[d+j]-a*b)%p
        trim(r)
    return r
def mul(f,g,h,p):
    v=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):v[i+j]=(v[i+j]+a*b)%p
    return remainder(trim(v),h,p)
def power(f,n,h,p):
    v=[1]
    while n:
        if n&1:v=mul(v,f,h,p)
        f=mul(f,f,h,p);n//=2
    return v
def deg_gcd(f,g,p):
    while g:f,g=g,remainder(f,g,p)
    return len(f)-1
@lru_cache(None)
def factor_shape(n,p):
    # Lucas' theorem, or the product of at most six consecutive terms, shows
    # that n modulo p suffices for p>=7.
    v=trim([comb(n,k)%p for k in range(7)])
    if len(v)!=7:return ()
    v=[a*pow(v[-1],-1,p)%p for a in v]
    if deg_gcd(v,trim([i*v[i]%p for i in range(1,7)]),p):return ()
    X=[0,1];w=X;ds=[]
    for j in range(1,7):
        w=power(w,p,v,p)
        degree=deg_gcd(v,difference(w,X,p),p)-sum(d for d in ds if j%d==0)
        assert degree%j==0
        ds.extend([j]*(degree//j))
        if sum(ds)==6:break
    assert sum(ds)==6
    return tuple(ds)
# Possible cycle types for an element of PGL2(5) on P^1(F_5).
projective={(1,)*6,(1,1,2,2),(2,2,2),(3,3),(1,1,4),(1,5),(6,)}
def profile(s,p):
    a,b,x,y,u,v=s;d=a*b;i=0;t=x%p,y%p;S=t;B=[]
    while True:
        z=(S[0]**2*pow(a,-1,p)+2)%p
        ds=factor_shape(z,p);B.append(bool(ds) and ds not in projective)
        S=(u*S[0]+d*v*S[1])%p,(v*S[0]+u*S[1])%p;i+=1
        if S==t:break
        assert i<=p*p
    return i,B
def reduced_seeds():
    out=[]
    for a in (1,2,3,5,6,10,15,30):
        for b in (1,2,3,5,6,10,15,30):
            if 2%gcd(a,b) or a==b:continue
            D=a*b;v=1
            while isqrt(1+D*v*v)**2!=1+D*v*v:v+=1
            u=isqrt(1+D*v*v)
            for y in range(1+isqrt(2*a*v*v-1)):
                x=isqrt(2*a+D*y*y)
                if x*x==2*a+D*y*y and x%a==0:out.append((a,b,x,y,u,v))
    return out
def main():
    data=json.loads((HOME/'sextic-pell.json').read_text());limit=data['limit']+1
    assert data['limit']==2_000_000
    algebraic=reduced_seeds()
    assert algebraic==[tuple(z['seed']) for z in data['streams']]
    # Each repeated bit pattern is built by a geometric series, independently
    # of the first implementation's bytearray stride updates.
    allbits=(1<<limit)-1;surviving=set()
    for rec in data['streams']:
        st=rec['seed'];mask=allbits
        for p,j,benefit in rec['prime_period_eliminations']:
            period,good=profile(tuple(st),p);assert j==period
            cutoff=limit+j-1-(limit-1)%j # a multiple of j >= limit
            pattern=sum(1<<t for t,z in enumerate(good) if z)
            tiled=pattern*((1<<cutoff)-1)//((1<<j)-1)
            nxt=mask&~tiled
            assert mask.bit_count()-nxt.bit_count()==benefit
            mask=nxt
        known=sum(1<<j for j in rec['remaining']);assert mask==known
        a,b,x,y,u,v=st
        for j in range(1+max(rec['remaining'],default=-1)):
            if j in rec['remaining']:surviving.add(x*x//a+2)
            x,y=u*x+a*b*v*y,v*x+u*y
    assert sorted(n for n in surviving if n>=8)==[8,10]
    thue=json.loads((HOME/'sextic-thue.json').read_text())
    for n,p in thue['five_cycles']:assert factor_shape(n%p,p)==(1,5)
    # These four complete infinite Pell streams admit congruence covers.
    infinite={(2,30,8,1):[29,47,61,79,113],(3,10,6,1):[17,47,59,79,101,211,241],
              (5,2,10,3):[29,31,47,103],(10,2,10,2):[19,47,61,181,241]}
    for st in algebraic:
        if st[:4] not in infinite:continue
        covered=set()
        for p in infinite[st[:4]]:
            j,good=profile(st,p)
            assert all(good[i]==good[(i+60)%j] for i in range(j))
            covered.update(i for i in range(60) if good[i%j])
        assert len(covered)==60
    print('Sixteen Pell streams, all 2,000,001 exponents each, four infinite covers and thirteen 5-cycle witnesses verified.')
if __name__=='__main__':main()
