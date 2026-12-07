#!/usr/bin/env python3
"""Exact checks for the fifth Apéry continuation.

Only Python's standard library is used.  These finite checks support, but do
not replace, the universal proofs in content/named-updates/2026-12-07-fifth/
apery.html.  The group classification is a cited theorem, not an inference
from a list of computed examples.
"""

from collections import Counter
from math import comb, gcd, isqrt


def prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def vp(a, p):
    assert a
    a, v = abs(a), 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def coefficients(n, nu):
    # Exact integer recurrence, independently cross-checked against binomials.
    result = [1]
    for j in range(n):
        numerator = result[-1] * (n - j) ** 2 * (n + j + 1) ** nu
        denominator = (j + 1) ** (2 + nu)
        assert numerator % denominator == 0
        result.append(numerator // denominator)
    return result


def evaluate(cs, x, modulus):
    value = 0
    for a in reversed(cs):
        value = (value * x + a) % modulus
    return value


def shifted_mod(cs, c, modulus):
    # Horner's method in (Y+c), with exact modular coefficients.
    result = []
    for a in reversed(cs):
        out = [0] * (len(result) + 1)
        for i, b in enumerate(result):
            out[i] = (out[i] + c * b) % modulus
            out[i + 1] = (out[i + 1] + b) % modulus
        out[0] = (out[0] + a) % modulus
        result = out
    return result


def polygon(points):
    result = []
    for point in points:
        while len(result) >= 2:
            a, b = result[-2:]
            cross = ((b[0] - a[0]) * (point[1] - b[1])
                     - (b[1] - a[1]) * (point[0] - b[0]))
            if cross > 0:
                break
            result.pop()
        result.append(point)
    return result


def polygon_mod(cs, p, precision):
    # Zero residues have valuation at least precision.  All tested polygon
    # vertices are below that precision, apart from an allowed first vertex.
    return polygon([(j, vp(a, p) if a else precision)
                    for j, a in enumerate(cs)])


def odd_prime_power(n):
    for p in range(3, isqrt(n) + 1, 2):
        if n % p == 0 and prime(p):
            e, remaining = 0, n
            while remaining % p == 0:
                e += 1
                remaining //= p
            return (p, e) if remaining == 1 and e >= 2 else None
    return None


def determinant(matrix):
    """Bareiss elimination with exact integer divisions and row pivoting."""
    matrix = [list(row) for row in matrix]
    size, previous, sign = len(matrix), 1, 1
    for k in range(size - 1):
        if matrix[k][k] == 0:
            row = next(i for i in range(k + 1, size) if matrix[i][k])
            matrix[k], matrix[row] = matrix[row], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = matrix[i][j] * pivot - matrix[i][k] * matrix[k][j]
                assert numerator % previous == 0
                matrix[i][j] = numerator // previous
            matrix[i][k] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def discriminant(cs):
    """Exact Sylvester resultant, independent of the local proof."""
    n = len(cs) - 1
    derivative = [j * cs[j] for j in range(1, n + 1)]
    f, g = list(reversed(cs)), list(reversed(derivative))
    size = 2 * n - 1
    matrix = [[0] * i + f + [0] * (n - 2 - i) for i in range(n - 1)]
    matrix += [[0] * i + g + [0] * (n - 1 - i) for i in range(n)]
    assert len(matrix) == size and all(len(row) == size for row in matrix)
    resultant = determinant(matrix)
    assert resultant % cs[-1] == 0
    return (-1) ** (n * (n - 1) // 2) * (resultant // cs[-1])


def check_unramified_seeds(counts):
    """Exact finite checks for the unramified seed-and-norm criterion."""
    def trim(a):
        while a and a[-1] == 0:
            a.pop()
        return a

    def remainder(a, b, modulus):
        a = trim([v % modulus for v in a])
        inverse = pow(b[-1], -1, modulus)
        while len(a) >= len(b):
            shift = len(a) - len(b)
            multiple = a[-1] * inverse % modulus
            for j, value in enumerate(b):
                a[shift + j] = (a[shift + j] - multiple * value) % modulus
            trim(a)
        return a

    def multiply(a, b, f, modulus):
        if not a or not b:
            return []
        result = [0] * (len(a) + len(b) - 1)
        for i, left in enumerate(a):
            for j, right in enumerate(b):
                result[i + j] += left * right
        return remainder(result, f, modulus)

    def power(a, exponent, f, modulus):
        result = [1]
        while exponent:
            if exponent % 2:
                result = multiply(result, a, f, modulus)
            a = multiply(a, a, f, modulus)
            exponent //= 2
        return result

    def ring_evaluate(cs, x, f, modulus):
        result = []
        for value in reversed(cs):
            result = multiply(result, x, f, modulus) or [0]
            result[0] = (result[0] + value) % modulus
            trim(result)
        return result

    def irreducible_mod_prime(f, p):
        # Every reducible degree-m polynomial has an irreducible factor
        # of degree at most m//2. Such a factor divides X^(p^k)-X
        # when k equals its degree.
        m = len(f) - 1
        x = remainder([0, 1], f, p)
        z = x
        for k in range(1, m + 1):
            z = power(z, p, f, p)
            difference = trim([
                ((z[i] if i < len(z) else 0)
                 - (x[i] if i < len(x) else 0)) % p
                for i in range(max(len(z), len(x)))
            ])
            if k <= m // 2:
                a, b = f, difference
                while b:
                    a, b = b, remainder(a, b, p)
                if len(a) != 1:
                    return False
        return z == x

    for p in range(3, 32, 2):
        if not prime(p):
            continue
        modulus = p * p
        for m in range(1, 6):
            central = comb(2 * m, m)
            for nu in (1, 2):
                seed = coefficients(m, nu)
                assert seed[-1] == central ** nu
                if seed[-1] % p == 0:
                    continue
                inverse = pow(seed[-1], -1, p)
                reduced = [value * inverse % p for value in seed]
                if not irreducible_mod_prime(reduced, p):
                    continue
                if pow(central, p - 1, modulus) == 1:
                    continue

                inverse = pow(seed[-1], -1, modulus)
                f = [value * inverse % modulus for value in seed]
                c = remainder([0, 1], f, modulus)
                counts['unramified seed witnesses'] += 1
                for r in range(1, 7):
                    scale = p ** r
                    value = ring_evaluate(
                        seed, power(c, scale, f, modulus), f, modulus)
                    # In an unramified integral basis, this is exactly v_p=1.
                    assert value and all(a % p == 0 for a in value)
                    counts['unramified Frobenius heights'] += 1
                    if m * scale > 300:
                        continue
                    lifted = coefficients(m * scale, nu)
                    for j, coefficient in enumerate(lifted):
                        target = seed[j // scale] if j % scale == 0 else 0
                        assert (coefficient - target) % modulus == 0
                    assert ring_evaluate(lifted, c, f, modulus) == value
                    counts['direct unramified tower certificates'] += 1

    # A_2=1+36X+36X^2; its monic equation modulo 25 is
    # c^2+c+16=0 in the unramified quadratic quotient ring.
    modulus, f, c = 25, [16, 1, 1], [0, 1]
    seed = coefficients(2, 2)
    assert pow(6, 4, 25) == 21
    assert power(c, 5, f, modulus) == [4, 9]
    current = c
    for r in range(1, 41):
        current = power(current, 5, f, modulus)
        assert ring_evaluate(seed, current, f, modulus) == [15]
        counts['five-adic unramified exponent checks'] += 1
    for r in range(1, 5):
        scale = 5 ** r
        lifted = coefficients(2 * scale, 2)
        for j, coefficient in enumerate(lifted):
            target = seed[j // scale] if j % scale == 0 else 0
            assert (coefficient - target) % modulus == 0
        assert ring_evaluate(lifted, c, f, modulus) == [15]
        counts['five-adic unramified full tower checks'] += 1


def check_apery_250_group(counts):
    """Squarefree Frobenius certificates proving Gal(A_250)=S_250."""
    def trim(a):
        while a and a[-1] == 0:
            a.pop()
        return a

    def monic(a, p):
        a = trim(a[:])
        inverse = pow(a[-1], -1, p)
        return [x * inverse % p for x in a]

    def remainder(a, b, p):
        a = [x % p for x in a]
        d, inverse = len(b) - 1, pow(b[-1], -1, p)
        for k in range(len(a) - 1, d - 1, -1):
            t = a[k] * inverse % p
            if t:
                for j in range(d):
                    a[k - d + j] = (a[k - d + j] - t * b[j]) % p
            a[k] = 0
        return trim(a[:d])

    def exact_quotient(a, b, p):
        a = a[:]
        d, inverse = len(b) - 1, pow(b[-1], -1, p)
        result = [0] * (len(a) - len(b) + 1)
        for k in range(len(a) - 1, d - 1, -1):
            t = a[k] * inverse % p
            result[k - d] = t
            if t:
                for j in range(d):
                    a[k - d + j] = (a[k - d + j] - t * b[j]) % p
            a[k] = 0
        assert not any(a)
        return trim(result)

    def polynomial_gcd(a, b, p):
        while b:
            a, b = b, remainder(a, b, p)
        return monic(a, p)

    def multiply(a, b, f, p):
        if not a or not b:
            return []
        result = [0] * (len(a) + len(b) - 1)
        for i, left in enumerate(a):
            for j, right in enumerate(b):
                result[i + j] += left * right
        return remainder(result, f, p)

    def power(a, exponent, f, p):
        result = [1]
        while exponent:
            if exponent % 2:
                result = multiply(result, a, f, p)
            a = multiply(a, a, f, p)
            exponent //= 2
        return result

    n = 250
    cs = coefficients(n, 2)
    assert all(c == comb(n, j) ** 2 * comb(n + j, j) ** 2
               for j, c in enumerate(cs))
    expected = {509: [1, 8, 11, 13, 54, 163],
                521: [1, 4, 6, 45, 194]}
    for p, target in expected.items():
        assert prime(p) and p > 2 * n and cs[-1] % p
        f = monic([c % p for c in cs], p)
        derivative = trim([j * f[j] % p for j in range(1, len(f))])
        assert polynomial_gcd(f, derivative, p) == [1]
        z, d, degrees = [0, 1], 1, []
        # Successive gcds with X^(p^d)-X identify all degree-d factors.
        while 2 * d <= len(f) - 1:
            z = power(z, p, f, p)
            difference = z[:] + [0] * max(0, 2 - len(z))
            difference[1] = (difference[1] - 1) % p
            g = polynomial_gcd(f, trim(difference), p)
            if len(g) > 1:
                assert (len(g) - 1) % d == 0
                degrees.extend([d] * ((len(g) - 1) // d))
                f = exact_quotient(f, g, p)
                if len(f) == 1:
                    break
                z = remainder(z, f, p)
            d += 1
        if len(f) > 1:
            degrees.append(len(f) - 1)
        assert degrees == target and sum(degrees) == n
        counts['A250 squarefree Frobenius certificates'] += 1

    exponent, ell = 30888, 163
    assert all(exponent % d == 0 for d in expected[509][:-1])
    assert gcd(exponent, ell) == 1 and prime(ell)
    assert n // 2 < ell <= n - 3
    assert (n - len(expected[521])) % 2 == 1


def main():
    counts = Counter()
    check_apery_250_group(counts)
    check_unramified_seeds(counts)

    for n in range(1, 193):
        binary = [e for e in range(n.bit_length() - 1, -1, -1)
                  if n & (1 << e)]
        prefix = [0]
        for e in binary:
            prefix.append(prefix[-1] + (1 << e))
        for nu in (1, 2):
            cs = coefficients(n, nu)
            assert all(c == comb(n, j) ** 2 * comb(n + j, j) ** nu
                       for j, c in enumerate(cs))
            counts['binomial coefficient identities'] += n + 1
            expected = [(s, nu * t) for t, s in enumerate(prefix)]
            assert polygon([(j, vp(c, 2)) for j, c in enumerate(cs)]) == expected
            counts['binary Newton polygons'] += 1

    for n in range(2, 513):
        if n % 16 not in (2, 14):
            continue
        cs, scale = coefficients(n, 2), 2 ** (2 * n.bit_count())
        numerators = [2 ** i * cs[n - i] for i in range(n + 1)]
        assert all(value % scale == 0 for value in numerators)
        reciprocal = [value // scale for value in numerators]
        assert reciprocal[0] % 2 and isqrt(reciprocal[0]) ** 2 == reciprocal[0]
        inv_constant = pow(reciprocal[0], -1, 16)
        normalized = [a * inv_constant % 16 for a in reciprocal]
        expected = {0: 1, 1: 2, 2: 9}
        if n % 16 == 14:
            expected.update({5: 8, 6: 4})
        assert all(value == expected.get(j, 0) for j, value in enumerate(normalized))
        for residue in range(1, 16, 2):
            value = evaluate(normalized, residue, 16)
            assert value in ({8, 12} if n % 16 == 2 else {4, 8})
            counts['two-adic root-exclusion residues'] += 1
        counts['normalized reciprocal congruences'] += 1

    for residue_class in (6, 22):
        for n in range(residue_class, residue_class + 65 * 32, 32):
            cs, scale = coefficients(n, 2), 2 ** (2 * n.bit_count())
            numerators = [2 ** i * cs[n - i] for i in range(n + 1)]
            assert all(value % scale == 0 for value in numerators)
            reciprocal = [value // scale for value in numerators]
            assert reciprocal[0] % 2 and isqrt(reciprocal[0]) ** 2 == reciprocal[0]
            inv_constant = pow(reciprocal[0], -1, 32)
            normalized = [a * inv_constant % 32 for a in reciprocal]
            expected = {0: 1, 1: 18, 2: 1 if residue_class == 6 else 17,
                        4: 16, 5: 8, 6: 4}
            assert normalized == [expected.get(i, 0) for i in range(n + 1)]
            counts['modulo-32 reciprocal congruences'] += 1

            valuations = [(a & -a).bit_length() - 1 for a in reciprocal]
            low = {3: 7, 4: 4, 5: 3, 6: 2}
            if n > 6:
                t = vp(n - 6, 2)
                assert t >= 5 if residue_class == 6 else t == 4
                low.update({7: 4 * t + 1, 8: 4 * t - 4, 9: 4 * t - 3})
            for i, expected_valuation in low.items():
                assert valuations[i] == expected_valuation
                counts['modulo-32 low coefficient valuations'] += 1
            slope_numerator, slope_denominator = ((15, 16) if residue_class == 6
                                                   else (7, 8))
            for i in range(6, n + 1):
                assert slope_denominator * (valuations[i] - 2) >= slope_numerator * (i - 6)
                counts['modulo-32 polygon tail bounds'] += 1

            if residue_class == 6:
                values = {evaluate(normalized, u, 32) for u in range(1, 32, 2)}
                assert values == {12, 16, 28}
                counts['modulo-32 excluded odd residues'] += 16
            else:
                assert evaluate(normalized, 1, 32) == 0
                derivative_at_one = sum(i * a for i, a in enumerate(normalized))
                assert derivative_at_one % 8 == 4
                counts['strict Hensel local-root witnesses'] += 1

    for p in (2, 3, 5, 7, 11):
        for a in range(11):
            for b in range(a + 1):
                assert (comb(p * a, p * b) - comb(a, b)) % (p * p) == 0
                counts['Babbage binomial congruences'] += 1
            for nu in (1, 2):
                seed = coefficients(a, nu)
                for r in range(1, 4):
                    scale = p ** r
                    if a * scale > 1400:
                        continue
                    lifted = coefficients(a * scale, nu)
                    for j, value in enumerate(lifted):
                        target = seed[j // scale] if j % scale == 0 else 0
                        assert (value - target) % (p * p) == 0
                    counts['polynomial tower congruences'] += 1

    for p in (3, 5, 7, 11, 13, 17, 19):
        modulus = p * p
        for nu in (1, 2):
            lam = 2 ** nu
            cs = coefficients(p + 1, nu)
            expected = [0] * (p + 2)
            expected[0] = 1
            expected[1] = lam * (1 + (2 + nu * pow(2, -1, modulus)) * p)
            expected[p] = lam * (1 + (2 + nu) * p)
            expected[p + 1] = lam * lam * (1 + nu * p)
            assert [(a - b) % modulus for a, b in zip(cs, expected)] == [0] * len(cs)
            c = -pow(lam, -1, modulus)
            target = -(8 + nu) * pow(2, -1, modulus) * p % modulus
            for r in range(4):
                n = (p + 1) * p ** r
                if n > 1700:
                    continue
                tower = coefficients(n, nu)
                assert evaluate(tower, c, modulus) == target
                counts['successor tower constants'] += 1
            counts['four-coefficient seed expansions'] += 1

    for a in range(81):
        for b in range(a + 1):
            assert (comb(3 * a, 3 * b)
                    - comb(a, b) * (1 + 9 * b * (a - b))) % 27 == 0
            counts['modulo-27 binomial congruences'] += 1

    assert sum(coefficients(4, 1)) == 1251
    assert sum(coefficients(12, 1)) == 99912156111
    for r in range(7):
        scale = 3 ** r
        cs = coefficients(4 * scale, 1)
        assert sum(cs) % 27 == 9
        counts['ternary tower constant certificates'] += 1
        if r <= 4:
            shifted = shifted_mod(cs, 1, 3 ** 6)
            assert polygon_mod(shifted, 3, 6) == [(0, 2), (scale, 1), (4 * scale, 0)]
            counts['ternary two-edge Newton polygons'] += 1

    for r in range(6):
        n = 2 * 5 ** r
        if n > 1600:
            continue
        cs = coefficients(n, 1)
        assert evaluate(cs, -1, 25) == 20
        counts['five-adic tower constants'] += 1

    for p in (3, 5, 7, 11, 13, 17, 19):
        assert pow(2, p - 1, p * p) != 1
        for e in range(2, 6):
            power = p ** e
            if power > 1400:
                continue
            n = power + 1
            for nu in (1, 2):
                cs = coefficients(n, nu)
                lam, modulus = 2 ** nu, p * p
                expected = {0: 1, 1: lam, power: lam, n: lam * lam}
                assert all((value - expected.get(j, 0)) % modulus == 0
                           for j, value in enumerate(cs))
                c = -pow(lam, -1, modulus)
                derivative = [j * cs[j] for j in range(1, n + 1)]
                deriv = evaluate(derivative, c, modulus)
                target = lam * (1 - pow(pow(lam, -1, modulus), power - 1, modulus))
                assert (deriv - target) % modulus == 0
                assert deriv % p == 0 and deriv != 0
                assert evaluate(cs, c, modulus) == 0
                counts['prime-power-successor congruences'] += 1
                higher = p ** (e + 1)
                inv_lam = pow(lam, -1, higher)
                h = [((j - 1) * cs[j]
                      + ((j + 1) * cs[j + 1] * inv_lam if j < n else 0))
                     % higher for j in range(n + 1)]
                h_expected = {0: power * (2 + nu * pow(2, -1, higher)),
                              power - 1: power, n: power * lam * lam}
                assert all((value - h_expected.get(j, 0)) % higher == 0
                           for j, value in enumerate(h))
                assert all(value % power == 0 for value in h)
                shifted_h = shifted_mod([value // power for value in h],
                                        -pow(lam, -1, p), p)
                assert shifted_h[0] == (8 + nu) * pow(2, -1, p) % p
                assert shifted_h[1] == 0
                assert shifted_h[2] == lam * lam % p
                counts['higher-order derivative congruences'] += 1
                if n <= 350:
                    precision, mod = 7, p ** 7
                    shifted = shifted_mod(cs, -pow(lam, -1, mod), mod)
                    first = vp(shifted[0], p) if shifted[0] else precision
                    assert first >= 2
                    assert polygon_mod(shifted, p, precision) == [(0, first), (1, 1), (n, 0)]
                    counts['prime-power-successor Newton polygons'] += 1

    for p, e in ((3, 2), (3, 3), (5, 2), (7, 2)):
        power = p ** e
        for nu in (1, 2):
            delta = discriminant(coefficients(power + 1, nu))
            predicted = e * power + (2 if (p, nu) in ((3, 1), (5, 2)) else 0)
            assert delta != 0 and vp(delta, p) == predicted
            counts['independent exact discriminants'] += 1
            unit = delta // p ** predicted
            predicted_unit = (-1) ** ((power - 1) // 2)
            if (p, nu) not in ((3, 1), (5, 2)):
                predicted_unit *= (8 + nu) * pow(2, -1, p)
            assert pow(unit % p, (p - 1) // 2, p) == pow(predicted_unit % p, (p - 1) // 2, p)
            counts['independent discriminant square classes'] += 1
            print(f'Discriminant certificate: p={p}, e={e}, nu={nu}, '
                  f'valuation={predicted}, square class checked.', flush=True)

    # Table 6, one factor only: product actions cannot be doubly transitive.
    exceptional_degrees = {5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 20,
                           21, 22, 23, 24, 26, 27, 28, 35, 36, 40, 45,
                           50, 52, 56, 57, 68, 100, 112, 120, 130}
    assert sorted(n for n in exceptional_degrees if odd_prime_power(n - 1)) == [10, 26, 28, 50]
    counts['classification degree intersections'] = len(exceptional_degrees)

    for n in range(62, 5002, 2):
        q = n + 5
        while not prime(q):
            q += 2
        assert 5 * q < 6 * (n + 4)
        length = 2 * n - q + 1
        assert length % 2 == 0
        assert n < 2 * length and length < n - 2
        half = length // 2
        assert n < 3 * half and 2 * half < n - 2
        assert n % length and (n - 2) % length
        assert n % half and (n - 2) % half
        assert half > 2 and (half - 2) ** 2 > 4 * (n - 1)
        counts['tame-order interval checks'] += 1

    # Exact checks of the elementary bound d(t+1) <= 2(t^(d/2)+1).
    for d in range(2, 61):
        for t in range(3, 41):
            lhs = d * (t + 1) - 2
            assert lhs * lhs <= 4 * t ** d
            counts['semilinear order inequalities'] += 1

    print('All fifth-continuation Apéry checks passed.')
    for label, number in sorted(counts.items()):
        print(f'{number:7d}  {label}')


if __name__ == '__main__':
    main()
