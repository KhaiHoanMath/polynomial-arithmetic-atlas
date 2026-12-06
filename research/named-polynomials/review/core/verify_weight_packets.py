"""Exact finite digit certificates for extension degrees five, six and seven (pure Python)."""
from itertools import combinations_with_replacement
from math import gcd


def digit_indices(p, r, degree):
    powers = [p**i for i in range(r)]
    return {sum(powers[i] for i in positions)
            for positions in combinations_with_replacement(range(r), degree)
            if all(positions.count(i) < p for i in set(positions))}


def weight(j, p, r):
    j %= p**r - 1
    return sum(j // p**i % p for i in range(r))


def survivors(p, r, initial, anchor, units):
    modulus = p**r - 1
    pool = initial.copy()
    counts = [len(pool)]
    for u in units:
        assert gcd(u, modulus) == 1
        target = weight(u * anchor, p, r)
        pool = {j for j in pool if weight(u * j, p, r) == target}
        counts.append(len(pool))
    return tuple(counts)


def check_quintic():
    for p, units, counts in ((3, (5, 7), (50, 10, 0)),
                             (5, (137,), (120, 0)), (7, (19,), (125, 0))):
        s = (p**5 - 1) // (p - 1)
        assert all(u % (p - 1) == 1 % (p - 1) for u in units)
        assert survivors(p, 5, digit_indices(p, 5, 5) - {s}, s, units) == counts


def prime_divisors(n):
    factors = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def check_sextic():
    for p in (3, 5, 7, 11, 13):
        n = p**6 - 1
        s = n // (p - 1)
        f = -1-p+2*p**4+p**5
        h = -1-p+p**2+2*p**5
        assert f*(3*p**4-p**3+4*p**2+p+1) % n == 8
        assert h*(p**5+3*p**3+p**2+4*p-1) % n == 8
        for t in range(2,min(p,4)):
            initial = digit_indices(p, 6, t) - {t*p**i for i in range(6)}
            if t == 2:
                expected = (15,15,0) if p == 3 else (15,0,0)
            else:
                expected = (50,18,0) if p == 5 else (50,6,0)
            assert survivors(p, 6, initial, t, (f,h)) == expected
        if p >= 7:
            b = n // (p**2 - 1)
            initial = digit_indices(p, 6, 6) - {s, 2*b, 2*p*b}
            assert survivors(p, 6, initial, s, (f,h)) == (459,6,0)
    for p, modulus, z, orbit_count in ((3,8009,949,129), (5,156241,12432,2634)):
        n = p**6 - 1
        assert prime_divisors(modulus) == [modulus]
        assert pow(z,n,modulus) == 1
        assert all(pow(z,n//factor,modulus) != 1 for factor in prime_divisors(n))
        powers = [1]
        for j in range(1,n):
            powers.append(powers[-1]*z % modulus)
        keys = set()
        for k in range(n):
            orbit = [k*p**i % n for i in range(6)]
            if k != min(orbit):
                continue
            key = tuple(sum(powers[t*j % n] for j in orbit) % modulus for t in (1,2,3))
            assert key not in keys
            keys.add(key)
        assert len(keys) == orbit_count


def check_septic():
    def f(z):
        return z**6 + z**4 - 1

    def h(z):
        return 2 - z + z**2 - z**6

    for p in (3, 5, 7, 11):
        n = p**7 - 1
        s = n // (p - 1)
        # Bezout multipliers 2 and 4 show f(p) and h(p) are units for odd p.
        assert (f(p)*(p**5+p**2+p-1)-2) % n == 0
        assert (h(p)*(p**6+p**5+p**4-p**2+2)-4) % n == 0
        u = [f(p**k) % n for k in range(1, 5)]
        if p == 3:
            u.append(5)
        norm_counts = {3:(392,126,14,14,14,0), 5:(1519,112,21,14,0),
                       7:(1708,84,14,14,0), 11:(1715,84,14,14,0)}
        assert all(v % (p-1) == 1 % (p-1) for v in u)
        assert survivors(p, 7, digit_indices(p, 7, 7) - {s}, s, u) == norm_counts[p]
        for t in range(2, min(p, 4)):
            initial = digit_indices(p, 7, t) - {t*p**i for i in range(7)}
            units = [f(p)] if t == 2 else [f(p), 7 if p == 5 else h(p)]
            assert survivors(p, 7, initial, t, units) == ((21,0) if t == 2 else (77,7,0))


if __name__ == '__main__':
    check_quintic()
    check_sextic()
    check_septic()
    print('Extension degrees five, six and seven verified.')
