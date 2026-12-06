"""Replay and search finite Galois-group certificates for reduced Mirimanoff and even Nanninga polynomials.

Python 3.10 or later, with python-flint 0.9+. Run without Python's -O option.
python verify_mirimanoff.py verify certificates.json [--prime-bound N] [--all-bound N]
python verify_mirimanoff.py search MINIMUM MAXIMUM [--primes-only] [--witness-bound N]
"""
import argparse
import json
import sys
from functools import lru_cache
from math import comb, gcd, isqrt
from flint import nmod_poly


@lru_cache(maxsize=16)
def primes(bound):
    sieve = bytearray([1]) * (bound + 1)
    sieve[:2] = bytes(2)
    for prime in range(2, isqrt(bound) + 1):
        if sieve[prime]:
            sieve[prime * prime :: prime] = bytes((bound - prime * prime) // prime + 1)
    return [i for i in range(2, bound + 1) if sieve[i]]


def quotient(n):
    # Work with primitive integer coefficients; divide by the leading coefficient to recover the monic H.
    if n < 6 or n == 7:
        raise ValueError(f"No positive-degree reduced polynomial at n={n}")
    m = (n - 3 * (n % 2)) // 6
    b = (n - 3 * (n % 2)) // 2 - 3 * m
    coefficients = []
    for i in range(m, -1, -1):
        s = 2 * i + n % 2
        a = (n - 3 * s) // 2
        coefficient, remainder = divmod(n * comb(a + s, s), a + s)
        assert remainder == 0
        coefficients.append(coefficient)
    content = gcd(*coefficients)
    h = [value // content for value in coefficients]
    critical_value = sum(a * 27**i * 4**(m-i) for i, a in enumerate(h))
    if n % 2:
        assert critical_value * n * 3**b == h[-1] * (2**(n-1) - 1)
    else:
        assert critical_value * 3**b == h[-1] * (2**(n-1) + 1)
    return h, critical_value


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return exponent


def simple_reduction(coefficients, q):
    if q < 5 or coefficients[-1] % q == 0:
        return None
    h = nmod_poly(coefficients, q)
    return h if h.gcd(h.derivative()).degree() == 0 else None


def degrees(factors):
    return sorted(g.degree() for g, multiplicity in factors)


def only_one_negative_linear_factor(factors, q):
    if any(g.degree() % 2 == 0 for g, _ in factors):
        return False
    value = 27 * pow(4, -1, q) % q
    negative_degrees = []
    for g, _ in factors:
        degree = g.degree()
        norm = pow(-4, degree, q) * int(g(value)) % q
        if pow(norm, (q - 1) // 2, q) == q - 1:
            negative_degrees.append(degree)
    return negative_degrees == [1]


def three_cycle_at(j, q):
    cubic = nmod_poly([1, 3, 3 - j, 1], q)
    return degrees(cubic.factor()[1]) == [3]


def required_roles(m):
    roles = {'irreducible_quotient', 'fiber_three_cycle'}
    if m > 2:
        roles.update({'point_stabilizer', 'quotient_swap'})
    return roles


def find_witnesses(n, bound):
    h, critical_value = quotient(n)
    m = len(h) - 1
    result = {'n': n}
    for q in primes(bound):
        if q < 5 or h[0] % q == 0 or critical_value % q or valuation(critical_value, q) % 2 == 0:
            continue
        if simple_reduction(h, q) is not None:
            result['isolated_inertia'] = q
            break
    for q in primes(bound):
        f = simple_reduction(h, q)
        if f is None:
            continue
        factors = f.factor()[1]
        ds = degrees(factors)
        if ds == [m]:
            result.setdefault('irreducible_quotient', q)
        if m > 2 and ds == [1, m - 1]:
            result.setdefault('point_stabilizer', q)
        if m > 2 and [d for d in ds if d % 2 == 0] == [2]:
            result.setdefault('quotient_swap', q)
        if h[0] % q and critical_value % q:
            if 'isolated_inertia' not in result and 'isolated_frobenius' not in result and only_one_negative_linear_factor(factors, q):
                result['isolated_frobenius'] = q
            if 'fiber_three_cycle' not in result:
                for g, _ in factors:
                    if g.degree() == 1:
                        j = -int(g[0]) % q
                        if three_cycle_at(j, q):
                            result['fiber_three_cycle'] = [q, j]
                            break
        if required_roles(m) <= result.keys() and ('isolated_inertia' in result or 'isolated_frobenius' in result):
            break
    return result


def verify(record):
    n = record['n'] if 'n' in record else record['p']
    h, critical_value = quotient(n)
    m = len(h) - 1

    def reduction(q):
        assert q >= 5 and q in primes(q)
        f = simple_reduction(h, q)
        assert f is not None
        return f

    for role in sorted(required_roles(m) - {'fiber_three_cycle'}):
        q = record[role]
        ds = degrees(reduction(q).factor()[1])
        if role == 'irreducible_quotient':
            assert ds == [m]
        elif role == 'point_stabilizer':
            assert ds == [1, m - 1]
        elif role == 'quotient_swap':
            assert [d for d in ds if d % 2 == 0] == [2]
    if 'isolated_inertia' in record:
        q = record['isolated_inertia']
        reduction(q)
        assert h[0] % q and valuation(critical_value, q) % 2
    else:
        q = record['isolated_frobenius']
        factors = reduction(q).factor()[1]
        assert h[0] % q and critical_value % q and only_one_negative_linear_factor(factors, q)
    q, j = record['fiber_three_cycle']
    assert h[0] % q and critical_value % q
    assert int(reduction(q)(j)) == 0 and three_cycle_at(j, q)


def main():
    if not __debug__:
        raise RuntimeError("Exactly checking certificates requires Python without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    verify_parser = sub.add_parser('verify')
    verify_parser.add_argument('file')
    verify_parser.add_argument('--prime-bound', type=int, default=0)
    verify_parser.add_argument('--all-bound', type=int, default=0)
    search_parser = sub.add_parser('search')
    search_parser.add_argument('minimum', type=int)
    search_parser.add_argument('maximum', type=int)
    search_parser.add_argument('--primes-only', action='store_true')
    search_parser.add_argument('--witness-bound', type=int, default=25000)
    args = parser.parse_args()
    if args.action == 'verify':
        with open(args.file) as source:
            data = json.load(source)
        for record in data:
            verify(record)
        indices = {record.get('n', record.get('p')) for record in data}
        assert len(indices) == len(data)
        assert set(primes(args.prime_bound)) - {2, 3, 5, 7} <= indices
        assert set(range(6, args.all_bound + 1)) - {7} <= indices
        print(f"Verified {len(data)} certificates, including every required index.")
        return
    records = []
    indices = primes(args.maximum) if args.primes_only else range(args.minimum, args.maximum + 1)
    for n in indices:
        if n < max(6, args.minimum) or n == 7:
            continue
        record = find_witnesses(n, args.witness_bound)
        try:
            verify(record)
        except (AssertionError, KeyError) as error:
            print('INCOMPLETE', n, repr(error), record, file=sys.stderr, flush=True)
        else:
            records.append(record)
            print('verified', n, file=sys.stderr, flush=True)
    print(json.dumps(records, indent=1))


if __name__ == '__main__':
    main()
