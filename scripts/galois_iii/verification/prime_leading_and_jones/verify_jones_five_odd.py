"""Independent replay of the prior odd-partner winding-five finite bridge.

Generation uses FLINT; replay uses only integer arithmetic, multiplication,
and the finite-field Rabin irreducibility criterion. No factorization or
Galois-group oracle is called during replay.
"""
from pathlib import Path
from math import isqrt
import json
import time

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def sub(a,b,p):
    return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%p
                 for i in range(max(len(a),len(b)))])


def rem(a,b,p):
    a=a[:]
    inv=pow(b[-1],-1,p)
    while len(a)>=len(b):
        k=len(a)-len(b)
        c=a[-1]*inv%p
        if c:
            for j,v in enumerate(b):
                a[k+j]=(a[k+j]-c*v)%p
        trim(a)
    return a


def mul(a,b,p):
    if not a or not b:
        return []
    # Integer packing gives the convolution exactly: the radix exceeds
    # every possible coefficient of the nonnegative convolution.
    bits=(min(len(a),len(b))*(p-1)**2).bit_length()
    mask=(1<<bits)-1
    u=sum(c<<(bits*i) for i,c in enumerate(a))
    v=sum(c<<(bits*i) for i,c in enumerate(b))
    w=u*v
    return trim([((w>>(bits*i))&mask)%p for i in range(len(a)+len(b)-1)])


def power(a,n,f,p):
    ans=[1]
    a=rem(a,f,p)
    while n:
        if n&1:
            ans=rem(mul(ans,a,p),f,p)
        n//=2
        if n:
            a=rem(mul(a,a,p),f,p)
    return ans


def gcd(a,b,p):
    while b:
        a,b=b,rem(a,b,p)
    if not a:
        return []
    inv=pow(a[-1],-1,p)
    return [c*inv%p for c in a]


def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))


def prime_divisors(n):
    return [p for p in range(2,n+1) if n%p==0 and prime(p)]


def irreducible(f,p):
    d=len(f)-1
    assert d>=1 and f[-1]==1
    tests={d//q for q in prime_divisors(d)}
    x=rem([0,1],f,p)
    z=x
    for i in range(1,d+1):
        z=power(z,p,f,p)
        if i in tests:
            assert gcd(f,sub(z,x,p),p)==[1]
    assert z==x


def coefficients(n):
    c=[-1,-1,-1]+[0]*(n-2)
    c[n-1]+=1
    c[n]+=1
    return c


def generate():
    from sympy import primerange
    from flint import nmod_poly
    data=[]
    for n in range(3,401):
        long=swap=None
        for q in primerange(2,152):
            factors=nmod_poly(coefficients(n),q).factor()[1]
            if any(e!=1 for f,e in factors):
                continue
            fs=[[int(v) for v in f.coeffs()] for f,e in factors]
            ds=[len(f)-1 for f in fs]
            w={"prime":int(q),"factors":fs,"degrees":ds}
            large=[d for d in ds if prime(d) and 2*d>n and d<=n-3]
            if large:
                row={"n":n,"criterion":"large_prime_cycle","cycle":large[0],"witnesses":[w]}
                break
            if n-1 in ds:
                long=w
            if [d for d in ds if d%2==0]==[2]:
                swap=w
            if long and swap:
                row={"n":n,"criterion":"long_cycle_transposition","witnesses":[long,swap]}
                break
        else:
            raise AssertionError(n)
        data.append(row)
    Path(__file__).with_name('jones_five_odd_certificates.json').write_text(json.dumps(data,indent=2)+'\n')


def verify():
    started=time.monotonic()
    data=json.loads(Path(__file__).with_name('jones_five_odd_certificates.json').read_text())
    assert [r['n'] for r in data]==list(range(3,401))
    count=0
    largest=0
    for row in data:
        n=row['n']; patterns=[]
        for w in row['witnesses']:
            q=w['prime'];assert prime(q)
            largest=max(q,largest)
            result=[1]
            for factor in w['factors']:
                assert all(0<=c<q for c in factor)
                irreducible(factor,q)
                result=mul(result,factor,q)
                count+=1
            assert len({tuple(f) for f in w['factors']})==len(w['factors'])
            assert result==[c%q for c in coefficients(n)]
            ds=[len(f)-1 for f in w['factors']]
            assert ds==w['degrees']
            patterns.append(ds)
        if row['criterion']=='large_prime_cycle':
            ell=row['cycle']
            assert prime(ell) and 2*ell>n and ell<=n-3 and ell in patterns[0]
        elif row['criterion']=='long_cycle_transposition':
            assert n-1 in patterns[0]
            assert [d for d in patterns[1] if d%2==0]==[2]
        else:
            raise AssertionError(row['criterion'])
    for n in (3,4,5,6):
        irreducible([c%2 for c in coefficients(n)],2)
    print('VERIFIED odd Jones bridge: 398 indices; ',count,' modular factors; max prime ',largest,
          '; n=3,4,5,6 irreducible modulo two. Elapsed ',round(time.monotonic()-started,3),' s',sep='')


if __name__=='__main__':
    import sys
    if '--generate' in sys.argv:
        generate()
    verify()
