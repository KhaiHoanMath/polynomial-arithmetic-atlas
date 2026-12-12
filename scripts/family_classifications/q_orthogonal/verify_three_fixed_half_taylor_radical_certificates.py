"""Independent standard-library proof replay for six half-Taylor witnesses."""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd, lcm
import json
from verify_half_band_radical_certificates import (
    prime, pfactors, trim, multiply, irreducible, pgcd
)

H = Path(__file__).resolve().parent
EXPECTED = {(-1, 2, 4, 3), (-1, 2, 5, 2), (-1, 2, 6, 2),
            (-1, 2, 7, 2), (-1, 2, 7, 3), (3, 2, 5, 2)}

def coefficients(a, b, n):
    c = [Q(1)]
    for k in range(n):
        c.append(c[-1] * Q(a + b*k, b*(k+1)))
    return [v/c[-1] for v in c]

J = json.loads((H/'three_fixed_half_taylor_radical_certificates.json').read_text())
assert set(map(tuple, J['frobenius_needed'])) == EXPECTED
checked = set()
factor_count = 0
for z in J['frobenius_certificates']:
    a, b, n, p, q = (z[k] for k in ('a','b','n','p','q'))
    key = a, b, n, p
    assert key in EXPECTED and key not in checked
    checked.add(key)
    assert prime(p) and prime(q) and q > 2 and (q-1) % p == 0
    c = coefficients(a, b, n)
    assert all(v.denominator % q for v in c)
    cc = [v.numerator * pow(v.denominator, -1, q) % q for v in c]
    assert cc[0]
    D = lcm(*(r['degree'] for r in z['factors']))
    assert D == z['frobenius_power']
    prod, symbols = [1], []
    for r in z['factors']:
        f, degree = r['factor_ascending'], r['degree']
        assert len(f)-1 == degree and f[-1] == 1 and f[0]
        assert irreducible(f, q)
        prod = multiply(prod, f, q)
        norm = (-1)**degree * f[0] % q
        symbol = pow(norm, (q-1)//p * (D//degree), q)
        assert norm == r['root_norm'] and symbol == r['symbol']
        assert pow(symbol, p, q) == 1
        symbols.append(symbol)
        factor_count += 1
    assert prod == cc and len(set(symbols)) > 1
    derivative = trim([i*prod[i] % q for i in range(1, len(prod))])
    assert pgcd(prod, derivative, q) == [1]
assert checked == EXPECTED
R = {'status': 'passed', 'prime_obstructions': len(checked),
     'factor_records': factor_count,
     'maximum_prime': max(z['q'] for z in J['frobenius_certificates']),
     'uses_factorization_or_galois_routine': False}
(H/'three_fixed_half_taylor_radical_verification.json').write_text(
    json.dumps(R, indent=2)+'\n')
print(json.dumps(R, indent=2))
