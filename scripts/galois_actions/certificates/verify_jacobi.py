"""Finite checks for Galois groups of powered Jacobi and Zernike polynomials.

Run with Python 3.9+ and assertions enabled. No external packages are used.
The prior all-degree Jacobi and Legendre group theorems are inputs.
Polynomials are coefficient lists in ascending degree. T is scaled by 2**n.
"""
from fractions import Fraction as Q
from math import comb, gcd, isqrt, lcm, prod

if not __debug__:
    raise SystemExit("Please run without -O")


def prime(p):
    return p > 1 and all(p % t for t in range(2, isqrt(p) + 1))


def vp(x, p):
    """Integer valuation of a nonzero rational."""
    assert x
    if x.denominator != 1:
        return vp(x.numerator, p) - vp(x.denominator, p)
    x = abs(x.numerator)
    e = 0
    while x % p == 0:
        e += 1
        x //= p
    return e


def factors(x):
    """Factor numerator times denominator, which suffices for absolute valuations."""
    m = abs(x.numerator * x.denominator)
    assert m
    p = 2
    while p * p <= m:
        if m % p == 0:
            e = vp(m, p)
            yield p, e
            m //= p**e
        p += 1
    if m > 1:
        yield m, 1


def square_class(x):
    return (1 if x > 0 else -1) * prod(p for p, e in factors(x) if e % 2)


def evaluate(f, x):
    y = 0
    for a in reversed(f):
        y = y * x + a
    return y


def multiply(f, g):
    h = [0] * (len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i+j] += a*b
    return h


def seeds(n, a):
    J = [(-1)**(n-j) * comb(n, j) * comb(n+a+j, n) for j in range(n+1)]
    K = [(-1)**j * comb(n, j) * comb(n+a+j, j) for j in range(n+1)]
    T = [sum(J[k] * comb(k, j) * 2**(n-k) for k in range(j, n+1))
         for j in range(n+1)]
    return dict(J=J, K=K, T=T)


def root_product(f):
    return Q((-1)**(len(f)-1) * f[0], f[-1])


exceptions = [(2, 2), (2, 4), (2, 5), (2, 6), (2, 8),
              (3, 3), (3, 4), (3, 9), (4, 2), (4, 6), (4, 8), (9, 7)]


