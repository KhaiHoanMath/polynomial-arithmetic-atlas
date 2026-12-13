"""Exact proof inputs for X^(16p) +/- 16X + 1, and rough odd cofactors.

All arithmetic is exact.  FLINT is used only for finite-field polynomial
arithmetic; this verifier does not call a factorization or Galois-group
routine.  The unbounded local/global argument is in the companion article.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json

from flint import nmod_poly


def is_prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def coefficient_tree():
    endpoints = []
    for v in range(-5, 6):
        for u in range(-12, 13):
            if (u*u - 2*v*v == 1 and 2*u*u + 4*v*v <= 258
                    and u > 1 and v > 0):
                endpoints.append((u, v))
    assert endpoints == [(3, 2)]
    states, counts = [((), 224)], []
    last = ((0,-2),(4,2),(0,2),(0,3),(0,1),(4,0),
            (4,-1),(-1,-1),(-2,1),(-1,1),(-2,-1),(0,0))
    for j in range(1, 14):
        new = []
        for prefix, budget in states:
            trace = (16 if j == 1 else 0) - sum(
                prefix[i-1][0]*prefix[j-i-1][0]
                - 2*prefix[i-1][1]*prefix[j-i-1][1]
                for i in range(1, j))
            if j == 13:
                assert prefix == last and budget == 0 and trace == -8
            bound = isqrt(budget // 4)
            for v in range(-bound, bound + 1):
                numerator = trace + 8*v
                if numerator % 6:
                    continue
                u = numerator // 6
                cost = 2*u*u + 4*v*v
                if cost <= budget:
                    new.append((prefix + ((u, v),), budget - cost))
        states = new
        counts.append(len(states))
    assert counts == [4,7,16,17,25,38,50,8,4,3,2,1,0]
    assert not states
    return counts


def modular_certificates():
    path = Path(__file__).with_name('prime_cofactor_certificates.json')
    data = json.loads(path.read_text())
    assert data['coefficient'] == 16
    rows = data['certificates']
    targets = [1] + [p for p in range(2, 89) if is_prime(p)]
    assert [row['cofactor'] for row in rows] == targets
    report = []
    for row in rows:
        m, n = row['cofactor'], row['degree']
        q, k = row['reduction_prime'], row['cycle_prime']
        a = row['factor_coefficients']
        assert n == 16*m and is_prime(q) and is_prime(k)
        assert n//2 < k <= n-3 and len(a) == k+1 and a[-1] == 1
        assert all(isinstance(t, int) and 0 <= t < q for t in a)
        f = nmod_poly([1,16] + [0]*(n-2) + [1], q)
        g = nmod_poly(a, q)
        x = nmod_poly([0,1], q)
        assert f.gcd(f.derivative()).degree() == 0
        assert not f % g
        # Rabin: since degree k is prime, only the divisor k of k occurs.
        assert g.gcd(x.pow_mod(q, g) - x).degree() == 0
        assert x.pow_mod(q**k, g) == x
        report.append({key:value for key,value in row.items()
                       if key != 'factor_coefficients'})
    return report


def exact_discriminant_comparison():
    # n >= 16*89 > 1000.  This exact inequality supplies a deliberately
    # generous bound 2^(4+1/n) < 16.016 < 16.032.
    assert 1001**1000 > 2*1000**1000
    assert 16*Fraction(1001,1000) < Fraction(16032,1000)
    assert 16*89 > 1000
    assert all(Fraction(e-1, e) + (e.bit_length()-1) < 4
               for e in [1,2,4,8])
    return {'degree_cutoff':88, 'unconditional_lower_bound':'16.032',
            'upper_bound':'16.016', 'least_allowed_odd_prime':89}


def main():
    result = {'status':'passed',
              'scope':'Every prime p: X^(16p) +/-16X+1; also X^(16m) +/-16X+1 when m is odd and every prime divisor of m is at least 89, including m=1.',
              'coefficient_tree_counts':coefficient_tree(),
              'discriminant_comparison':exact_discriminant_comparison(),
              'prime_cycle_certificates':modular_certificates(),
              'note':'The finite tree and modular certificates are proof inputs. The unbounded field-theoretic proof is in perron_prime_and_rough_cofactors.tex.'}
    out = Path(__file__).with_name('perron_prime_cofactor_checks.json')
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
