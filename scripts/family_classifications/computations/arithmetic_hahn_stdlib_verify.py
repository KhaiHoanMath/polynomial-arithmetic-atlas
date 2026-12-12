#!/usr/bin/env python3
"""Replay the complete finite Hahn group proof using only Python's stdlib.

No CAS, group-package or probable-prime oracle is used.  The executable checks
every pair 0 <= r <= 13, n >= 2, n+(n%2)+2*r+1 < 2**20; it independently
recomputes the selected prime cycles and compares the recorded SHA-256 witness
streams.  Every leftover case is matched to, and proved by, a full finite-field
factorization certificate.  The group-theoretic deductions and the infinite
range are proved in the companion mathematical notes.

Usage: python3 arithmetic_hahn_stdlib_verify.py
       python3 arithmetic_hahn_stdlib_verify.py --certificates-only
"""

from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import argparse
import json
import time

ROOT = Path(__file__).resolve().parent
BOUND = 1 << 20
SHAPES = 14


def prime_sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p + 1)
    return flags


def degree_after_trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def poly_remainder(a, divisor, p):
    a = degree_after_trim([v % p for v in a])
    divisor = degree_after_trim([v % p for v in divisor])
    assert divisor != [0]
    leading_inverse = pow(divisor[-1], -1, p)
    while len(a) >= len(divisor) and a != [0]:
        offset = len(a) - len(divisor)
        multiplier = a[-1] * leading_inverse % p
        for j, value in enumerate(divisor):
            a[j+offset] = (a[j+offset] - multiplier*value) % p
        a = degree_after_trim(a)
    return a


