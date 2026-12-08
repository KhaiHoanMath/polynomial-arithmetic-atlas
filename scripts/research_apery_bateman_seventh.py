#!/usr/bin/env python3
"""Exact certificates for the Apéry binary factor-degree theorems.

Standard library only. The infinite conclusions follow from the uniform
coefficient-continuity and Newton-polygon argument in the accompanying note.
No factorization or Galois-group routine is used.
"""

from fractions import Fraction
from math import comb, factorial, prod
from pathlib import Path
import hashlib
import json


def v2(value):
    if not value:
        return 10**9
    if isinstance(value, int):
        a = abs(value)
        return (a & -a).bit_length()-1
    value = Fraction(value)
    a, b = abs(value.numerator), value.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def falling(n, k):
    return prod(n-j for j in range(k))


def coefficient(n, i):
    """Cancelled formula, valid also when i exceeds n."""
    h, g = (i+1)//2, i//2
    ratio = Fraction(falling(n, i) * falling(n-h, g),
                     factorial(i) * prod(2*n-2*j-1 for j in range(g)))
    return ratio * ratio / 2**(2*h)


def trim(a):
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def monic_division(a, phi):
    degree = len(phi)-1
    r = a[:]
    q = [Fraction(0)] * max(1, len(a)-degree)
    for j in range(len(a)-1, degree-1, -1):
        q[j-degree] = r[j]
        if r[j]:
            value = r[j]
            for i, c in enumerate(phi):
                r[j-degree+i] -= value*c
    assert not any(r[degree:])
    return trim(q), trim(r[:degree])


def expansion(a, phi):
    out = []
    while len(a) >= len(phi):
        a, r = monic_division(a, phi)
        out.append(r)
    out.append(a)
    return out


def weight4(a):
    return min((4*v2(c)+i for i, c in enumerate(a) if c), default=10**9)


def certificate_class(n):
    if n % 64 == 8:
        return [2, 4, 4, 0, 1], (15, 5, -8), Fraction(23, 8)
    if n % 64 == 24:
        return [6, 4, 0, 0, 1], (13, 4, -8), Fraction(21, 8)
    if n % 64 == 56:
        return [6, 4, 4, 0, 1], (13, 4, -8), Fraction(21, 8)
    if n % 128 == 104:
        return [2, 4, 0, 0, 1], (17, 5, -8), Fraction(25, 8)
    return None


def prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n**0.5)+1))


def factorial_valuation(n, p):
    result = 0
    while n:
        n //= p
        result += n
    return result


def apery_coefficient_valuation(n, j, p):
    # A_n coefficient = ((n+j)! / ((n-j)! (j!)^2))^2.
    return 2*(factorial_valuation(n+j, p)-factorial_valuation(n-j, p)
              -2*factorial_valuation(j, p))


