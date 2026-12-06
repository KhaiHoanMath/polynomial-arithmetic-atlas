"""Exact Duursma polynomials and modular Frobenius patterns. Python standard library."""
from fractions import Fraction
from math import comb


def zeta(n, q, weights):
    d = min(w for w in weights if w)
    series = []
    for i in range(n - d + 1):
        k = n - d - i
        numerator = sum(count * comb(n - w, k) for w, count in weights.items() if w and n - w >= k)
        series.append(Fraction(numerator, (q - 1) * comb(n, k)))
    result = [v - ((q + 1) * series[i - 1] if i >= 1 else 0)
              + (q * series[i - 2] if i >= 2 else 0) for i, v in enumerate(series)]
    while result and not result[-1]:
        result.pop()
    return result


def shorten_puncture(n, weights):
    shortened = {}
    punctured = {}
    for w, count in weights.items():
        nonzero, rem = divmod(w * count, n)
        assert rem == 0
        if count > nonzero:
            shortened[w] = count - nonzero
            punctured[w] = punctured.get(w, 0) + count - nonzero
        if nonzero:
            punctured[w - 1] = punctured.get(w - 1, 0) + nonzero
    return shortened, punctured


def trim(f):
    while f and not f[-1]:
        f.pop()
    return f


def remainder(f, g, p):
    f = trim([a % p for a in f])
    while len(f) >= len(g):
        offset = len(f) - len(g)
        c = f[-1] * pow(g[-1], -1, p) % p
        for i, a in enumerate(g):
            f[offset + i] = (f[offset + i] - c * a) % p
        trim(f)
    return f


def product(f, g):
    result = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            result[i + j] += a * b
    return result


def frobenius(f, h, p):
    result = [1]
    for _ in range(p):
        result = remainder(product(result, f), h, p)
    return result


def factor_degrees(f, p):
    """Degrees of distinct factors from gcd(f, X^(p^e)-X)."""
    h = trim([c % p for c in f])
    assert len(h) == len(f)
    power = [0, 1]
    counts = {}
    for e in range(1, len(h)):
        power = frobenius(power, h, p)
        a, b = h, (power + [0, 0])[:]
        b[1] -= 1
        b = trim([v % p for v in b])
        while b:
            a, b = b, remainder(a, b, p)
        total = len(a) - 1 - sum(j * c for j, c in counts.items() if e % j == 0)
        assert total >= 0 and total % e == 0
        counts[e] = total // e
    result = [e for e, count in counts.items() for _ in range(count)]
    assert sum(result) == len(h) - 1  # includes a squarefreeness check
    return result


if __name__ == '__main__':
    binary = [13,78,260,624,1182,1836,2364,2496,2080,1248,416]
    cases = [
        (24, 2, {0:1, 8:759, 12:2576, 16:759, 24:1}, binary, 12597),
        (12, 3, {0:1, 6:264, 9:440, 12:24}, [1,3,3], 7),
        (8, 2, {0:1, 4:14, 8:1}, [1,2,2], 5),
        (6, 4, {0:1, 4:45, 6:18}, [1], 1),
    ]
    for n, q, weights, expected, scale in cases:
        polynomial = [Fraction(x, scale) for x in expected]
        assert zeta(n, q, weights) == polynomial
        for restricted in shorten_puncture(n, weights):
            assert zeta(n - 1, q, restricted) == polynomial
    h = [-36, -118, 0, 130, 78, 13]
    # T^5 h(2T+1/T) has terms T^(5-j+2k) times binomial(j,k) 2^k.
    test = [0] * 11
    for j, a in enumerate(h):
        for k in range(j + 1):
            test[5 - j + 2 * k] += a * comb(j, k) * 2 ** k
    assert test == binary
    for p, ds, lifted in [(5, [2,3], [3,3,4]), (7, [5], [10])]:
        assert factor_degrees(h, p) == ds
        assert factor_degrees(binary, p) == lifted
    print('Four Duursma polynomials, eight puncturings or shortenings, and both Frobenius profiles verified.')
