#!/usr/bin/env python3
"""Replay every finite reciprocal-factor exclusion in the 2pq theorem.

The written proof reduces the infinite range to these 4,554 prime pairs.
C0=lcm(X^(p-1)-1,X^(q-1)-1,Phi_6) is a proved divisor of F=P_(2pq)/X.
A modular gcd of F and its reversal of degree deg(C0) proves that their
rational gcd is exactly C0. Leading and constant coefficients are units,
so reduction does not drop either degree. This script does not infer an
infinite theorem from experimental sampling.
"""
from __future__ import annotations
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path
from time import monotonic
from flint import nmod_poly
from common import core_coefficients, is_prime, known_cyclotomic_degree, primes_up_to

HERE = Path(__file__).resolve().parent


def verify(row: list[int]) -> tuple[int,int]:
    p,q,ell = row
    assert is_prime(ell), ('nonprime modulus', row)
    f = nmod_poly(core_coefficients(p,q), ell)
    assert f.degree() == 2*p*q-1 and int(f[0]) == ell-1
    actual = f.gcd(f.reverse()).degree()
    expected = known_cyclotomic_degree(p,q)
    assert actual == expected, ('reciprocal gcd degree', row, actual, expected)
    return p,q


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=2)
    args = parser.parse_args()
    document = json.loads((HERE/'certificates/reciprocal.json').read_text())
    assert document['columns'] == ['p','q','witness_prime']
    rows = document['rows']
    primes = primes_up_to(64*61)
    expected = {(p,q) for q in primes if 5 <= q < 67
                for p in primes if q < p <= 64*q}
    assert len(rows) == len(expected) == 4554
    assert {(p,q) for p,q,_ in rows} == expected
    start = monotonic()
    completed = set()
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(verify,row) for row in rows]
        for future in as_completed(futures):
            completed.add(future.result())
            if len(completed) % 500 == 0:
                print(f'Reciprocal certificates: {len(completed)}/4554', flush=True)
    assert completed == expected
    print(json.dumps({'verified_reciprocal_pairs': len(completed),
                      'seconds': round(monotonic()-start,3)}), flush=True)


if __name__ == '__main__':
    main()