def poly_product(a, b, p):
    result = [0] * (len(a)+len(b)-1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            result[i+j] = (result[i+j] + ai*bj) % p
    return degree_after_trim(result)


def poly_power(a, exponent, modulus, p):
    result = [1]
    while exponent:
        if exponent & 1:
            result = poly_remainder(poly_product(result, a, p), modulus, p)
        exponent >>= 1
        if exponent:
            a = poly_remainder(poly_product(a, a, p), modulus, p)
    return result


def poly_gcd(a, b, p):
    a = degree_after_trim(a)
    b = degree_after_trim(b)
    while b != [0]:
        a, b = b, poly_remainder(a, b, p)
    inverse = pow(a[-1], -1, p)
    return [(coefficient*inverse) % p for coefficient in a]


def minus_x(a, p):
    result = list(a) + [0] * max(0, 2-len(a))
    result[1] = (result[1]-1) % p
    return degree_after_trim(result)


def proved_irreducible(f, p):
    """Frobenius criterion, using all possible proper factor degrees."""
    degree = len(f)-1
    assert degree >= 1 and f[-1] == 1
    if degree == 1:
        return True
    x_power = [0, 1]
    for j in range(1, degree+1):
        x_power = poly_power(x_power, p, f, p)
        if j <= degree//2:
            if poly_gcd(f, minus_x(x_power, p), p) != [1]:
                return False
    return minus_x(x_power, p) == [0]


def folded_hahn(n, r, cutoff):
    previous = [Fraction(1)]
    current = [Fraction(0), Fraction(1)]
    for j in range(1, n):
        beta = Fraction(j*(j+2*r)*(cutoff-j+1)*(cutoff+j+2*r+1),
                        4*(2*j+2*r-1)*(2*j+2*r+1))
        following = [Fraction(0)] + current
        for index, coefficient in enumerate(previous):
            following[index] -= beta*coefficient
        previous, current = current, following
    assert all(not current[j] for j in range(1-n%2, len(current), 2))
    folded = current[n%2::2]
    assert len(folded) == n//2+1 and folded[-1] == 1
    return folded


def verify_certificates(cases):
    keys = set()
    witnesses = 0
    for case in cases:
        r, n, m = case['r'], case['n'], case['m']
        key = (r, n)
        assert key not in keys and 0 <= r < SHAPES and n >= 2
        keys.add(key)
        assert m == n//2 and m >= 3
        types = set()
        for witness in case['witnesses']:
            p, cutoff = witness['p'], witness['N']
            assert p >= 2 and all(p % q for q in range(2, isqrt(p)+1))
            assert cutoff == n
            rational = folded_hahn(n, r, cutoff)
            assert all(value.denominator % p for value in rational)
            expected = [(value.numerator * pow(value.denominator, -1, p)) % p
                        for value in rational]
            assert witness['coefficients'] == expected
            product = [1]
            for factor in witness['factors']:
                assert len(factor) >= 2 and factor[-1] == 1
                assert all(0 <= coefficient < p for coefficient in factor)
                assert proved_irreducible(factor, p), (key, p, factor)
                product = poly_product(product, factor, p)
            assert product == expected, (key, p, 'product')
            derivative = [(i*expected[i]) % p for i in range(1, len(expected))]
            assert poly_gcd(expected, derivative, p) == [1], (key, p, 'squarefree')
            cycle_type = tuple(sorted(len(factor)-1 for factor in witness['factors']))
            assert list(cycle_type) == witness['cycle_type']
            assert sum(cycle_type) == m
            types.add(cycle_type)
            witnesses += 1
        assert tuple(sorted([m-1, 1])) in types
        assert tuple([1]*(m-2)+[2]) in types
        assert all(m-1 > block and (m-1) % block
                   for block in range(2, m) if m % block == 0)
    assert len(keys) == 54 and witnesses == 95
    return keys, witnesses


def supported_lengths(n, r, primes):
    m = n//2
    result = []
    for length in range(2, m+1):
        p = 2*n+2*r+1-2*length
        if n+2*r < p <= 2*n+2*r and primes[p]:
            assert p > 2 and (2*n+2*r+1-p)//2 == length
            result.append(length)
    return result


def group_forced(m, lengths):
    if m <= 2:
        return True
    block_sizes = [block for block in range(2, m) if m % block == 0]
    primitive = all(any(length > block and length % block for length in lengths)
                    for block in block_sizes)
    # Primitive + transposition, or Jones + an odd permutation.
    alternating = 2 in lengths or any(2 <= length <= m-3 for length in lengths)
    odd = any(length % 2 == 0 for length in lengths)
    if primitive and alternating and odd:
        return True
    return m == 4 and 3 in lengths and 4 in lengths


def verify_bridge(recorded, certificate_keys):
    assert len(recorded) == SHAPES
    primes = prime_sieve(2*BOUND+2*SHAPES)
    covered = successes = easy_count = residual_count = 0
    all_residual = set()
    shape_reports = []
    for r, record in enumerate(recorded):
        assert record['shape'] == r and record['bound'] == BOUND
        last_n = BOUND-2*r-2
        assert record['last_degree'] == last_n
        digest = sha256()
        shape_successes = max_k = 0
        failed = []
        for n in range(2, last_n+1):
            covered += 1
            m, epsilon = divmod(n, 2)
            P = n+epsilon+2*r+1
            assert P < BOUND
            first_coprime = first_odd_cycle = None
            # For integer k, 2*k < m is equivalent to k < (m+1)//2.
            for k in range(3, (m+1)//2):
                if not primes[P+2*k]:
                    continue
                if first_coprime is None and gcd(k, m) == 1:
                    first_coprime = k
                if first_odd_cycle is None and (m-k) % 2 == 0:
                    first_odd_cycle = k
                if first_coprime is not None and first_odd_cycle is not None:
                    break
            if first_coprime is None or first_odd_cycle is None:
                failed.append(n)
                continue
            for k in (first_coprime, first_odd_cycle):
                p = P+2*k
                assert primes[p] and n+2*r < p <= 2*n+2*r
                assert 3 <= k and 2*k < m
                assert (2*n+2*r+1-p)//2 == m-k
            assert gcd(m, first_coprime) == 1
            assert (m-first_odd_cycle) % 2 == 0
            shape_successes += 1
            max_k = max(max_k, first_coprime, first_odd_cycle)
            digest.update(f'{r}:{n}:{first_coprime},{first_odd_cycle}\n'.encode('ascii'))
        assert shape_successes == record['large_finite_successes']
        assert max_k == record['max_selected_k']
        assert digest.hexdigest() == record['witness_sha256']
        easy = []
        residual = []
        for n in failed:
            m = n//2
            lengths = supported_lengths(n, r, primes)
            entry = {'n': n, 'm': m, 'cycle_lengths': lengths}
            if group_forced(m, lengths):
                easy.append(entry)
            else:
                residual.append(entry)
                all_residual.add((r, n))
        assert easy == record['prime_cycle_exceptions_resolved']
        assert residual == record['remaining_small_cases']
        assert shape_successes+len(easy)+len(residual) == last_n-1
        successes += shape_successes
        easy_count += len(easy)
        residual_count += len(residual)
        shape_report = {'shape': r, 'last_degree': last_n,
                        'prime_bridge_cases': shape_successes,
                        'additional_cycle_cases': len(easy),
                        'factorization_cases': len(residual),
                        'sha256_matches': True}
        shape_reports.append(shape_report)
        print(json.dumps(shape_report), flush=True)
    assert all_residual == certificate_keys
    assert covered == 14*BOUND-224 == 14679840
    assert successes == 14679495 and easy_count == 291 and residual_count == 54
    assert covered == successes+easy_count+residual_count
    return {'all_pairs': covered, 'prime_bridge_cases': successes,
            'additional_cycle_cases': easy_count, 'factorization_cases': residual_count,
            'no_missing_or_extra_certificates': True, 'shapes': shape_reports}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificates-only', action='store_true')
    args = parser.parse_args()
    started = time.monotonic()
    certificate_path = ROOT/'hahn_small_group_certificates.json'
    bridge_path = ROOT/'hahn_prime_bridge_results.json'
    cases = json.loads(certificate_path.read_text())
    keys, count = verify_certificates(cases)
    output = {'standard_library_only': True, 'finite_field_witnesses': count,
              'factorization_cases': len(keys), 'all_verified': True,
              'certificate_sha256': sha256(certificate_path.read_bytes()).hexdigest()}
    if not args.certificates_only:
        output.update(verify_bridge(json.loads(bridge_path.read_text()), keys))
    output['elapsed_seconds'] = round(time.monotonic()-started, 3)
    destination = ROOT/'arithmetic_hahn_stdlib_verification.json'
    destination.write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({key: value for key, value in output.items() if key != 'shapes'}), flush=True)


if __name__ == '__main__':
    main()
