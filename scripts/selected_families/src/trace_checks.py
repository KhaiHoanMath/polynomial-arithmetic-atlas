"""Exact Gutkin and Gegenbauer certificates. Requires python-flint."""
from math import gcd, isqrt, lcm
from flint import nmod_poly, fmpz_poly
import sys
from pathlib import Path

def primes():
    for p in range(3,10001,2):
        if all(p%q for q in range(3,isqrt(p)+1,2)):
            yield p

def trace(n):
    # 2*C_{n-2}^2(X/2)=2*U'_{n-1}(X/2)/2 differentiated w.r.t. X/2
    # We use U_{n-1}(X/2)' in X before removing X^(n%2).
    from math import comb
    m=(n-2)//2
    return fmpz_poly([(-1)**(m-i)*(n-1-2*(m-i))*comb(n-1-m+i,m-i)
                      for i in range(m+1)])(fmpz_poly([2,1]))//(1+n%2)

def check_irreducible(h,p):
    d=h.degree()
    if d==1:return
    tests={d//q for q in range(2,d+1)
           if d%q==0 and all(q%j for j in range(2,isqrt(q)+1))}
    x=nmod_poly([0,1],p)%h
    xp=x
    for k in range(1,d+1):
        xp=xp.pow_mod(p,h)
        if k in tests:assert (xp-x).gcd(h).degree()==0
    assert xp==x

def check(n,plist=None):
    f=trace(n)
    m=f.degree()
    if m==1:return []
    # For 2,3 transitivity suffices. For 4 we require a 3-cycle.
    need3=m==4
    # A single cycle fixing at least three letters; also allow a transposition.
    needcycle=m>=5
    ks={k for k in range(2,m) if m%k==0} if m>=5 else set()
    signs={0,1} if m<=4 else set()
    if n==10:signs.remove(0)
    used=[]
    for p in primes() if plist is None else plist:
        if n*(n-1)*(n+1)%p==0:
            continue
        old=(need3,needcycle,len(ks),len(signs))
        fp=nmod_poly([int(c%p) for c in f.coeffs()],p)
        assert fp.degree()==m
        u,fac=fp.factor()
        assert all(a==1 for h,a in fac)
        product=nmod_poly([int(u)],p)
        for h,a in fac:
            check_irreducible(h,p)
            product*=h**a
        assert product==fp
        ds=[h.degree() for h,a in fac]
        if 3 in ds:need3=False
        for i,e in enumerate(ds):
            if e<2:continue
            if all(i==j or gcd(e,d)==1 for j,d in enumerate(ds)):
                ks={k for k in ks if e<=k or e%k==0}
                if e<=m-3:needcycle=False
        for typ in signs.copy():
            L=lcm(*ds)
            bits=set()
            for h,a in fac:
                d=h.degree()
                c=h(-2)*(h(2) if typ==0 else (-1)**d)
                assert c
                bits.add(((L//d)%2)*int(pow(int(c),(p-1)//2,p)==p-1))
            if len(bits)==2:signs.remove(typ)
        if (need3,needcycle,len(ks),len(signs))!=old:used.append(p)
        if not (need3 or needcycle or ks or signs):break
    assert not (need3 or needcycle or ks or signs),(n,need3,needcycle,ks,signs)
    return used

if __name__=='__main__':
    path=Path(__file__).with_name('trace_primes.txt')
    if '--generate' in sys.argv:
        with path.open('w') as stream:
            for n in range(4,1001):
                print(n,*check(n),file=stream,flush=True)
    else:
        lines=path.read_text().splitlines()
        assert len(lines)==997
        for n,line in enumerate(lines,4):
            j,*ps=map(int,line.split())
            assert j==n and set(ps)<=set(primes()) and check(n,ps)==ps
        print('All 997 trace indices checked.')
