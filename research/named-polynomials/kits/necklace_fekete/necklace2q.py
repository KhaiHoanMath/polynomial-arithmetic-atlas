"""Verify finite irreducibility, symmetric group and cyclotomic-intersection claims."""
import json
from math import lcm
from pathlib import Path
import sys

from flint import fmpz_poly, nmod_poly
from sympy import divisors, isprime, primerange

from modular_group import SymmetricCertificate


def residual(q, p):
    assert q in (5, 7, 11) and isprime(p) and p > q
    x = fmpz_poly([0, 1])
    def P(z):
        return z**(2*q)-z**q-z**2+z
    h, remainder = divmod(P(x**p)-P(x),x**p-x)
    assert not remainder
    orders = {k for k in divisors(q-1) if k > 2} | {6}
    remove = sorted(k for k in orders if p % k != 1)
    for k in remove:
        h, remainder = divmod(h, fmpz_poly.cyclotomic(k))
        assert not remainder
    assert h.degree() % 2 == 1 and h[0] == 1
    return h, remove


def verify(row, q):
    p = row['p']
    assert row['q'] == q
    f, removed = residual(q,p)
    degree = f.degree()
    assert degree == row['d'] and removed == row['cyclo']
    coeffs = list(map(int, f.coeffs()))
    group = SymmetricCertificate(degree)
    noncube = False
    for witness in row['witnesses']:
        prime = witness['ell']
        assert isprime(prime)
        reduction = nmod_poly(coeffs,prime)
        assert reduction.gcd(reduction.derivative()).degree() == 0
        factors = reduction.factor()[1]
        parts = sorted(h.degree() for h,e in factors)
        assert all(e == 1 for h,e in factors) and parts == witness['parts']
        group.update(parts)
        if witness['cube'] is not None:
            hdegree, constant = witness['cube']
            assert prime % 3 == 1
            assert any(h.degree() == hdegree and int(h[0]) == constant for h,e in factors)
            norm = (-1)**hdegree * constant % prime
            assert norm and pow(norm, (prime-1)//3, prime) != 1
            noncube = True
    assert group.complete() and noncube
    modulus = lcm(p-1,*removed)
    prime = row['split']
    assert isprime(prime) and prime % modulus == 1
    disc = int(nmod_poly(coeffs,prime).discriminant())
    assert disc == row['disc'] and pow(disc,(prime-1)//2,prime) == prime-1


if __name__ == '__main__':
    mode, q, bound, path = sys.argv[1:5]
    assert mode == 'verify'
    q, bound = int(q), int(bound)
    rows = json.loads(Path(path).read_text())
    assert [r['p'] for r in rows] == list(primerange(q+1,bound+1))
    for row in rows:
        verify(row,q)
        print('verified necklace q,p =',q,row['p'],flush=True)