def main():
    counts = {}
    ws = [min(v2(8-j), 4) for j in range(48)]
    bounds = []
    for i in range(48):
        h = (i+1)//2
        b = 2*sum(ws[:i])+2*sum(ws[h:i])-2*h-2*v2(factorial(i))
        bounds.append(4*b+i)
        assert bounds[-1] >= 0
    assert [min(bounds[a:a+8]) for a in range(0,48,8)] == [0,0,12,8,16,16]
    counts['uniform coefficient precision bounds'] = 48

    identities = 0
    divisions = 0
    for n in range(8, 256, 16):
        a = [coefficient(n, i) for i in range(48)]
        c = comb(2*n, n)**2
        for i, value in enumerate(a):
            direct = Fraction(comb(n, n-i)**2*comb(2*n-i, n-i)**2, c) if i <= n else 0
            assert value == direct
            identities += 1
        if n % 128 == 40:
            assert certificate_class(n) is None
            continue
        phi, expected, slope = certificate_class(n)
        assert phi[-1] == 1 and v2(phi[0]) == 1
        assert all(not c or 4*v2(c)+i > 4 for i,c in enumerate(phi[1:-1],1))
        h = expansion(a, phi)
        weights = [weight4(row) for row in h]
        assert tuple(weights[:3]) == expected, (n, weights[:3], expected)
        assert all(w+4*j >= 0 for j,w in enumerate(weights))
        assert Fraction(weights[0]-weights[2],8) == slope
        assert slope > 1 and slope.denominator == 8
        assert Fraction(weights[1],4)+slope > Fraction(weights[0],4)
        assert all(Fraction(weights[j],4)+j*slope > Fraction(weights[0],4)
                   for j in range(3,len(weights)))
        divisions += 1
    assert divisions == 14
    counts['cancelled coefficient identities'] = identities
    counts['quartic division certificates'] = divisions

    continuity = 0
    for n0 in range(8,256,16):
        for t in (1, 2, 5):
            n = n0+256*t
            for i in range(48):
                error = coefficient(n,i)-coefficient(n0,i)
                assert 4*v2(error)+i >= 20
                continuity += 1
    counts['direct continuity checks'] = continuity

    local_checks = 0
    for n in range(8,1025,16):
        if n % 128 == 40:
            continue
        phi, expected, slope = certificate_class(n)
        weights = [weight4(row) for row in expansion([coefficient(n,i) for i in range(48)],phi)]
        assert tuple(weights[:3]) == expected
        assert slope.denominator == 8
        local_checks += 1
    counts['further local certificates'] = local_checks

    # The p-adic slope criterion leaves horizontal degree a in [0,m]
    # and zero, one or two large pieces of degree D. Check the modular
    # argument for all three even offsets, not just selected primes.
    degree_exclusions = 0
    for m in (2,4,6):
        for n in range(8,513,16):
            if n <= m or n % 128 == 40:
                continue
            d = (n-m)//2
            possible = {a+k*d for a in range(m+1) for k in range(3)}-{0,n}
            assert all(x % 8 for x in possible)
            degree_exclusions += len(possible)
    counts['prime-offset degree exclusions'] = degree_exclusions

    prime_offsets = 0
    valuations = 0
    for m in (4,6):
        for p in range(2*m+2,1025):
            if not prime(p):
                continue
            n = p-m-1
            if n % 16 != 8 or n % 128 == 40:
                continue
            for j in range(n+1):
                assert apery_coefficient_valuation(n,j,p) == (0 if j <= m else 2)
                valuations += 1
            prime_offsets += 1
    counts['prime-offset polygon instances'] = prime_offsets
    counts['exact coefficient valuations'] = valuations

    residues = 0
    for p in range(9,128,16):
        for r in range(8):
            n = (p-1)*pow(p,r,128) % 128
            assert n == (p-1+64*r) % 128
            admissible = n != 40
            target = (p % 64 == 9 or p % 32 == 25
                      or (p == 41 and r % 2 == 1)
                      or (p == 105 and r % 2 == 0))
            assert admissible == target
            residues += 1
    counts['predecessor residue checks'] = residues
    for label, count in counts.items():
        print(f'{label}: {count}')
    print('All Apéry width-eight certificates passed.')




def scaled_coefficients_mod(n, q):
    """2^(2 s_2(n)) R_n modulo 2^(2 s_2(n)+5), by coefficient ratios."""
    bits = n.bit_count()
    modulus = 1 << (2*bits+5)
    result = [1 << (2*bits)]
    value, unit = 0, 1
    for i in range(1, min(n, 6*q-1)+1):
        a, b, c = n-i+1, i, 2*n-i+1
        av, bv, cv = v2(a), v2(b), v2(c)
        value += 2*av-bv-cv
        unit = unit * pow(a >> av, 2, modulus) * pow((b >> bv)*(c >> cv), -1, modulus) % modulus
        shift = 2*bits+2*value
        assert shift >= 0
        result.append((unit*unit << shift) % modulus)
    return result, modulus, bits


def independent_coefficients_mod(n, q, modulus, bits):
    """Independent reconstruction from the odd units of four factorials."""
    units = [1]
    for j in range(1, 2*n+1):
        units.append(units[-1] * (j >> v2(j)) % modulus)
    result = []
    factorial_v = lambda j: j-j.bit_count()
    common_unit = units[n]**2 * pow(units[2*n], -1, modulus) % modulus
    common_v = 2*factorial_v(n)-factorial_v(2*n)
    for i in range(min(n+1, 6*q)):
        denominator = units[i]*units[n-i]**2
        unit = units[2*n-i]*common_unit*pow(denominator, -1, modulus) % modulus
        value = factorial_v(2*n-i)-factorial_v(i)-2*factorial_v(n-i)+common_v
        shift = 2*bits+2*value
        assert shift >= 0
        result.append((unit*unit << shift) % modulus)
    return result


def modular_division(a, phi, modulus):
    degree = len(phi)-1
    r = a[:]
    quotient = [0] * max(1, len(a)-degree)
    support = [(i,c) for i,c in enumerate(phi[:-1]) if c]
    for j in range(len(a)-1, degree-1, -1):
        value = r[j]
        quotient[j-degree] = value
        if value:
            for i,c in support:
                r[j-degree+i] = (r[j-degree+i]-value*c) % modulus
    return trim(quotient), trim(r[:degree])


def modular_weights(a, phi, modulus, bits):
    degree = len(phi)-1
    weights = []
    def weight(row):
        return min((degree*v2(c)+i-2*bits*degree for i,c in enumerate(row) if c), default=10**9)
    while len(a) > degree:
        a, remainder = modular_division(a, phi, modulus)
        weights.append(weight(remainder))
    weights.append(weight(a))
    return weights


