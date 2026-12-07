#!/usr/bin/env python3
"""Exact certificates for the Apéry prime-degree group theorem.

Uses Python's standard library. The universal proof is in sparse-apery.html.
The finite Wieferich-degree certificates test every residue of the stated field.
"""
from math import comb, gcd, isqrt


def prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def primes(lo, hi):
    return [n for n in range(lo, hi) if prime(n)]


def vp(n, p):
    assert n
    n, v = abs(n), 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vfac(n, p):
    out = 0
    while n:
        n //= p
        out += n
    return out


def vchoose(n, j, p):
    return vfac(n, p) - vfac(j, p) - vfac(n - j, p)


def coefficients(n, nu, modulus=None):
    if modulus is None:
        return [comb(n, j) ** 2 * comb(n + j, j) ** nu
                for j in range(n + 1)]
    assert modulus > 2 * n and prime(modulus)
    cs = [1]
    for j in range(n):
        cs.append(cs[-1] * (n - j) ** 2
                  * pow(n + j + 1, nu, modulus)
                  * pow(pow(j + 1, nu + 2, modulus), -1, modulus)
                  % modulus)
    return cs


def evaluate(cs, x, modulus):
    value = 0
    for a in reversed(cs):
        value = (value * x + a) % modulus
    return value


def trim(f):
    f = list(f)
    while f and f[-1] == 0:
        f.pop()
    return f


def remainder(f, g, p):
    f, g = trim([x % p for x in f]), trim([x % p for x in g])
    assert g
    inv = pow(g[-1], -1, p)
    while len(f) >= len(g):
        a, k = f[-1] * inv % p, len(f) - len(g)
        for j, b in enumerate(g):
            f[j + k] = (f[j + k] - a * b) % p
        f = trim(f)
    return f


def multiply(f, g, p):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] = (out[i + j] + a * b) % p
    return trim(out)


def modpow(f, n, g, p):
    out = [1]
    f = remainder(f, g, p)
    while n:
        if n & 1:
            out = remainder(multiply(out, f, p), g, p)
        f = remainder(multiply(f, f, p), g, p)
        n >>= 1
    return out


def polygcd(f, g, p):
    while trim(g):
        f, g = g, remainder(f, g, p)
    f = trim(f)
    if not f:
        return []
    inv = pow(f[-1] % p, -1, p)
    return [x * inv % p for x in f]


def subtract_x(f, p):
    f = list(f) + [0] * max(0, 2 - len(f))
    f[1] = (f[1] - 1) % p
    return trim(f)


def irreducible(f, p):
    d = len(trim(f)) - 1
    assert d >= 1
    x = [0, 1]
    h = x
    for j in range(1, d + 1):
        h = modpow(h, p, f, p)
        if j <= d // 2 and polygcd(subtract_x(h, p), f, p) != [1]:
            return False
    return remainder(subtract_x(h, p), f, p) == []


def lower_hull(vals):
    hull = []
    for c in enumerate(vals):
        while len(hull) >= 2:
            a, b = hull[-2:]
            if ((b[1] - a[1]) * (c[0] - b[0])
                    < (c[1] - b[1]) * (b[0] - a[0])):
                break
            hull.pop()
        hull.append(c)
    return hull


def check_prime_power_coefficients():
    cases = identities = 0
    for p in primes(3, 44):
        for e in range(1, 8):
            N = p ** e
            if N > 2500:
                continue
            for j in range(1, N):
                assert vchoose(N, j, p) == e - vp(j, p)
                assert vchoose(N + j, j, p) == 0
                identities += 1
            central = comb(2 * N, N)
            assert central % (p * p) == 2
            for nu in (1, 2):
                lam, modulus = 2 ** nu, p * p
                r = -pow(lam, -1, modulus) % modulus
                predicted = (1 + pow(central, nu, modulus)
                             * pow(r, N, modulus)) % modulus
                assert predicted == (1 - pow(pow(lam, N - 1, modulus),
                                               -1, modulus)) % modulus
                non_w = pow(2, p - 1, modulus) != 1
                assert (predicted % p == 0 and predicted != 0) == non_w
                if N <= 250:
                    cs = coefficients(N, nu)
                    assert all(c % modulus == 0 for c in cs[1:-1])
                    assert cs[-1] % modulus == lam
                    assert evaluate(cs, r, modulus) == predicted
                cases += 1
    print(f'PASS: {cases} prime-power congruences and {identities} factorial identities')


