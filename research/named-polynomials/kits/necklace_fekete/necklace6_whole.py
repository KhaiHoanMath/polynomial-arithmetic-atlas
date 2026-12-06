"""Prove disjointness from the finite cyclotomic part of P_{6p} for each recorded p."""
from itertools import count
from math import lcm
import json
from pathlib import Path
import sys

from flint import nmod_poly
from sympy import isprime, primerange

from necklace6 import residual


def evidence(p, primes=None):
    modulus = lcm(p-1, 6) if p % 6 == 5 else p-1
    f = residual(p)
    coeffs = list(map(int, f.coeffs()))
    candidates = primes if primes is not None else (1+k*modulus for k in count(1))
    for ell in candidates:
        if not isprime(ell) or ell % modulus != 1:
            continue
        disc = int(nmod_poly(coeffs, ell).discriminant())
        if pow(disc, (ell-1)//2, ell) == ell-1:
            return {'p': p, 'modulus': modulus, 'ell': ell, 'disc_mod_ell': disc}
    raise ValueError(f'No witness for {p}')


if __name__ == '__main__':
    verify = sys.argv[1]=='--verify'
    bound = int(sys.argv[2] if verify else sys.argv[1])
    path = Path(sys.argv[3] if verify else sys.argv[2])
    if verify:
        rows = json.loads(path.read_text())
        assert [r['p'] for r in rows] == list(primerange(5,bound+1))
        for r in rows:
            assert evidence(r['p'], [r['ell']]) == r
        print('Verified disjointness for',len(rows),'primes')
    else:
        rows = []
        for p in primerange(5,bound+1):
            rows.append(evidence(p))
            path.write_text(json.dumps(rows,indent=1)+'\n')
        print('Created disjointness certificates for',len(rows),'primes')
