#!/usr/bin/env python3
"""Generate exact modular S_n certificates for the two Apéry families."""
from math import comb
from pathlib import Path
import json,time
from flint import nmod_poly

def primes(n):
    sieve=bytearray(b'\x01')*(n+1);sieve[:2]=b'\x00\x00'
    for p in range(2,int(n**0.5)+1):
        if sieve[p]: sieve[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if sieve[p]]

ps=primes(10000)
output=[]
t0=time.time()
for kind in (2,3):
 for n in range(1,61):
    cs=[comb(n,k)**2*comb(n+k,k)**(kind-1) for k in range(n+1)]
    need=set() if n==1 else {'irreducible'} if n==2 else {'irreducible','stabilizer_cycle','transposition'}
    ws={}
    for p in ps:
        if not need:break
        if cs[-1]%p==0:continue
        f=nmod_poly([c%p for c in cs],p)
        lc,fac=f.factor()
        if any(e!=1 for g,e in fac):continue
        ds=sorted(g.degree() for g,e in fac)
        got=[]
        if ds==[n] and 'irreducible' in need:got.append('irreducible')
        if ds==[1,n-1] and 'stabilizer_cycle' in need:got.append('stabilizer_cycle')
        if sum(d%2==0 for d in ds)==1 and 2 in ds and 'transposition' in need:got.append('transposition')
        if got:
            witness={'p':p,'unit':int(lc),'degrees':ds,'factors':[[int(c) for c in g] for g,e in fac]}
            for k in got:ws[k]=witness;need.remove(k)
    output.append({'kind':kind,'n':n,'coefficients':cs,'witnesses':ws,'missing':sorted(need)})
    print(kind,n,'OK' if not need else 'MISSING '+','.join(sorted(need)),flush=True)
Path('research/coverage/apery_certificates.json').write_text(json.dumps({'bound':60,'description':'Both Apéry families: exact modular factors certify S_n in degrees 1..60 where missing=[]','cases':output},indent=2)+'\n')
print('elapsed',time.time()-t0)