def check_intervals():
    bad, affine = [], []
    for n in range(2, 56):
        for a in range(1, 10):
            C = sum((-1)**((n+j)//2) * comb(a, j) * comb(n, (n-j)//2)
                    for j in range(n % 2, min(n, a)+1, 2))
            assert C == seeds(n, a)["T"][0] != 0
            primes = [p for p in range(n+a+2, 2*n+a+1) if prime(p)]
            if not any(C % p for p in primes):
                bad.append((n, a))
            if n >= 5 and not any(p > n+a+2 for p in primes):
                affine.append((n, a))
    assert bad == exceptions and affine == [(5, 6)]
    for n, a in exceptions:
        for name, f in seeds(n, a).items():
            N = root_product(f)
            if (n, a, name) == (2, 5, "K"):
                assert N == Q(1, 36)
            else:
                assert any(e == 1 for _, e in factors(N)), (n, a, name, N)
    for n, a, p, N in [(4, 6, 13, Q(-3, 77)), (9, 7, 19, Q(-3, 4675))]:
        T = seeds(n, a)["T"]
        assert p == n+a+3 and T[0] % p == 0 and root_product(T) == N
    J = seeds(5, 6)["J"]
    assert [x % 7 for x in J] == [0, 5, 3, 0, 0, 0] and vp(J[-1], 7) == 1
    print("Prime intervals, affine exception and exceptional norm tests passed.")


def newton(f, p, check_edges=False):
    """Return negative slopes of the lower hull repeated by horizontal length."""
    hull = []
    for i, c in enumerate(f):
        if not c:
            continue
        v = vp(c, p)
        while len(hull) >= 2:
            (j, u), (k, w) = hull[-2:]
            if (w-u)*(i-k) < (v-w)*(k-j):
                break
            hull.pop()
        hull.append((i, v))
    values = []
    for (j, u), (k, w) in zip(hull, hull[1:]):
        r = Q(u-w, k-j)
        values.extend([r] * (k-j))
        if check_edges:
            # A binomial with simple nonzero roots after scaling suffices.
            # In the one wild quadratic case, a simple unit lifts over Q_2,
            # leaving two conjugate roots with denominator two.
            assert all(not f[i] or vp(f[i], p) + (i-j)*r > u
                       for i in range(j+1, k))
            if (k-j) % p == 0:
                assert p == 2 and len(f) == 4 and j == 0 and k == 2
                assert r == Q(1, 2) and vp(f[3], p) == w
    assert len(values) == len(f)-1
    return values


def check_local_table():
    # n, a, p, e_p, and the valuations in J, K, T from the table.
    h, t = Q(1, 2), Q(1, 3)
    rows = [
        (2, 2, 3, 1, [1, -1], [0, -1], [0, -1]),
        (2, 4, 5, 1, [1, 0], [0, 0], [0, 0]),
        (2, 5, 3, 1, [1, -2], [0, -2], [0, -2]),
        (2, 8, 3, 1, [2, -1], [0, -1], [0, -1]),
        (3, 3, 5, 2, [h, h, 0], None, None),
        (3, 3, 2, 2, None, [0, -1, -1], [h, h, 0]),
        (3, 4, 5, 1, [1, 0, -1], [0, 0, -1], [0, 0, -1]),
        (3, 9, 7, 2, [0, -h, -h], [0, -h, -h], [0, -h, -h]),
        (4, 2, 5, 3, [t, t, t, -1], [0, 0, 0, -1], [0, 0, 0, -1]),
        (4, 8, 7, 3, [0, -t, -t, -t], [0, -t, -t, -t], [0, -t, -t, -t]),
    ]
    for n, a, p, e, *row in rows:
        witness = "T" if p == 2 else "J"
        for name, expected in zip("JKT", row):
            if expected is None:
                continue
            actual = newton(seeds(n, a)[name], p, name == witness)
            assert actual == expected, (n, a, p, name, actual)
            if name == witness:
                assert lcm(*(x.denominator for x in actual)) == e
    print("All ten local rows and their ramification witnesses passed.")


def check_powers():
    rows = [
        (2, 5, "J", 3, 19, [13, 16], [11, 7]),
        (2, 8, "J", 3, 13, [7, 12], [9, 1]),
        (4, 2, "J", 2, 29, [10, 11, 24, 27], [-1, -1, 1, -1]),
        (4, 2, "K", 3, 709, [186, 285, 289, 376], [1, 1, 481, 1]),
        (4, 2, "T", 3, 277, [64, 101, 108, 171], [1, 116, 1, 116]),
    ]
    for n, a, name, ell, q, roots, powers in rows:
        f = seeds(n, a)[name]
        assert prime(q) and (q-1) % ell == 0 and f[-1] % q
        assert len(set(roots)) == n and all(0 < r < q for r in roots)
        assert all(evaluate(f, r) % q == 0 for r in roots)
        assert [pow(r, (q-1)//ell, q) for r in roots] == [x % q for x in powers]
        assert len(set(powers)) > 1
    for a, name, field in [(4, "K", 21), (4, "T", 21), (5, "T", 7),
                           (5, "J", 7), (8, "J", 55)]:
        c, b, A = seeds(2, a)[name]
        assert square_class(b*b - 4*A*c) == field
        assert square_class(Q(c, A)) not in (1, field)
        if a == 4:
            assert b*b == 7*A*c  # trace of the ratio is 5
    print("Five split-prime power tests and quadratic square classes passed.")


def check_small_seeds():
    powers = {}
    for a in range(10):
        for name, f in seeds(1, a).items():
            x = root_product(f)
            if x:
                k = gcd(*(e for p, e in factors(x)))
                if k > 1:
                    powers[a, name] = k
    assert powers == {(2, "K"): 2, (6, "K"): 3, (7, "K"): 2}
    for name, pair in zip("JKT", [(Q(2, 3), Q(14, 15)), (Q(1, 3), Q(1, 15)),
                                  (Q(1, 3), Q(13, 15))]):
        assert all(evaluate(seeds(2, 6)[name], x) == 0 for x in pair)
        assert [[vp(x, p) for x in pair] for p in (3, 5)] == [[-1, -1], [0, -1]]
    # Replace X^e by Y in the factorizations. Test both signs where applicable.
    for u in (2, 3):
        assert multiply([-Q(1, u), 1], [Q(1, u), 1]) == [-Q(1, u*u), 0, 1]
    half = Q(1, 2)
    assert multiply([half, -1, 1], [half, 1, 1]) == [Q(1, 4), 0, 0, 0, 1]
    for sign in (-1, 1):
        assert multiply([-sign*half, 1], [Q(1, 4), sign*half, 1]) == [
            -Q(sign, 8), 0, 0, 1]
    c, b, A = seeds(2, 5)["K"]
    assert multiply([-1, -2, 6], [-1, 2, 6]) == [c, 0, b, 0, A]
    assert seeds(3, 3)["K"] == [1] + [-21*x for x in multiply([-1, 2], [-1, 2])]
    # Extract f from the Legendre polynomial by removing X^(n mod 2).
    for n, row in enumerate([(3, 1, 6), (15, 1, 10), (105, 30, 70), (105, 70, 14)], 2):
        f = seeds(n, 0)["T"][n % 2::2]
        disc = 1 if len(f) == 2 else f[1]**2 - 4*f[0]*f[2]
        rho = Q(sum(f), f[-1] * 4**(n//2))
        assert rho == Q(2**(n % 2), comb(2*n, n))
        assert tuple(map(square_class, (root_product(f), disc, rho))) == row
        x, y, z = row
        assert z not in (1, x, y, square_class(x*y))
    print("Linear and split seeds, exceptional K identities and Legendre classes passed.")


def check_characters():
    J = seeds(3, 4)["J"]
    d, c, b, a = J
    assert b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d == 504**2
    assert [vp(u, 3) for u in J] == [0, 1, 2, 1]
    assert [vp(u, 7) for u in J] == [1, 1, 1, 0]
    scaled = [Q(u, 2**j) for j, u in enumerate(J)]
    assert scaled == [-35, 84, -63, 15]
    assert all(evaluate(scaled, x) % 2 for x in (0, 1))
    quartic = seeds(2, 2)["J"]
    assert quartic == [6, -20, 15] and root_product(quartic) == Q(2, 5)
    assert [r for r in range(13) if not evaluate(quartic, r) % 13] == [2, 8]
    assert all(pow(r, 6, 13) == 12 for r in (2, 8))
    # Values are exponents of a primitive third or fourth root of unity.
    mod7 = {s * 2**j % 7: j for s in (1, -1) for j in range(3)}
    mod9 = {2**k % 9: k for k in range(6)}
    mod16 = {s * 3**j % 16: j for s in (1, -1) for j in range(4)}
    mod5 = {2**k % 5: k for k in range(4)}
    for modulus, order, twist in [(63, 3, 0), (240, 4, 0), (240, 4, 1)]:
        char = {}
        for h in range(modulus):
            if gcd(h, modulus) != 1:
                continue
            if order == 3:
                char[h] = (mod7[h % 7] + mod9[h % 9]) % 3
            else:
                v = mod16[h % 16] - mod5[h % 5]
                char[h] = (v + 2*(h % 3 == 2) + 2*twist*(h % 4 == 3)) % 4
                chi10 = (-1)**((h*h-1)//8 + (h % 5 in (2, 3)))
                assert (-1)**char[h] == chi10
        assert set(char.values()) == set(range(order))
        assert all(char[x*y % modulus] == (char[x]+char[y]) % order
                   for x in char for y in char)
        assert all(any(v and (h-1) % (modulus//p) == 0 for h, v in char.items())
                   for p, _ in factors(modulus))
        if order == 3:
            assert char[2] != 0 and char[5] == 0
        else:
            assert char[13] == 2 and char[modulus-1] == 2*twist
    print("Cubic and signed quartic character checks passed.")


if __name__ == "__main__":
    check_intervals()
    check_local_table()
    check_powers()
    check_small_seeds()
    check_characters()
