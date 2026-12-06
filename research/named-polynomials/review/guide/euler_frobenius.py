"""Exact certificates for the two projections of the Euler–Frobenius curve.

Requires Python 3 and python-flint. Run from any directory:
  python euler_frobenius.py make-reverse 1000
  python euler_frobenius.py make-fixed 160
  python euler_frobenius.py verify
"""
from argparse import ArgumentParser
from functools import lru_cache
from math import comb, factorial, isqrt
from pathlib import Path
import csv
from flint import fmpz_poly, nmod_poly

DIR = Path(__file__).resolve().parent

def prime(p):
    return p > 1 and all(p%d for d in range(2, isqrt(p)+1))

def legendre(a, p):
    return 0 if a%p==0 else (1 if pow(a%p, (p-1)//2, p)==1 else -1)

def eulerian_fiber(nmax, r, p):
    """All Euler–Frobenius polynomials at rho=r modulo p, in the z coordinate."""
    Z = nmod_poly([0, 1], p)
    P = nmod_poly([1], p)
    diff = Z*(1-Z)
    for n in range(1, nmax+1):
        P = (r+(n-r)*Z)*P + diff*P.derivative()
        yield n, P

def schur_chars(p, nmax):
    fact = 1
    chars = {}
    for n in range(1, nmax+1):
        fact = fact*n % p
        unit = (-1)**(n*(n-1)//2)*(fact if n%2 else 1)
        chars[n] = legendre(unit, p)
    return chars

def reverse_generate(limit):
    # A quadratic nonresidue ratio rules out a constant times a square.
    missing = set(range(2, limit+1))
    certificates = []
    primes = [p for p in range(max(101, limit+1), max(101, limit+1)+800) if prime(p)]
    for p in primes:
        expected = schur_chars(p, limit)
        for r in range(2, 35):
            for n, P in eulerian_fiber(max(missing), r, p):
                if n in missing and P.degree()==n:
                    v = int(P.discriminant())
                    if legendre(v, p)==-expected[n]:
                        certificates.append((n,p,r,v,expected[n]))
                        missing.remove(n)
            if not missing:
                return sorted(certificates)
    raise RuntimeError(('reverse', sorted(missing)))

@lru_cache(None)
def moments(z, nmax):
    m=[1]
    for n in range(1, nmax+1):
        m.append(z*sum(comb(n,j)*(1-z)**(j-1)*m[n-j] for j in range(1,n+1)))
    return m

def fixed_polynomial(z, n, nmax):
    m = moments(z, nmax)
    return fmpz_poly([comb(n,j)*m[n-j] for j in range(n+1)])

def cycle_tags(F, p):
    g = nmod_poly(F.coeffs(), p)
    factors = g.factor()[1]
    if any(e!=1 for _,e in factors):
        return set()
    lengths = [h.degree() for h,_ in factors]
    n=F.degree()
    tags = set()
    if n-1 in lengths: tags.add('primitive')
    if (n-len(lengths))%2: tags.add('odd')
    for r in set(lengths):
        if not prime(r): continue
        if n//2 < r < n: tags.add('primitive')
        if sum(d%r==0 for d in lengths)==1:
            if r==2: tags.add('transposition')
            if r<=n-3: tags.add('jordan')
    return tags

def full(n,tags):
    if n<=2: return True
    if not (prime(n) or 'primitive' in tags): return False
    return 'transposition' in tags or {'jordan','odd'} <= tags

def fixed_generate(nmax):
    primes = [p for p in range(3, 25000, 2) if prime(p)]
    rows = []
    for z in (2,-2,3,-3):
        for n in range(1, nmax+1):
            F=fixed_polynomial(z,n,nmax); tags=set(); witnesses=[]
            if not full(n,tags):
                for p in primes:
                    info=cycle_tags(F,p)
                    if info-tags:
                        tags.update(info);witnesses.append(p)
                    if full(n,tags):break
            if not full(n,tags): raise RuntimeError((z,n,witnesses,tags))
            rows.append((z,n,' '.join(map(str,witnesses))))
    return rows

def write(name, headers, data):
    with (DIR/name).open('w', newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(headers);w.writerows(data)
    print(name, len(data), 'records')

def verify():
    with (DIR/'euler-frobenius-reverse.csv').open() as f:
        rows=[tuple(map(int,r)) for r in list(csv.reader(f))[1:]]
    limit=max(r[0] for r in rows)
    assert [r[0] for r in rows]==list(range(2, limit+1))
    for p,r in sorted({(p,r) for _,p,r,_,_ in rows}):
        assert prime(p) and p>limit
        selected={n:(d,s) for n,q,a,d,s in rows if (q,a)==(p,r)}
        expected=schur_chars(p,limit)
        for n,P in eulerian_fiber(max(selected),r,p):
            if n in selected:
                # Different expression: signed resultant instead of the discriminant method.
                a=int(P.leading_coefficient())
                d=(-1)**(n*(n-1)//2)*int(P.resultant(P.derivative()))*pow(a,-1,p)%p
                assert P.degree()==n and (d,expected[n])==selected[n] and legendre(d,p)==-expected[n]
    print('reverse geometric witnesses replayed through',limit)
    with (DIR/'euler-frobenius-fixed.csv').open() as f:
        rows=list(csv.reader(f))[1:]
    nmax=max(int(r[1]) for r in rows)
    assert [(int(z),int(n)) for z,n,ps in rows]==[(z,n) for z in (2,-2,3,-3) for n in range(1,nmax+1)]
    for z,n,ps in rows:
        z,n=int(z),int(n);F=fixed_polynomial(z,n,nmax)
        active=set()
        for p in map(int,ps.split()):
            assert prime(p);active.update(cycle_tags(F,p))
        assert full(n,active)
    print('four arithmetic families replayed through',nmax)

if __name__=='__main__':
    p=ArgumentParser();p.add_argument('operation',choices=['make-reverse','make-fixed','verify'])
    p.add_argument('limit',type=int,nargs='?');args=p.parse_args()
    if args.operation=='make-reverse':
        write('euler-frobenius-reverse.csv',('degree','p','rho_mod_p','discriminant_mod_p','schur_character'),reverse_generate(args.limit))
    elif args.operation=='make-fixed':
        write('euler-frobenius-fixed.csv',('z','degree','witness_primes'),fixed_generate(args.limit))
    else:verify()
