#!/usr/bin/env python3
"""Verify nine complete Apéry Galois-group certificates by exact arithmetic.

Requires python-flint. No factorization or Galois-group routine is called.
The input records one explicit prime-degree factor and a nonsquare modular
discriminant for each irreducible polynomial. Usage:

    python3 scripts/research_apery_groups_sixth.py [certificate-ledger.json]
"""

import json
from math import comb, isqrt
from pathlib import Path
import sys
import time

from flint import nmod_poly


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def polynomial(n, q):
    """Construct the monic reciprocal directly from integer binomials."""
    return nmod_poly([comb(n,n-i)**2 * comb(2*n-i,n-i)**2 % q
                      for i in range(n+1)],q)


def main():
    ledger=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'content/named-updates/2026-12-08-sixth/apery-galois-certificates.json'
    rows=json.loads(ledger.read_text())
    assert [r['degree'] for r in rows]==[64,128,150,256,512,750,1024,1250,3750]
    for row in rows:
        start=time.monotonic()
        n,q,ell=row['degree'],row['prime'],row['factor_degree']
        assert prime(q) and prime(ell) and q>2*n and n//2<ell<=n-3
        f=polynomial(n,q)
        assert f.degree()==n and int(f.leading_coefficient())==1
        h=nmod_poly(row['factor_coefficients'],q)
        assert h.degree()==ell and int(h.leading_coefficient())==1
        quotient,remainder=divmod(f,h)
        assert not remainder and quotient.degree()==n-ell
        x=nmod_poly([0,1],q)
        # Rabin's criterion for the prime degree ell.
        assert x.pow_mod(q**ell,h)==x
        assert h.gcd(x.pow_mod(q,h)-x).degree()==0
        derivative=f.derivative()
        assert f.gcd(derivative).degree()==0
        discriminant=int(f.resultant(derivative))
        if (n*(n-1)//2)%2:
            discriminant=-discriminant
        discriminant%=q
        assert discriminant==row['discriminant_mod_prime']
        assert pow(discriminant,(q-1)//2,q)==q-1
        print(f'PASS n={n}, q={q}, prime cycle={ell}, disc={discriminant}; '
              f'{time.monotonic()-start:.3f}s',flush=True)
    print('PASS: all nine full symmetric-group certificates; no factorization or Galois black box used')


if __name__=='__main__':
    main()