def reconstruct_center(coefficients, degree, modulus, bits):
    """Reproduce the finite recurrence (AB6), including its stop test."""
    phi = [2]+[0]*(degree-1)+[1]
    for steps in range(1, 22):
        weights = modular_weights(coefficients, phi, modulus, bits)
        assert weights[2] == -2*degree
        # Weight-five precision makes these two entries exact. A
        # possible high-valuation error in the linear entry still lies
        # strictly above the balance used in the next assertion.
        assert 0 <= weights[0] < 5*degree
        balance = Fraction(weights[0]-weights[2], 2)
        assert weights[1]+balance > weights[0]
        assert balance > degree
        if balance.denominator == 2:
            return phi, weights, steps
        assert balance.denominator == 1
        u, v = divmod(balance.numerator, degree)
        phi[v] += 1 << u
    raise AssertionError('The stated 21-step recurrence bound failed')


def higher_blocks():
    path = Path(__file__).resolve().parents[1] / 'content/named-updates/2026-12-08-seventh/apery-bateman-binary-certificates.json'
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '4e9ef2c3d46b76600f9fb6c7959662167205532307fb46ea8a594fe888615ed9'
    ledger = json.loads(raw)
    expected_pairs = {(2**e, a) for e in range(3,13) for a in range(1,32,2) if a % 16 != 5}
    assert {(row['q'],row['a']) for row in ledger} == expected_pairs
    assert len(ledger) == len(expected_pairs) == 140
    precision_bounds = 0
    for e in range(3,13):
        q, degree = 2**e, 2**(e-1)
        sums = [0]
        for i in range(6*q):
            sums.append(sums[-1]+min(v2(q-i),e+1))
        weights = []
        for i in range(6*q):
            h = (i+1)//2
            b = 4*sums[i]-2*sums[h]-2*h-2*(i-i.bit_count())
            weights.append(degree*b+i)
            assert weights[-1] >= 0
            precision_bounds += 1
        assert [min(weights[a:a+q]) for a in range(0,6*q,q)] == [0,0,3*degree,2*degree,4*degree,4*degree]
    coefficient_checks = recurrence_steps = 0
    maximum_steps = 0
    for row in ledger:
        q, a = row['q'], row['a']
        n, degree = a*q, q//2
        phi = [0]*(degree+1)
        assert len({i for i,c in row['phi']}) == len(row['phi'])
        for i,c in row['phi']:
            assert 0 <= i <= degree and isinstance(c,int)
            phi[i] = c
        assert phi[-1] == 1 and v2(phi[0]) == 1
        assert all(not c or degree*v2(c)+i > degree for i,c in enumerate(phi[1:-1],1))
        coefficients, modulus, bits = scaled_coefficients_mod(n,q)
        independent = independent_coefficients_mod(n,q,modulus,bits)
        assert coefficients == independent
        coefficient_checks += len(coefficients)
        reconstructed, weights, steps = reconstruct_center(coefficients,degree,modulus,bits)
        assert reconstructed == phi
        assert steps == row['steps']
        recurrence_steps += steps
        maximum_steps = max(maximum_steps, steps)
        if a % 8 == 1:
            expected = [9*degree//2-3,5*degree//4,-2*degree]
            slope = Fraction(13,4)-Fraction(3,q)
        elif a % 4 == 3:
            expected = [4*degree-3,degree,-2*degree]
            slope = 3-Fraction(3,q)
        else:
            assert a % 16 == 13
            expected = [9*degree//2-1,5*degree//4,-2*degree]
            slope = Fraction(13,4)-Fraction(1,q)
        assert row['weights'] == expected == weights[:3]
        assert all(w+degree*j >= 0 for j,w in enumerate(weights))
        assert Fraction(weights[0]-weights[2],2*degree) == slope
        assert slope.denominator == q
        assert Fraction(weights[1],degree)+slope > Fraction(weights[0],degree)
        assert all(Fraction(weights[j],degree)+j*slope > Fraction(weights[0],degree)
                   for j in range(3,len(weights)))
    print(f'higher-width precision bounds: {precision_bounds}')
    print(f'independent modular coefficient identities: {coefficient_checks}')
    print(f'higher-width division certificates: {len(ledger)}')
    print(f'center recurrence expansion steps: {recurrence_steps}; maximum per center: {maximum_steps}')
    print(f'certificate ledger SHA-256: {hashlib.sha256(raw).hexdigest()}')
    print('All ten binary widths, 8 through 4096, passed.')


if __name__ == '__main__':
    main()
    higher_blocks()
