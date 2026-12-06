"""Verify each quadratic-intersection witness for the whole principal Fekete groups."""
import json
from math import gcd, lcm
from pathlib import Path
import sys

from sympy import factorint, isprime
from fekete_groups import residual, trace_mod


def verify(row):
    n, p, q = row['n'], row['p'], row['q']
    assert p > q > 2 and isprime(p) and isprime(q) and n == p*q
    modulus = lcm(p-1, q-1, gcd(n+1, p+q), n)
    prime = row['ell']
    assert modulus == row['L'] and prime < 2**64 and isprime(prime) and prime % modulus == 1
    f = residual(p,q)
    disc = int(trace_mod(f, prime).discriminant())
    assert disc == row['disc_mod_ell'] and pow(disc,(prime-1)//2,prime) == prime-1


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('fekete_whole.json')
    lo = int(sys.argv[2]) if len(sys.argv)>2 else 3
    hi = int(sys.argv[3]) if len(sys.argv)>3 else 11000
    rows = json.loads(path.read_text())
    expected = []
    for n in range(3,11001,2):
        factors = factorint(n)
        if len(factors)==2 and max(factors.values())==1:
            expected.append(n)
    assert [row['n'] for row in rows] == expected
    for row in rows:
        if lo<=row['n']<=hi:
            verify(row)
            print('verified whole Fekete n =',row['n'],flush=True)
