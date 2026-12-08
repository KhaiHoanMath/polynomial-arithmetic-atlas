#!/usr/bin/env python3
"""Exact proof checks for the Bateman binary obstruction and offset towers.

The infinite conclusions follow from the uniform bounds in the companion note.
This dependency-free verifier checks the finite remainder identities, the exact
coefficient cancellation, every entry of the precision table, and independent
Rabin certificates for the stated finite-field seeds.
"""
from collections import defaultdict
from fractions import Fraction
from math import factorial, gcd


def v2(value):
    value = Fraction(value)
    if not value:
        return float('inf')
    a, b = value.numerator, value.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def integral_residue(value, modulus=16):
    value = Fraction(value)
    assert gcd(value.denominator, modulus) == 1, value
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def add(a, b):
    result = defaultdict(Fraction, a)
    for key, value in b.items():
        result[key] += value
    return {key: value for key, value in result.items() if value}


def monomial(a, powers, coefficient):
    return {(u + powers[0], v + powers[1]): coefficient * value
            for (u, v), value in a.items()}


def remainder_powers(maximum):
    """A[j] X+B[j] is X**j modulo X**2+2UX+2V, over Q[U,V]."""
    a = [{}, {(0, 0): Fraction(1)}]
    b = [{(0, 0): Fraction(1)}, {}]
    for j in range(2, maximum + 1):
        a.append(add(monomial(a[-1], (1, 0), -2),
                     monomial(a[-2], (0, 1), -2)))
        b.append(add(monomial(b[-1], (1, 0), -2),
                     monomial(b[-2], (0, 1), -2)))
    return a, b


def reciprocal_coefficients(n):
    """Direct factorial definition, ascending in X."""
    return [Fraction((-2)**(n - j) * factorial(2*n - j),
                     factorial(j) * factorial(n - j)**3)
            for j in range(n + 1)]


