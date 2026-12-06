"""Verify the cofactor certificates and local square-class formulas. Requires python-flint."""
from fractions import Fraction
from math import gcd, lcm, prod
from pathlib import Path
import json
from flint import fmpz, fmpz_poly, nmod_poly


def dyadic_unit(n):
    power = 1 << (n.bit_length() - 1)
    return (n * (3, 7, 1, 5)[4 * n // power - 4]) % 8


def odd_unit(n, p):
    """Square-class representative of p^(a*(n-1)) disc(F_n), if nonzero mod p."""
    assert n % 4 == 1 and n % p
    power = 1
    while power * p <= n:
        power *= p
    t = n // power
    if t == 1:
        return n % p
    # The case a=0 leaves the constant term, which the formula below omits.
    assert power > 1
    inverse = lambda i: pow(i, -1, p)
    h = nmod_poly([inverse(i) * t % p for i in range(1, t + 1)], p)
    one = nmod_poly([1], p)
    zero = nmod_poly([], p)
    x_power = nmod_poly([0, 1], p) % h
    x_sum = one
    result_power, result_sum = one, zero
    exponent = n
    while exponent:
        if exponent % 2:
            result_sum = (result_sum + result_power * x_sum) % h
            result_power = result_power * x_power % h
        x_sum = x_sum * (one + x_power) % h
        x_power = x_power * x_power % h
        exponent //= 2
    return n * int(h.resultant(result_sum)) % p


def witness(n):
    if n % 4 != 1:
        return {'published': 'Theorem 1'}
    if n >= 9 and dyadic_unit(n) != 1:
        return {'p': 2, 'unit': dyadic_unit(n)}
    for p in range(3, min(n, 300)):
        if not fmpz(p).is_prime() or n % p == 0:
            continue
        unit = odd_unit(n, p)
        if pow(unit, (p - 1) // 2, p) == p - 1:
            return {'p': p, 'unit': unit}
    raise ValueError(f'No small witness for degree {n}')


def xy(m):
    scale = lcm(*range(1, m + 1))
    coefficients = [scale // m, *(scale // i for i in range(1, m))]
    resultant = int(fmpz_poly([1] * m).resultant(fmpz_poly(coefficients)))
    return Fraction(resultant, scale ** (m - 1)), Fraction(sum(coefficients), scale)


def exact_check(limit=185):
    """Compare directly with the rational discriminant without any approximation."""
    checked_dyadic = checked_odd = 0
    for n in range(9, limit + 1, 4):
        scale = lcm(*range(1, n + 1))
        coefficients = [scale, *(scale // i for i in range(1, n + 1))]
        polynomial = fmpz_poly(coefficients)
        # Res(G_n, L F_n) = L^(n-1) * disc(F_n)/n here.
        resultant = int(fmpz_poly([1] * n).resultant(polynomial))
        d = Fraction(n * resultant, scale ** (n - 1))
        normal = d * (1 << (n.bit_length() - 1)) ** (n - 1)
        assert normal.denominator % 2 and normal.numerator * pow(normal.denominator, -1, 8) % 8 == dyadic_unit(n)
        checked_dyadic += 1
        for p in range(3, n):
            if not fmpz(p).is_prime() or n % p == 0:
                continue
            power = p
            while power * p <= n:
                power *= p
            actual = d * power ** (n - 1)
            assert actual.denominator % p
            residue = actual.numerator * pow(actual.denominator, -1, p) % p
            predicted = odd_unit(n, p)
            assert pow(residue, (p - 1) // 2, p) == pow(predicted, (p - 1) // 2, p), (n, p, residue, predicted)
            checked_odd += 1
    return checked_dyadic, checked_odd


def certified_primes(records):
    """Lucas certificates: a unit of order n-1 modulo n proves n prime."""
    primes = set()
    for n in sorted(map(int, records)):
        item = records[str(n)]
        if n == 2:
            assert item == {'a': 1, 'factors': []}
        else:
            factors = [(int(q), e) for q, e in item['factors']]
            assert all(q in primes and e > 0 for q, e in factors)
            assert prod(q ** e for q, e in factors) == n - 1
            a = item['a']
            assert 1 < a < n and pow(a, n - 1, n) == 1
            assert all(gcd(pow(a, (n - 1) // q, n) - 1, n) == 1 for q, _ in factors)
        primes.add(n)
    return primes


def verify_cofactors(data):
    assert [row['m'] for row in data] == [9, 11, 13, 15, 21]
    path = Path(__file__).with_name('pratt-cofactors.json')
    certified = certified_primes(json.loads(path.read_text()))
    for row in data:
        m = row['m']
        X, Y = xy(m)
        primes = {i for i in range(2, m + 1) if fmpz(i).is_prime()}
        for name, value in [('X', X), ('Y', Y)]:
            factors = row[name]
            assert abs(value.numerator) == prod(int(p) ** e for p, e in factors)
            for p, e in factors:
                assert int(p) in certified and e > 0
                primes.add(int(p))
        expected = {str(q): witness(m * q) for q in sorted(primes) if (m * q) % 4 == 1}
        assert expected == row['witnesses']


if __name__ == '__main__':
    data = json.loads(Path(__file__).with_name('logarithm-cofactors.json').read_text())
    verify_cofactors(data)
    print('Verified complete exceptions and witnesses for cofactors', [r['m'] for r in data])
    print('Independently checked dyadic formulas and odd-prime character values against exact rational discriminants:', exact_check())
