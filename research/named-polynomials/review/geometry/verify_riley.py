"""Generate or replay Frobenius certificates for parabolic twist-knot Riley polynomials.

Usage: python verify_riley.py          (replay riley_examples.json)
       python verify_riley.py make N  (build the cases 0 < |q| <= N)
       python verify_riley.py ramification N B  (test every 0 < |q| <= N and prime <= B)
Dependencies: python-flint >= 0.6
"""
from functools import cache
from math import isqrt
from pathlib import Path
import json
import sys
from flint import fmpz_poly, nmod_poly

X=fmpz_poly([0,1])
@cache
def riley(q):
    if q==0: return fmpz_poly([1])
    if q==1: return 1-X
    if q<0: return (X*X+2)*riley(q+1)-riley(q+2)
    return (X*X+2)*riley(q-1)-riley(q-2)

@cache
def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))

def pattern(f,p):
    assert prime(p)
    g=nmod_poly([int(c)%p for c in f],p)
    if g.degree()!=f.degree() or g.gcd(g.derivative()).degree():
        return None
    return sorted(h.degree() for h,e in g.factor()[1])

def properties(parts,n):
    long_prime=any(k>n//2 and prime(k) for k in parts)
    primitive=long_prime or (n-1 in parts and n>2)
    contains_alternating=False
    transposition=False
    for k in parts:
        if k!=2 and not (prime(k) and k<=n-3): continue
        if sum(t%k==0 for t in parts)==1:
            contains_alternating=True
            if k==2: transposition=True
    odd=(n-len(parts))%2==1
    return primitive,contains_alternating,transposition or odd

def verify(q,primes):
    f=riley(q)
    n=f.degree()
    assert n==2*abs(q)-int(q>0)
    if n<=2: return {'q':q,'degree':n,'group':f'S{n}','primes':[]}
    flags=[prime(n),False,False]
    witnesses=[]
    square=None
    for p in primes:
        if not prime(p): continue
        parts=pattern(f,p)
        if parts is None: continue
        if p>127 and not flags[2] and square is None:
            discriminant=int(f.discriminant())
            square=discriminant>0 and isqrt(discriminant)**2==discriminant
        new=[a or b for a,b in zip(flags,properties(parts,n))]
        if new!=flags:
            witnesses.append(p)
            flags=new
        if flags[0] and flags[1] and (flags[2] or square): break
    if not (flags[0] and flags[1] and (flags[2] or square)):
        raise ValueError(f'Need further local data for q={q}, degree={n}, flags={flags}, square={square}')
    return {'q':q,'degree':n,'group':('A' if square else 'S')+str(n),'primes':witnesses}

def verify_ramification(limit, prime_bound):
    """Independently test the claimed possible repeated factor in every reduction."""
    count = 0
    double_roots = 0
    for p in range(2, prime_bound + 1):
        if not prime(p):
            continue
        u = nmod_poly([0, 1], p)
        for direction in (1, -1):
            previous = nmod_poly([1], p)
            current = 1 - u if direction == 1 else u*u + u + 1
            for index in range(1, limit + 1):
                q = direction * index
                h = 4*q - 1
                common = current.gcd(current.derivative())
                if common.degree() > 0:
                    assert p != 2 and h % p != 0
                    assert common == u + (2 * pow(h, -1, p)) % p
                    assert current % (common**3) != 0
                    double_roots += 1
                previous, current = current, (u*u + 2)*current - previous
                count += 1
    print(f"Verified {count} twist/prime reductions, including {double_roots} with a double root")

def main():
    p=Path(__file__).with_name('riley_examples.json')
    if len(sys.argv)>1 and sys.argv[1]=='ramification':
        verify_ramification(int(sys.argv[2]), int(sys.argv[3]))
        return
    if len(sys.argv)>1 and sys.argv[1]=='make':
        limit=int(sys.argv[2])
        table=[verify(q,range(2,40000)) for k in range(1,limit+1) for q in (k,-k)]
        p.write_text(json.dumps(table,indent=2)+'\n')
    else:
        table=json.loads(p.read_text())
        limit = max(abs(row['q']) for row in table)
        assert sorted(row['q'] for row in table) == [q for q in range(-limit, limit + 1) if q]
        for row in table: assert verify(row['q'],row['primes'])==row
    print(f"{len(table)} certified twist-knot Riley groups, maximum degree {max(r['degree'] for r in table)}")
if __name__=='__main__': main()
