"""Exact witnesses for the groups of period-four parabolic-parameter factors.
The generator uses python-flint; --replay checks every witness using stdlib.
"""
import argparse
import json
from math import gcd
from pathlib import Path
from check_parabolic import primes_below,divisors

def disc(z,p):
    value=16
    for a in [-619,23722,-366579,2799652,-12598144,60081152]:
        value=(value*z+a)%p
    return value

def sextic_fiber(z): # degree-six fiber of the period-four multiplier map
    return [-16,-8,z-5,6,4,2,1]

def modpoly(v,m,p):
    v=[x%p for x in v]
    while v and v[-1]==0: v.pop()
    while len(v)>=len(m):
        off=len(v)-len(m)
        c=v[-1]*pow(m[-1],-1,p)%p
        for i in range(len(m)): v[off+i]=(v[off+i]-c*m[i])%p
        while v and v[-1]==0: v.pop()
    return v

def mulmod(a,b,m,p):
    if not a or not b: return []
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): v[i+j]+=x*y
    return modpoly(v,m,p)

def frob(a,m,p):
    b=[1]
    e=p
    while e:
        if e%2: b=mulmod(a,b,m,p)
        a=mulmod(a,a,m,p)
        e//=2
    return b

def degrees(z,p):
    m=sextic_fiber(z)
    v=[0,1]
    counts={}
    for d in range(1,7):
        v=frob(v,m,p)
        w=v+[0]*(max(2-len(v),0))
        w[1]=(w[1]-1)%p
        a,b=m,modpoly(w,m,p)
        while b: a,b=b,modpoly(a,b,p)
        linearized=len(a)-1
        counts[d]=(linearized-sum(i*c for i,c in counts.items() if d%i==0))//d
    return sorted(i for i,c in counts.items() for _ in range(c))

def read_type(ds):
    if ds==[6]: return 'transitive'
    if ds==[1,5]: return 'primitive'
    if ds in ([1,1,1,1,2],[1,2,3]): return 'transposition'
    return None

def perform(k,primes,cert=None):
    us=[a for a in range(1,k) if gcd(a,k)==1]
    where={a:i for i,a in enumerate(us)}
    perm=[[where[a*b%k] for a in us] for b in us]
    basis={}
    types={}
    places=[]
    if cert:
        ps=sorted({p for p,z in cert['places']}|{v[0] for v in cert['cycles'].values()})
    else:
        from flint import nmod_poly
        ps=(p for p in primes if p>2 and (p-1)%k==0)
    for p in ps:
        assert p in primes and p>2 and (p-1)%k==0
        if cert:
            zs=[z for P,z in cert['places'] if P==p]
            candidates=[(c,x) for c,(P,x) in cert['cycles'].items() if P==p]
            for c,x in candidates:
                assert pow(x,k,p)==1 and all(pow(x,k//f,p)!=1 for f in divisors(k))
                assert disc(x,p) and read_type(degrees(x,p))==c
                types[c]=[p,x]
            if not zs:continue
            z=zs[0]
            assert pow(z,k,p)==1 and all(pow(z,k//f,p)!=1 for f in divisors(k))
        else:
            for i in range(2,p):
                z=pow(i,(p-1)//k,p)
                if all(pow(z,k//f,p)!=1 for f in divisors(k)): break
        roots=[pow(z,a,p) for a in us]
        syms=[pow(disc(x,p),(p-1)//2,p) for x in roots]
        if not cert and len(types)<3:
            for x,s in zip(roots,syms):
                if not s:continue
                ds=sorted(f.degree() for f,e in nmod_poly(sextic_fiber(x),p).factor()[1])
                c=read_type(ds)
                if c and c not in types: types[c]=[p,x]
                if len(types)==3:break
        if 0 not in syms and len(basis)<len(us):
            before=len(basis)
            for permrow in perm:
                row=sum((syms[j]==p-1)<<i for i,j in enumerate(permrow))
                while row:
                    i=row.bit_length()-1
                    if i not in basis:
                        basis[i]=row
                        break
                    row ^= basis[i]
            if len(basis)>before: places.append([p,z])
        if len(types)==3 and len(basis)==len(us): break
        if not cert and p>120000:break
    out=dict(k=k,phi=len(us),rank=len(basis),places=places,cycles=types)
    if cert:assert out==cert,(out,cert)
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--max-k',type=int,default=1000)
    ap.add_argument('--file',type=Path,default=Path(__file__).with_name('period4-certificates.json'))
    ap.add_argument('--replay',action='store_true')
    a=ap.parse_args()
    primes=primes_below(200000)
    if a.replay:
        items = json.loads(a.file.read_text())
        assert [row['k'] for row in items] == list(range(2, a.max_k + 1))
        expected_types = {'transitive', 'primitive', 'transposition'}
        for cert in items:
            verified = perform(cert['k'], primes, cert)
            assert verified['rank'] == verified['phi'], cert['k']
            assert set(verified['cycles']) == expected_types, cert['k']
        print(f"Full rank and three required cycle types at all {len(items)} orders.")
    else:
        out=[perform(k,primes) for k in range(2,a.max_k+1)]
        a.file.write_text(json.dumps(out,indent=1)+'\n')
        print('failures:',[v['k'] for v in out if len(v['cycles'])!=3 or v['rank']!=v['phi']])
