"""Certify square-class independence of the period-three cubic discriminants.
Each (p,z) gives the residue maps of Z[zeta_k] at the primes above p.
Only Python's standard library is required. Run with --replay to validate stored witnesses.
"""
import argparse
import json
from math import gcd, isqrt
from pathlib import Path

def primes_below(n):
    table = bytearray(b'\x01') * (n+1)
    table[0:2] = b'\x00\x00'
    for p in range(2, isqrt(n)+1):
        if table[p]:
            table[p*p:n+1:p] = bytes((n-p*p)//p+1)
    return [i for i in range(n+1) if table[i]]

def divisors(k):
    return [p for p in primes_below(k) if k % p == 0]

def add_reductions(k, p, z, units, perm, basis):
    if pow(z,k,p) != 1 or any(pow(z,k//q,p)==1 for q in divisors(k)):
        raise ValueError('residue root has wrong order')
    vals=[pow(z,a,p) for a in units]
    symbols=[pow((-27*t*t+176*t-1472)%p,(p-1)//2,p) for t in vals]
    if 0 in symbols:
        return False
    # A row is the list of quadratic characters for a fixed embedding.
    old=len(basis)
    for indices in perm:
        row=sum((symbols[j]==p-1)<<i for i,j in enumerate(indices))
        while row:
            i=row.bit_length()-1
            if i not in basis:
                basis[i]=row
                break
            row ^= basis[i]
    return len(basis)>old

def run(k, primes, witnesses=None):
    units=[a for a in range(1,k) if gcd(a,k)==1]
    where={a:i for i,a in enumerate(units)}
    perm=[[where[a*b%k] for a in units] for b in units]
    basis={}
    chosen=[]
    if witnesses is None:
        def pairs():
            for p in primes:
                if p==2 or (p-1)%k != 0:
                    continue
                for x in range(2,p):
                    z=pow(x,(p-1)//k,p)
                    if all(pow(z,k//q,p)!=1 for q in divisors(k)):
                        yield p,z
                        break
        source=pairs()
    else:
        source=witnesses
    for p,z in source:
        if p not in primes or (p-1)%k:
            raise ValueError('invalid split prime')
        if add_reductions(k,p,z,units,perm,basis):
            chosen.append([p,z])
        if len(basis)==len(units):
            break
        if witnesses is None and p>180000:
            break
    return {'k':k,'phi':len(units),'rank':len(basis),'places':chosen}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--max-k',type=int,default=1000)
    ap.add_argument('--replay',action='store_true')
    ap.add_argument('--file',type=Path,default=Path(__file__).with_name('parabolic-certificates.json'))
    opt=ap.parse_args()
    primes=primes_below(200000)
    if opt.replay:
        items = json.loads(opt.file.read_text())
        assert [row['k'] for row in items] == list(range(2, opt.max_k + 1))
        for item in items:
            verified = run(item['k'], primes, item['places'])
            assert verified == item and verified['rank'] == verified['phi'], item['k']
        print(f"Full discriminant rank at all {len(items)} orders from 2 to {opt.max_k}.")
    else:
        out=[]
        for k in range(2,opt.max_k+1):
            out.append(run(k,primes))
        opt.file.write_text(json.dumps(out,indent=1)+'\n')
        print(f"{sum(z['rank']==z['phi'] for z in out)} full; deficient k:",[z['k'] for z in out if z['rank']!=z['phi']])
if __name__=='__main__':
    main()
