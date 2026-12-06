"""Validate the Frobenius and residue-noncube certificates for the necklace residual."""
import json
import sys
from pathlib import Path

from flint import fmpz_poly, nmod_poly
from sympy import isprime, primerange

from modular_group import SymmetricCertificate


def residual(p):
    assert isprime(p) and p >= 5
    x = fmpz_poly([0, 1])
    def P(z):
        return z**6-z**3-z**2+z
    f, remainder = divmod(P(x**p)-P(x), x**p-x)
    assert not remainder
    if p % 6 == 5:
        f, remainder = divmod(f, x**2-x+1)
        assert not remainder
    assert f[0] == 1 and f.degree() == 5*p-(2 if p%6==5 else 0)
    return f


def verify_record(row):
    p = row['p']
    f = residual(p)
    degree = f.degree()
    assert degree == row['d']
    coefficients = list(map(int, f.coeffs()))
    group = SymmetricCertificate(degree)
    noncube = False
    for record in row['witnesses']:
        ell = record['ell']
        assert isprime(ell)
        reduction = nmod_poly(coefficients, ell)
        assert reduction.gcd(reduction.derivative()).degree() == 0
        factors = reduction.factor()[1]
        parts = sorted(h.degree() for h, exponent in factors)
        assert all(exponent == 1 for _, exponent in factors) and parts == record['parts']
        group.update(parts)
        if record['cube'] is not None:
            factor_degree, constant = record['cube']
            assert ell % 3 == 1
            assert any(h.degree() == factor_degree and int(h[0]) == constant for h, _ in factors)
            norm = (-1)**factor_degree * constant % ell
            assert norm and pow(norm, (ell-1)//3, ell) != 1
            noncube = True
    assert group.complete() and noncube


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('necklace6.json')
    rows = json.loads(path.read_text())
    assert [r['p'] for r in rows] == list(primerange(5, 769))
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 768
    for row in rows:
        if row['p'] <= limit:
            verify_record(row)
            print('verified necklace p =', row['p'], flush=True)
