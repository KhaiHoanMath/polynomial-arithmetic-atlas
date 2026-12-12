#!/usr/bin/env python3
"""Exact stdlib replay of the four tail identities closing Hahn shape r=3/2.

The complete polynomial identities are checked in Z[n], not inferred from
samples.  A fraction-free Sylvester determinant computes each discriminant.
Only polynomial coefficient arithmetic and integer division are used.
"""

from hashlib import sha256
from pathlib import Path
import json
import time

ROOT = Path(__file__).resolve().parent


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    result = [0] * max(len(a), len(b))
    for i, c in enumerate(a):
        result[i] += c
    for i, c in enumerate(b):
        result[i] += c
    return trim(result)


def scale(a, c):
    return trim([c*x for x in a])


def subtract(a, b):
    return add(a, scale(b, -1))


def multiply(a, b):
    result = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return trim(result)


def exact_quotient(a, b):
    a, b = trim(a), trim(b)
    assert b != [0]
    if a == [0]:
        return [0]
    assert len(a) >= len(b)
    quotient = [0] * (len(a)-len(b)+1)
    while a != [0] and len(a) >= len(b):
        degree = len(a)-len(b)
        coefficient, remainder = divmod(a[-1], b[-1])
        assert remainder == 0, 'nonintegral coefficient in claimed exact division'
        quotient[degree] = coefficient
        for j, value in enumerate(b):
            a[degree+j] -= coefficient*value
        a = trim(a)
    assert a == [0], 'nonzero remainder in claimed polynomial identity'
    return trim(quotient)


def determinant(matrix):
    """Bareiss elimination in Z[n], including exact polynomial divisions."""
    a = [[list(entry) for entry in row] for row in matrix]
    size = len(a)
    previous = [1]
    sign = 1
    for k in range(size-1):
        if a[k][k] == [0]:
            candidate = next((i for i in range(k+1, size) if a[i][k] != [0]), None)
            if candidate is None:
                return [0]
            a[k], a[candidate] = a[candidate], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1, size):
            for j in range(k+1, size):
                numerator = subtract(multiply(pivot, a[i][j]), multiply(a[i][k], a[k][j]))
                a[i][j] = exact_quotient(numerator, previous)
            a[i][k] = [0]
        previous = pivot
    return scale(a[-1][-1], sign)