def check_prime_degree_derivative():
    cases = 0
    for p in primes(3, 75):
        for nu in (1, 2):
            modulus, lam = p ** 2, 2 ** nu
            cs = coefficients(p, nu)
            r = -pow(lam, -1, modulus) % modulus
            ds = [j * cs[j] for j in range(1, p + 1)]
            value = evaluate(ds, r, modulus)
            assert value % p == 0 and value != 0
            for k in range(1, p):
                shifted = sum(cs[j] * comb(j, k)
                              * pow(r, j - k, modulus)
                              for j in range(k, p + 1)) % modulus
                assert shifted % p == 0
                if k == 1:
                    assert shifted != 0
            cases += 1
    print(f'PASS: {cases} exact shifted derivative and coefficient calculations')


def check_second_prime_polygons():
    cases = identities = 0
    for p in primes(23, 5001):
        q = next(q for q in range(p + 4, (6 * (p + 3) + 4) // 5)
                 if prime(q))
        assert 5 * q < 6 * (p + 3)
        assert 3 * q < 4 * p + 5
        L = 2 * p - q + 1
        assert L % 2 == 0
        assert 3 * (L // 2) > p - 1 and 2 * (L // 2) < p - 1
        for nu in (1, 2):
            den = L // gcd(L, nu)
            assert 1 < den < p and (p - 1) % den != 0
            if p <= 500:
                vals = [2 * vchoose(p, j, q) + nu * vchoose(p + j, j, q)
                        for j in range(p + 1)]
                assert vals == [0] * (q - p) + [nu] * (2 * p - q + 1)
                assert lower_hull(vals) == [(0, 0), (q - p - 1, 0), (p, nu)]
                identities += p + 1
            cases += 1
    for p, q, nus in [(7, 11, (1,)), (11, 17, (1, 2)),
                       (13, 17, (1, 2)), (17, 23, (1, 2)),
                       (19, 23, (1, 2))]:
        assert prime(p) and prime(q) and p < q < 2 * p
        for nu in nus:
            den = (2 * p - q + 1) // nu
            assert 1 < den < p and (p - 1) % den != 0
    # A real boundary against the tempting but unjustified pure-cycle shortcut.
    dual = [(-1) ** j * comb(9, j) * comb(9 + j, j) ** 2 % 47
            for j in range(10)]
    derivative = [j * dual[j] % 47 for j in range(1, 10)]
    assert len(polygcd(dual, derivative, 47)) > 1
    print(f'PASS: {cases} affine-index exclusions, {identities} Newton coefficients, '
          'all small bridges, and the residual-separability safeguard')


def check_small_frobenius_certificates():
    data = [
        (5, 1, 19, 5, [[9, 1], [-8, 1], [-6, 1], [3, 8, 1]]),
        (5, 2, 13, 12, [[2, 1], [-4, 1], [5, 4, 5, 1]]),
        (7, 2, 17, 4, [[-2, 1], [8, 3, 1], [-4, -7, 0, 7, 1]]),
    ]
    for n, nu, p, unit, factors in data:
        product = [unit]
        for factor in factors:
            factor = [x % p for x in factor]
            assert irreducible(factor, p), (n, nu, p, factor)
            product = multiply(product, factor, p)
        target = [c % p for c in coefficients(n, nu)]
        assert product == target
        derivative = [j * target[j] % p for j in range(1, n + 1)]
        assert polygcd(target, derivative, p) == [1]
    print('PASS: three complete finite-field factorization certificates')


def check_wieferich_degrees():
    data = [(1093, 1, 2207), (1093, 2, 2203),
            (3511, 1, 7039), (3511, 2, 7079)]
    total = 0
    for n, nu, ell in data:
        assert prime(n) and prime(ell) and ell > 2 * n
        assert pow(2, n - 1, n * n) == 1
        cs = coefficients(n, nu, ell)
        assert len(cs) == n + 1 and cs[-1] != 0
        for j in (0, 1, 2, n // 2, n - 1, n):
            assert cs[j] == comb(n, j) ** 2 * comb(n + j, j) ** nu % ell
        for r in range(ell):
            assert evaluate(cs, r, ell) != 0, (n, nu, ell, r)
        total += ell
        print(f'PASS: degree {n}, family {nu}, no root in F_{ell}', flush=True)
    print(f'PASS: all {total} residues in the four Wieferich-degree certificates')


if __name__ == '__main__':
    check_prime_power_coefficients()
    check_prime_degree_derivative()
    check_second_prime_polygons()
    check_small_frobenius_certificates()
    check_wieferich_degrees()
