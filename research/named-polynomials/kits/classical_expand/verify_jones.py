"""Frobenius certificates for Galois groups of normalized torus-knot Jones polynomials.

Requires Python 3.10+, python-flint 0.9+. Run without Python's -O option.
python verify_jones.py search 42 > jones_certificates.json
python verify_jones.py verify jones_certificates.json --total-bound 42
"""
import argparse
import json
import sys
from math import gcd, isqrt
from flint import nmod_poly


def primes(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[:2] = bytes(2)
    for k in range(2,isqrt(n)+1):
        if sieve[k]:
            sieve[k*k::k] = bytes((n-k*k)//k+1)
    return [i for i in range(2,n+1) if sieve[i]]


def normalized(a, b):
    assert 2 <= a < b and gcd(a, b) == 1
    total = a + b
    numerator = [0] * (total + 1)
    numerator[0] = numerator[total] = 1
    numerator[a+1] = numerator[b+1] = -1
    f = [0] * (total - 1)
    for i in range(total, 1, -1):
        f[i-2] = numerator[i]
        numerator[i-2] += numerator[i]
    assert numerator[:2] == [0,0] and f[-1] == 1 and f[0] == -1
    if total % 2 == 0:
        assert not any(f[1::2])
        return f[::2], True
    return f, False


def witnessed(coeffs, paired, prime):
    f = nmod_poly(coeffs, prime)
    if f.gcd(f.derivative()).degree():
        return set()
    degree = f.degree()
    factors = f.factor()[1]
    lengths = sorted(g.degree() for g, _ in factors)
    roles = set()
    if lengths == [1,degree-1]:
        roles.add('point_stabilizer')
    if [k for k in lengths if k % 2 == 0] == [2]:
        roles.add('swap')
    return roles


def required(d, paired):
    roles = {'point_stabilizer','swap'} if d > 2 else set()
    return roles


def find(a,b,candidates):
    f, paired = normalized(a,b)
    needed = required(len(f)-1,paired)
    record = {'a':a,'b':b}
    for q in candidates:
        for role in needed & witnessed(f,paired,q):
            record[role] = q
        needed -= record.keys()
        if not needed:
            break
    return record,needed


def verify(record):
    f,paired = normalized(record['a'],record['b'])
    if paired and (len(f) - 1) % 2 == 0:
        reduced = nmod_poly(f, 2)
        assert reduced.gcd(reduced.derivative()).degree() == 0
    for role in required(len(f)-1,paired):
        q = record[role]
        assert q in primes(q) and role in witnessed(f,paired,q)


def pairs(bound):
    return [(a,b) for a in range(2,bound//2+1) for b in range(a+1,bound-a+1) if gcd(a,b)==1]


def main():
    if not __debug__:
        raise RuntimeError("Exactly checking certificates requires Python without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command',required=True)
    search = sub.add_parser('search')
    search.add_argument('bound',type=int)
    search.add_argument('--witness-bound',type=int,default=7500)
    check = sub.add_parser('verify')
    check.add_argument('file')
    check.add_argument('--total-bound',type=int,default=0)
    args=parser.parse_args()
    if args.command=='verify':
        with open(args.file) as src:
            records=json.load(src)
        for record in records:
            verify(record)
        indices={(r['a'],r['b']) for r in records}
        assert len(records)==len(indices)
        assert set(pairs(args.total_bound)) <= indices
        print(f'Verified {len(indices)} torus-knot Galois-group certificates.')
        return
    data=[]
    candidates=primes(args.witness_bound)
    for a,b in pairs(args.bound):
        record,missing=find(a,b,candidates)
        if missing:
            print('INCOMPLETE',a,b,missing,record,file=sys.stderr,flush=True)
        else:
            verify(record)
            data.append(record)
            print('verified',a,b,file=sys.stderr,flush=True)
    print(json.dumps(data,indent=1))


if __name__=='__main__':
    main()
