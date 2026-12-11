"""Generate exact modular and inert-prime certificates for diagonal Hermite Wronskians.
The verification mode reconstructs coefficients, checks finite-field irreducibility
by Rabin's criterion, multiplies every factor, and verifies exhaustive coverage.
"""
from pathlib import Path
from math import isqrt, prod
import json,sys,time
from flint import nmod_poly

BASE=Path(__file__).resolve().parent
D=[1,2,3,5,6,7,10,14,15,21,30,35,42,70,105,210]

def isprime(n):
    if n<2:return False
    if n%2==0:return n==2
    d=3
    while d*d<=n:
        if n%d==0:return False
        d+=2
    return True

def prime_divisors(n):
    out=[];p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:out.append(n)
    return out

def neg_character(d,p):return pow((-d)%p,(p-1)//2,p)==p-1

def common_inert(p):
    return p>7 and p%4==3 and all(pow(a,(p-1)//2,p)==1 for a in [2,3,5,7])

def make_chain():
    p=999
    while not (isprime(p) and common_inert(p)):p-=2
    chain=[p]
    while 3*p<24_000_000_000:
        q=149*p//100
        if q%2==0:q-=1
        while q>p and not (isprime(q) and common_inert(q)):q-=2
        if q<=p:
            q=p+2
            while not (isprime(q) and common_inert(q)):q+=2
        chain.append(q);p=q
    return chain

def wn_mod(n,p):
    x=nmod_poly([0,1],p);hm=nmod_poly([1],p);h=x
    if n==0:return hm
    for j in range(1,n):hm,h=h,x*h-j*hm
    hp=x*h-n*hm
    return (n+1)*h*h-n*hm*hp

def wn_mod_direct(n,p):
    """Independent reconstruction from the explicit Hermite coefficient formula."""
    assert p>n+1
    fac=[1]*(n+2)
    for j in range(1,n+2):fac[j]=fac[j-1]*j%p
    ifac=[pow(a,-1,p) for a in fac]
    inv2=pow(2,-1,p)
    def he(s):
        cs=[0]*(s+1)
        for k in range(s//2+1):
            cs[s-2*k]=fac[s]*pow(-inv2,k,p)*ifac[k]*ifac[s-2*k]%p
        return nmod_poly(cs,p)
    hn,hp=he(n),he(n+1)
    return hn*hp.derivative()-hp*hn.derivative()

def possible_degrees(facs,maxd):
    bits=1;mask=(1<<(maxd+1))-1
    for f,e in facs:
        d=f.degree()
        for _ in range(e):bits|=(bits<<d)&mask
    return {k for k in range(2,maxd+1,2) if (bits>>k)&1}

def verify_irred(f,p):
    d=f.degree()
    if d<1 or int(f[d])!=1:raise AssertionError('bad monic factor')
    x=nmod_poly([0,1],p)
    frob_cache={0:x%f,1:x.pow_mod(p,f)}
    def frob(k):
        if k not in frob_cache:
            t=frob(k//2)
            z=t.compose_mod(t,f)
            if k%2:z=z.compose_mod(frob_cache[1],f)
            frob_cache[k]=z
        return frob_cache[k]
    if frob(d)!=x%f:raise AssertionError('Rabin final Frobenius')
    for r in prime_divisors(d):
        if (frob(d//r)-x).gcd(f).degree()!=0:raise AssertionError('Rabin gcd')

def generate():
    ns=sorted({d*s*s-1 for d in D for s in range(1,isqrt(1000//d)+1) if 1<=d*s*s-1<1000})
    chain=make_chain()
    print('Chain',len(chain),chain,flush=True)
    out={'squareclasses':D,'finite_bound':1000,'prime_chain':chain,'finite':[]}
    started=time.time()
    for n in ns:
        poss=set(range(2,n+1,2));w=[];p=2*n+1
        if p%2==0:p+=1
        tries=0
        while poss:
            while not isprime(p):p+=2
            f=wn_mod(n,p)
            if f.gcd(f.derivative()).degree()==0:
                unit,fac=f.factor()
                new=poss & possible_degrees(fac,n)
                if new!=poss:
                    w.append({'p':p,'factors':[[list(map(int,h)),e] for h,e in fac]})
                    poss=new
            p+=2;tries+=1
            if tries>80:raise RuntimeError(('too many',n,poss))
        out['finite'].append({'n':n,'witnesses':w})
        (BASE/'wronskian_certificates.json').write_text(json.dumps(out,separators=(',',':')))
        print(n,'witnesses',len(w),'tried',tries,'seconds',round(time.time()-started,1),flush=True)
    verify(out)

def verify(data=None):
    if data is None:data=json.loads((BASE/'wronskian_certificates.json').read_text())
    assert data['squareclasses']==D
    assert isprime(2399) and isprime(4373)
    chain=data['prime_chain']
    assert chain[0]<=1000 and 3*chain[0]>2000
    assert 3*chain[-1]>=24_000_000_000
    for p in chain:assert isprime(p) and all(neg_character(d,p) for d in D)
    for a,b in zip(chain,chain[1:]):
        assert a<b
        for n in range((3*a-1)//2+1,b):
            assert not any((n+1)%d==0 and isqrt((n+1)//d)**2==(n+1)//d for d in D),(a,b,n)
    ns=sorted({d*s*s-1 for d in D for s in range(1,isqrt(1000//d)+1) if 1<=d*s*s-1<1000})
    assert [r['n'] for r in data['finite']]==ns
    witness_count=0;factor_count=0
    for row in data['finite']:
        n=row['n'];poss=set(range(2,n+1,2))
        for w in row['witnesses']:
            p=w['p'];assert isprime(p)
            fac=[];product=nmod_poly([1],p)
            for cs,e in w['factors']:
                h=nmod_poly(cs,p);assert e>=1
                verify_irred(h,p);product*=h**e;fac.append((h,e));factor_count+=1
            assert product==wn_mod_direct(n,p)
            assert product.gcd(product.derivative()).degree()==0
            poss &= possible_degrees(fac,n);witness_count+=1
        assert not poss,(n,poss)
    result={'status':'verified','finite_indices':len(ns),'prime_chain_length':len(chain),'modular_witnesses':witness_count,'irreducible_factors_checked':factor_count,'largest_finite_n':max(ns),'chain_last':chain[-1]}
    (BASE/'wronskian_verification.json').write_text(json.dumps(result,indent=2))
    print(result,flush=True)

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='verify':verify()
    else:generate()