def cancelled_coefficient(n, j):
    h = (j + 1) // 2
    result = Fraction(4 * (-1)**j, 2**(j + h) * factorial(j))
    for s in range(j):
        result *= (n - s)**(2 if s < h else 3)
    for s in range(j // 2):
        result /= 2*n - 2*s - 1
    return result


def normalized_remainder(n):
    """Use the FULL factorial-defined polynomial, without j<24 truncation."""
    p = reciprocal_coefficients(n)
    a, b = remainder_powers(n)
    h0, h1 = {}, {}
    for j in range(n + 1):
        c = 4*p[j] / p[0]
        h0 = add(h0, {key: c*value/4 for key, value in b[j].items()})
        h1 = add(h1, {key: c*value/8 for key, value in a[j].items()})
    return [{key: integral_residue(value) for key, value in h.items()
             if integral_residue(value)} for h in (h0, h1)]


F0 = {(0, 0): 1, (0, 1): 6, (1, 1): 8, (2, 1): 14, (0, 2): 1}
F1 = {(0, 0): 14, (1, 0): 3, (2, 0): 12, (0, 1): 10,
      (3, 0): 15, (1, 1): 1}
J0 = {(0, 0): 1, (0, 1): 6, (1, 1): 8, (2, 1): 6,
      (0, 2): 13, (0, 4): 8, (0, 5): 8, (2, 5): 8, (0, 6): 4}
J1 = {(0, 0): 14, (1, 0): 3, (2, 0): 12, (0, 1): 2,
      (3, 0): 3, (1, 1): 13, (0, 4): 8, (1, 4): 4,
      (0, 5): 8, (3, 4): 4, (1, 5): 12}


def evaluate(poly, u, v, modulus=16):
    return sum(c * pow(u, a, modulus) * pow(v, b, modulus)
               for (a, b), c in poly.items()) % modulus


def check_remainders():
    templates = {4: (F0, F1), 12: (J0, J1),
                 20: (F0, dict(F1)), 28: (J0, dict(J1))}
    templates[20][1][(1, 0)] = 11
    templates[28][1][(1, 0)] = 11
    checks = 0
    for n, expected in templates.items():
        actual = normalized_remainder(n)
        assert tuple(actual) == expected, n
        for u in range(16):
            for v in range(1, 16, 2):
                assert any(evaluate(h, u, v) for h in actual), (n, u, v)
                checks += 1
        for a in range(8):
            for b in range(4):
                assert evaluate(actual[0], 2*a, 1+4*b) == 8*(1+a*a) % 16
                expected_linear = (8*((1+b)*(1+a)+a**3) if n in (4, 20)
                                   else 8*(b*(1+a)+a**3)) % 16
                assert evaluate(actual[1], 2*a, 1+4*b) == expected_linear
    print(f'PASS: four full-polynomial remainder identities and {checks} incompatible residue pairs')


def check_precision():
    a, b = remainder_powers(23)
    expected_values = [1, 0, 1, 0, 5, 4, 5, 3, 3, 2, 3, 2,
                       7, 6, 7, 4, 5, 4, 5, 4, 9, 8, 9]
    for j in range(1, 24):
        h = (j + 1)//2
        w = [min(v2(4-s), 3) for s in range(j)]
        ell = sum((2 if s < h else 3)*w[s] for s in range(j))
        exponent = j + h + v2(factorial(j)) - 2
        t = min([v2(x)-3 for x in a[j].values()]
                + [v2(x)-2 for x in b[j].values()])
        assert t == j//2 - 3 + (j % 4 == 0)
        assert ell-exponent+t == expected_values[j-1]
        assert ell-exponent+t + (4 if j <= 4 else 2) >= 4
        # The numerator-product change bound used in the proof.
        gamma = min((6 if s < h else 5)-w[s] for s in range(j))
        assert gamma >= (4 if j <= 4 else 2)
    count = 0
    for n in range(4, 261, 8):
        p = reciprocal_coefficients(n)
        for j in range(24):
            direct = 4*p[j]/p[0] if j <= n else Fraction(0)
            assert cancelled_coefficient(n, j) == direct, (n, j)
            count += 1
        # Independent exact check of the polygon bound used for the tail.
        for j in range(4, n+1):
            assert v2(4*p[j]/p[0]) >= Fraction(4-j, 4)
    print(f'PASS: all 23 uniform precision inequalities and {count} exact coefficient identities')


# Small, independent finite-field arithmetic for Rabin certificates.
def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def ff_mul(a, b, p):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % p
    return trim(c)


def ff_rem(a, b, p):
    a = trim(a[:])
    inverse = pow(b[-1], -1, p)
    while len(a) >= len(b) and a != [0]:
        shift = len(a)-len(b)
        c = a[-1]*inverse % p
        for j, x in enumerate(b):
            a[shift+j] = (a[shift+j]-c*x) % p
        trim(a)
    return a


def ff_pow(a, e, f, p):
    result = [1]
    while e:
        if e & 1:
            result = ff_rem(ff_mul(result, a, p), f, p)
        a = ff_rem(ff_mul(a, a, p), f, p)
        e >>= 1
    return result


def ff_gcd(a, b, p):
    while b != [0]:
        a, b = b, ff_rem(a, b, p)
    return [x*pow(a[-1], -1, p) % p for x in a]


def prime_divisors(n):
    result, d = [], 2
    while d*d <= n:
        if n % d == 0:
            result.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result


def rabin(f, p):
    d = len(f)-1
    if d == 1:
        return True
    xp = [0, 1]
    checkpoints = {d//q for q in prime_divisors(d)}
    for k in range(1, d+1):
        xp = ff_pow(xp, p, f, p)
        diff = xp + [0]*max(0, 2-len(xp))
        diff[1] = (diff[1]-1) % p
        diff = trim(diff)
        if k in checkpoints and ff_gcd(f, diff, p) != [1]:
            return False
    return diff == [0]


SEEDS = [
    (3, 11, [[4, 1], [9, 8, 1]]),
    (3, 19, [[7, 1], [10, 17, 1]]),
    (3, 89, [[10, 1], [24, 30, 1]]),
    (7, 53, [[19, 1], [38, 43, 35, 46, 21, 36, 1]]),
    (7, 89, [[76, 61, 1], [68, 30, 40, 27, 48, 1]]),
    (11, 29, [[10, 1], [16, 15, 26, 16, 15, 12, 12, 16, 5, 2, 1]]),
]


def check_seeds():
    for degree, p, factors in SEEDS:
        c = [Fraction((-1)**j * factorial(degree+j),
                      factorial(degree-j)*factorial(j)**3)
             for j in range(degree+1)]
        f = [integral_residue(x/c[-1], p) for x in c]
        assert ff_mul(*factors, p) == f
        assert all(rabin(g, p) for g in factors)
        assert sorted((len(g)-1) % 4 for g in factors) == [1, 2]
        assert 2*degree < p
    # Cubic discriminant formula, ascending coefficients d,c,b,a.
    d, c, b, a = Fraction(1), Fraction(-12), Fraction(15), Fraction(-10, 3)
    discriminant = b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d
    assert discriminant == 6360 == 4*1590
    for p in (11, 19, 89):
        assert pow(1590, (p-1)//2, p) == p-1
    print('PASS: six exact seed factorizations, twelve Rabin certificates, and cubic discriminant 6360')



def q_divrem(f, g):
    """Rational polynomial division; coefficients are ascending."""
    r = f[:]
    quotient = [Fraction(0)] * max(1, len(f)-len(g)+1)
    for k in range(len(f)-len(g), -1, -1):
        c = r[k+len(g)-1]/g[-1]
        quotient[k] = c
        for j, d in enumerate(g):
            r[k+j] -= c*d
    return trim(quotient), trim(r[:len(g)-1] or [Fraction(0)])


def phi_expansion(f, phi):
    parts = []
    while len(f) >= len(phi):
        f, r = q_divrem(f, phi)
        parts.append(r)
    parts.append(f)
    return parts


def weight4(f):
    return min((4*v2(c)+j for j, c in enumerate(f) if c),
               default=float('inf'))


def check_width_eight():
    values = []
    for j in range(64):
        h = (j+1)//2
        w = [min(v2(8-s), 4) for s in range(j)]
        b = (sum((2 if s < h else 3)*w[s] for s in range(j))
             - j-h-v2(factorial(j))+2)
        values.append(4*b+j)
        if j:
            gamma = min((12 if s < h else 11)-w[s] for s in range(j))
            assert gamma >= 7
            assert 4*(b+gamma)+j >= 36
    assert [min(values[j:j+16]) for j in range(0, 64, 16)] == [8, 16, 24, 32]
    centers = (22, 14, 6, 30)
    for t in range(128):
        n = 8+16*t
        g = [cancelled_coefficient(n, j) for j in range(64)]
        phi = list(map(Fraction, (centers[t % 4], 0, 12, 8, 1)))
        parts = phi_expansion(trim(g), phi)
        weights = [weight4(h) for h in parts]
        assert weights[:3] == [35, 21, 0], (t, weights)
        assert all(w+4*j > 8 for j, w in enumerate(weights) if j >= 3), t
    for t in range(4):
        n = 8+16*t
        for j in range(64):
            error = cancelled_coefficient(n+2048, j)-cancelled_coefficient(n, j)
            assert 4*v2(error)+j >= 36
    print('PASS: 64 width-eight precision bounds, 128 exact division certificates and 256 continuity checks')


def q_resultant(f, g):
    f, g = trim(f[:]), trim(g[:])
    if g == [0]:
        return Fraction(0)
    n, m = len(f)-1, len(g)-1
    if m == 0:
        return g[0]**n
    _, r = q_divrem(f, g)
    if r == [0]:
        return Fraction(0)
    return (-1)**(n*m)*g[-1]**(n-len(r)+1)*q_resultant(g, r)


def check_small_offset_discriminants():
    expected = {3: Fraction(6360), 5: Fraction(130157688640, 3),
                7: Fraction(2323643737936796617342, 375)}
    for n, disc in expected.items():
        c = [Fraction((-1)**j*factorial(n+j), factorial(n-j)*factorial(j)**3)
             for j in range(n+1)]
        derivative = [j*c[j] for j in range(1, n+1)]
        actual = (-1)**(n*(n-1)//2)*q_resultant(c, derivative)/c[-1]
        assert actual == disc, (n, actual)
    assert integral_residue(expected[5], 19) != 0
    assert integral_residue(expected[7], 17) != 0
    assert pow(integral_residue(expected[7], 29), 14, 29) == 28
    print('PASS: three independent rational discriminants and the fixed-seed tests for the new towers')


if __name__ == '__main__':
    check_precision()
    check_remainders()
    check_seeds()
    check_width_eight()
    check_small_offset_discriminants()
    print('All Bateman binary-obstruction and small-offset checks passed.')