def discriminant(coefficients):
    degree = len(coefficients)-1
    assert degree >= 2
    derivative = [scale(coefficients[j], j) for j in range(1, degree+1)]
    f = list(reversed(coefficients))
    g = list(reversed(derivative))
    size = 2*degree-1
    matrix = []
    for shift in range(degree-1):
        row = [[0] for _ in range(size)]
        row[shift:shift+len(f)] = f
        matrix.append(row)
    for shift in range(degree):
        row = [[0] for _ in range(size)]
        row[shift:shift+len(g)] = g
        matrix.append(row)
    resultant = determinant(matrix)
    signed = scale(resultant, (-1)**(degree*(degree-1)//2))
    return exact_quotient(signed, coefficients[-1])


def raw_tail(h):
    """Tail numerator P_h and common denominator D_h in Z[n][X].

    beta_j=u_j/v_j is the recurrence coefficient at original index n-h+j.
    D_j=product(v_1,...,v_(j-1)); P_j=D_j*T_j.  Thus
    P_(j+1)=v_j*X*P_j-u_j*v_(j-1)*P_(j-1), with v_0=1.
    """
    previous = [[1]]
    current = [[0], [1]]
    denominator = [1]
    previous_v = [1]
    for j in range(1, h):
        offset = j-h
        u = scale(multiply(multiply([offset, 1], [offset+3, 1]),
                           [j-2*h+3, 2]), -j)
        v = scale(multiply([offset+1, 1], [offset+2, 1]), 16)
        following = [[0]] + [multiply(v, coefficient) for coefficient in current]
        multiplier = multiply(u, previous_v)
        for k, coefficient in enumerate(previous):
            following[k] = subtract(following[k], multiply(multiplier, coefficient))
        previous, current = current, following
        denominator = multiply(denominator, v)
        previous_v = v
    assert all(current[j] == [0] for j in range(1, len(current), 2))
    return current[::2], denominator


def compose_affine(polynomial, constant, slope):
    result = [0]
    for coefficient in reversed(polynomial):
        result = add(multiply(result, [constant, slope]), [coefficient])
    return result


def square_mod_power_two(value, modulus):
    value %= modulus
    if not value:
        return True
    k = modulus.bit_length()-1
    valuation = (value & -value).bit_length()-1
    if valuation % 2:
        return False
    return (value >> valuation) % (1 << min(3, k-valuation)) == 1


def prove_exception_residues():
    checks = []
    for case, modulus, wanted in [(0,8,0), (1,16,1), (2,32,2), (3,16,3)]:
        squares = {x*x % modulus for x in range(modulus)}
        scaled = {c: {c*x % modulus for x in squares} for c in (2,3,6)}
        admitted = []
        for n in range(modulus):
            if n % 4 != case:
                continue
            conditions = [(n+3) % modulus in scaled[3],
                          (n+2) % modulus in scaled[3] and (n+1) % modulus in scaled[2],
                          (n+2) % modulus in squares and (n+1) % modulus in scaled[3],
                          (n+3) % modulus in scaled[6]]
            if conditions[case]:
                admitted.append(n)
        assert admitted == [wanted], (case, admitted)
        checks.append({'case_modulo_four': case, 'forced_modulus': modulus,
                       'forced_residue': wanted})
    return checks


def main():
    started = time.monotonic()
    path = ROOT/'arithmetic_hahn_half_certificates.json'
    records = json.loads(path.read_text())
    assert [record['tail'] for record in records] == [4,6,8,10]
    report = {'standard_library_only': True,
              'identities_verified_coefficientwise_over_Zn': True,
              'certificate_sha256': sha256(path.read_bytes()).hexdigest(),
              'exception_residue_checks': prove_exception_residues(), 'tails': []}
    for record in records:
        h = record['tail']
        t = h//2
        raw_coefficients, raw_denominator = raw_tail(h)
        common = record['folded_common_denominator']
        scaled = record['folded_scaled_coefficients']
        assert common == [2**(3*t), 2**(3*t)]
        assert len(raw_coefficients) == len(scaled) == t+1
        for raw, claimed in zip(raw_coefficients, scaled):
            assert multiply(raw, common) == multiply(claimed, raw_denominator)
        d = record['D_coefficients']
        computed = discriminant(scaled)
        assert computed == scale(d, record['scaled_discriminant_multiplier'])
        # The displayed square multiplier agrees with the common denominator.
        qn, qd = record['square_multiplier_numerator'], record['square_multiplier_denominator']
        common_power = [1]
        for _ in range(2*t-2):
            common_power = multiply(common_power, common)
        assert multiply(common_power, multiply(qn, qn)) == scale(
            multiply(qd, qd), record['scaled_discriminant_multiplier'])
        shifted = compose_affine(d, record['residue'], record['step'])
        modulus = record['modulus']
        target = record['constant_modulus']
        assert shifted[0] % modulus == target
        assert all(coefficient % modulus == 0 for coefficient in shifted[1:])
        assert not square_mod_power_two(target, modulus)
        tail_report = {'tail': h, 'folded_degree': t, 'D_degree': len(d)-1,
                       'recurrence_identity': True, 'discriminant_identity': True,
                       'coefficientwise_constant_congruence': True,
                       'residue': record['residue'], 'step': record['step'],
                       'modulus': modulus, 'nonsquare_constant': target}
        report['tails'].append(tail_report)
        print(json.dumps(tail_report), flush=True)
    report['all_verified'] = True
    report['elapsed_seconds'] = round(time.monotonic()-started, 3)
    (ROOT/'arithmetic_hahn_half_verification.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key:value for key,value in report.items() if key not in ('tails','exception_residue_checks')}), flush=True)


if __name__ == '__main__':
    main()
