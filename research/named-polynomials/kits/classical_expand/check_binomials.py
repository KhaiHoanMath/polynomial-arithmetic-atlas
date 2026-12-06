"""Check the all-rational binomial Galois formula on signed rational examples."""
from fractions import Fraction
from math import gcd, prod
from flint import fmpz_poly


def valuations(number):
    result = {}
    for val, sign in [(number.numerator, 1), (number.denominator, -1)]:
        prime = 2
        while prime * prime <= val:
            exponent = 0
            while val % prime == 0:
                val //= prime
                exponent += 1
            if exponent:
                result[prime] = sign * exponent
            prime += 1
        if val > 1:
            result[val] = sign
    return result


def jacobi(numerator, odd_denominator):
    result = 1
    numerator %= odd_denominator
    while numerator:
        while not numerator % 2:
            numerator //= 2
            if odd_denominator % 8 in (3, 5):
                result = -result
        if numerator % 4 == odd_denominator % 4 == 3:
            result = -result
        numerator, odd_denominator = odd_denominator % numerator, numerator
    return result if odd_denominator == 1 else 0


def permutations(n, a):
    vals = valuations(abs(a))
    d = gcd(n, *vals.values())
    m = n // d
    squarefree = prod(p for p, e in vals.items() if e // d % 2)
    conductor = squarefree if squarefree % 4 == 1 else 4 * squarefree
    restricted = m % 2 == 0 and 2 * n % conductor == 0
    group = set()
    for u in range(1, 2 * n, 2):
        if gcd(u, 2 * n) > 1:
            continue
        for j in range(m):
            if restricted and (-1)**j != jacobi(conductor, u):
                continue
            shift = (a < 0) * ((u - 1) // 2) + d * j
            group.add(tuple((u * i + shift) % n for i in range(n)))
    return group


def orbit_lengths(group, n):
    left = set(range(n))
    lengths = []
    while left:
        i = min(left)
        orbit = {g[i] for g in group}
        left -= orbit
        lengths.append(len(orbit))
    return sorted(lengths)


def main():
    if not __debug__:
        raise RuntimeError('Run without -O or -OO.')
    x = fmpz_poly([0, 1])
    values = [Fraction(a) for a in range(-33, 34) if a]
    values += [Fraction(-p, q) for p, q in [(2, 3), (8, 27), (4, 81), (1, 32)]]
    for n in range(2, 25):
        for a in values:
            group = permutations(n, a)
            poly = a.denominator * x**n - a.numerator
            degrees = sorted(f.degree() for f, e in poly.factor()[1] for _ in range(e))
            assert orbit_lengths(group, n) == degrees, (n, a)
            if a == 2:
                phi = sum(gcd(i, n) == 1 for i in range(1, n + 1))
                assert len(group) == n * phi // (2 if n % 8 == 0 else 1)
    print(f'Passed signed binomial checks for {len(values) * 23} pairs.')


if __name__ == '__main__':
    main()
