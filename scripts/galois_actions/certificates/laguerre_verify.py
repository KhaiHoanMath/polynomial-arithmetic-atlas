#!/usr/bin/env python3
"""Exact finite checks for 'Galois groups in the integral Laguerre interval'.

Run with python3 laguerre_verify.py (Python 3.9 or later, no -O).
Uses the standard library. The input irreducibility theorem is cited in the
article. No irreducibility or Galois group routine is called here.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product, chain
from math import comb, gcd, isqrt, prod

if not __debug__:
    raise SystemExit("Run without -O, to keep assertions enabled.")

A, B, N = 2160, 1806, 4000


def prime(k):
    return k >= 2 and all(k % i for i in range(2, isqrt(k) + 1))


primes = [p for p in range(2, N + A + 1) if prime(p)]


def parameters(n):
    return chain(range(-B, -n), range(A + 1))


def poly(n, a):
    """Coefficients in ascending order."""
    return [(-1)**(n-j)*comb(n, j)*prod(range(a+j+1, a+n+1))
            for j in range(n+1)]


def disc(n, a):
    return prod(j**j*(a+j)**(j-1) for j in range(2, n+1))


def square(z):
    return z >= 0 and isqrt(z)**2 == z


def vp(k, p):
    assert k
    j = 0
    while k % p == 0:
        k //= p
        j += 1
    return j


def newton(f, p):
    """Pairs (vertical drop, width) along the lower convex hull."""
    hull = []
    for j, c in enumerate(f):
        v = vp(c, p)
        while len(hull) >= 2:
            i, u = hull[-2]
            k, w = hull[-1]
            if (k-i)*(v-w) > (j-k)*(w-u):
                break
            hull.pop()
        hull.append((j, v))
    return [(u-v, j-i) for (i, u), (j, v) in zip(hull, hull[1:])]


# Polynomial arithmetic. The zero polynomial is [].
def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def value(f, a, p):
    r = 0
    for c in f[::-1]:
        r = (r*a + c) % p
    return r


def plus(f, g, s=1):
    h = list(f) + [0]*max(0, len(g)-len(f))
    for i, a in enumerate(g):
        h[i] += s*a
    return trim(h)


def times(f, g):
    h = [0]*(len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i+j] += a*b
    return trim(h)


def mod(f, g, p):
    f = trim([a % p for a in f])
    inv = 1 if g[-1] == 1 else pow(g[-1], -1, p)
    while len(f) >= len(g):
        a, k = f[-1]*inv % p, len(f)-len(g)
        for i, b in enumerate(g):
            f[k+i] = (f[k+i] - a*b) % p
        trim(f)
    return f


def gcd_degree(f, g, p):
    while g:
        f, g = g, mod(f, g, p)
    return len(f)-1


def expmod(x, b, f, p):
    r = [1]
    while b:
        if b & 1:
            r = mod(times(r, x), f, p)
        b >>= 1
        if b:
            x = mod(times(x, x), f, p)
    return r


def degrees(f, p):
    """Empty for inseparable reduction. Otherwise return cycle lengths."""
    u = trim([i*f[i] % p for i in range(1, len(f))])
    if gcd_degree(f, u, p):
        return []
    u, out = [0, 1], []
    for j in range(1, len(f)):
        u = expmod(u, p, f, p)
        delta = gcd_degree(f, plus(u, [0, 1], -1), p)
        delta -= sum(i for i in out if j % i == 0)
        assert delta >= 0 and delta % j == 0
        out.extend([j]*(delta//j))
        if sum(out) == len(f) - 1:
            return out
    raise AssertionError()


def isolated(cyc):
    return {j for i, j in enumerate(cyc)
            if all(i == k or gcd(j, l) == 1 for k, l in enumerate(cyc))}


def sufficient(n, lengths):
    return (any(2 <= j <= n-3 and prime(j) for j in lengths)
            or (n == 5 and 3 in lengths)) and all(
                any(j > b and j % b for j in lengths)
                for b in range(2, n) if n % b == 0)


def large_lengths(n, a):
    J = set()
    for p in primes:
        if p > max(abs(a+1), abs(a+n)):
            break
        if p > n:
            j = 1 + (-a-1) % p
            if j < n and (a+j) % (p*p):
                J.add(j)
    return J


# The initial sieve uses the prime-cycle criterion, with the exceptional
# n=5, j=3 shortcut *only* in the Frobenius pass.
def local_tests(n, a, middle):
    has_middle = False
    for p in middle:
        if (a+n)//(p*p) != a//(p*p):
            continue
        has_middle = True
        h, r = 1 + (-a-1) % p, n-p
        if h > r or h <= r-2:
            return True, True
    J = large_lengths(n, a)
    succeeds = (has_middle or
                (any(2 <= j <= n-3 and prime(j) for j in J)
                 and sufficient(n, J)))
    return succeeds, bool(J)


def large_checks():
    counts, missing, unproved = Counter(), set(), []
    for n in range(5, N+1):
        middle = [p for p in primes if n//2 < p <= n-3]
        for a in parameters(n):
            base, power = local_tests(n, a, middle)
            counts[base, power] += 1
            if not base:
                unproved.append((n, a))
            if not power:
                missing.add((n, a))
    print("Local tests by (base, radical)", dict(counts))
    assert counts == {(True, True): 10257537, (False, True): 497,
                      (True, False): 6, (False, False): 17}
    assert Counter(n for n, a in unproved) == {
        5: 346, 6: 93, 7: 59, 8: 7, 9: 5, 13: 4}
    remaining = []
    for n, a in unproved:
        f, J = poly(n, a), set()
        for q in primes:
            if q > 107:
                remaining.append((n, a))
                break
            J |= isolated(degrees(f, q))
            if sufficient(n, J):
                break
    print("After Frobenius", remaining)
    assert remaining == [(5, 22), (6, 3)]
    return missing


def quartic_resolvent(a):
    t = a+4
    return [-64*t*t, 24*t*(t+1), -12*t, 1]


def quartic_checks():
    count = 0
    for a in parameters(4):
        f = quartic_resolvent(a)
        assert any(all(value(f, x, q) for x in range(q))
                   for q in primes if q <= 71)
        count += 1
    print("Quartic resolvents", count)
    assert count == 3963
    assert times([-6, 1], [-504, 252, -30, 1]) == poly(4, 5)
    assert times([-30, 1], [-14040, 1872, -78, 1]) == poly(4, 23)
    assert square(disc(4, 5)*21) and square(disc(4, 23))


def invariant(xs):
    if len(xs) == 5:
        return sum(xs[i]*(xs[(i+1) % 5]-xs[(i+2) % 5])
                   for i in range(5))**2
    return sum((xs[5]*xs[i]+xs[(i-1) % 5]*xs[(i+1) % 5]
                +xs[(i-2) % 5]*xs[(i+2) % 5])**3 for i in range(5))


def special_check(n, a, q, roots, expected, target, c, e):
    f, r = poly(n, a), list(roots)
    assert degrees(f, q) == [1]*n and len(set(r)) == n
    assert all(value(f, x, q) == 0 for x in r)
    M = q
    derivative = [i*f[i] for i in range(1, n+1)]
    for _ in range(8):
        r = [(x-value(f, x, M*M)*pow(value(derivative, x, M), -1, M))
             % (M*M) for x in r]
        M *= M
    assert all(value(f, x, M) == 0 for x in r)
    vals = [invariant(r[:2]+list(w)+r[5:]) for w in permutations(r[2:5])]
    assert [x % q for x in vals] == expected and len(set(expected)) == 6
    assert prod(target-x for x in vals) % M == 0
    assert (abs(target)+c*(1+max(map(abs, f)))**e)**6 < M
    print("Special invariant", (n, a), target)
    return f


def special_groups():
    f = special_check(5, 22, 83, [12, 42, 45, 54, 65],
                      [9, 75, 16, 78, 0, 21], 0, 100, 4)
    g = special_check(6, 3, 1013, [236, 246, 352, 697, 760, 802],
                      [195, 59, 881, 521, 592, 247], 68014080, 135, 6)
    assert degrees(g, 11) == [1, 1, 4] and degrees(g, 17) == [1, 5]
    assert square(disc(5, 22)*65) and square(disc(6, 3)*21)
    assert degrees(f, 7) == [5]
    assert vp(22+1, 23) == vp(3+4, 7) == 1
    for q, r in ((11, 2), (17, 9), (19, 1)):
        assert degrees(f, q) == [1, 4]
        # Divide off the linear factor by synthetic division.
        u = [1]
        for a in f[-2:0:-1]:
            u.insert(0, (a+r*u[0]) % q)
        assert (f[0]+r*u[0]) % q == 0
        v = [[r]] + [expmod([0, 1], q**i, u, q) for i in range(4)]
        orders = []
        for w in permutations([2, 3, 4]):
            x = [v[k] for k in (0, 1)+w]
            s = []
            for i in range(5):
                s = plus(s, times(x[i], plus(x[(i+1) % 5],
                                             x[(i+2) % 5], -1)))
            if not mod(s, u, q):
                orders.append(w)
        assert orders == [(4, 2, 3)]
    m = 8*3*5*13
    rad = disc(5, 22)
    for p in [2, 3, 5, 13]:
        rad //= p**vp(rad, p)
    assert rad == 1
    S = {1}
    for z, expected in zip([-1, 7, 11, 17, 19], [1, 1, 3, 3, 3]):
        i = next(i for i in range(12) if pow(2, i, 13) == z % 13)
        assert z*2**i % 5 == expected
        S = {t*pow(z, j, m) % m for t in S for j in range(12)}
    assert len(S) == 384


def cubic_characters():
    total = 0
    for n in [3, 4]:
        for a in parameters(n):
            D = disc(n, a)
            if not square(D):
                continue
            f = (poly(n, a) if n == 3 else
                 [-14040, 1872, -78, 1] if a == 23 else
                 quartic_resolvent(a))
            moduli = [9]+[p for p in primes if p % 3 == 1 and D % p == 0]
            logs = []
            for m in moduli:
                phi = 6 if m == 9 else m-1
                for u in range(2, m):
                    log = {pow(u, j, m): j % 3 for j in range(phi)}
                    if len(log) == phi:
                        logs.append(log)
                        break
            assert len(logs) == len(moduli)
            candidates = [c for c in product(range(3), repeat=len(moduli))
                          if next((y for y in c if y), 0) == 1]
            for q in primes:
                if q > 43:
                    break
                if q == 3 or D % q == 0 or not degrees(f, q):
                    continue
                split = degrees(f, q) == [1, 1, 1]
                h = [l[q % m] for m, l in zip(moduli, logs)]
                candidates = [c for c in candidates if
                              (sum(u*v for u, v in zip(c, h)) % 3 == 0) == split]
            assert len(candidates) == 1, (n, a)
            total += 1
    print("Cyclic cubic characters", total)
    assert total == 37


# The few radical checks left by the two local tests.
def residue(f, ell, bound, mode):
    n = len(f)-1
    for q in primes:
        if q > bound:
            break
        if (q-1) % ell:
            continue
        cyc = degrees(f, q)
        if cyc.count(1) < 2 or (n-len(cyc)) % 2:
            continue
        if mode == "split" and len(cyc) != n:
            continue
        roots = [u for u in range(1, q) if not value(f, u, q)]
        if len({pow(u, (q-1)//ell, q) for u in roots}) > 1:
            return q
    return None


def remaining_large(missing):
    by_n = {5: [-7, -6, 0, 1, 2], 6: [-7, 0, 1],
            7: [-11, -10, -9, -8, 0, 1, 2, 3, 4],
            8: [2, 3], 9: [1, 2], 13: [1, 2]}
    assert missing == {(n, a) for n, line in by_n.items() for a in line}
    print("Remaining radical tests in degrees at least 5", len(missing))
    for n, a in sorted(missing):
        f, D = poly(n, a), disc(n, a)
        assert residue(f, 2, 269, "even")
        if n <= 6:
            assert not square(-3*D)
        p = {5: 3, 6: 5, 7: 5, 8: 7, 9: 7, 13: 11}[n]
        chart = newton(f, p)
        if (n, a) in [(5, 1), (7, 3)]:
            assert chart == [(1, 2), (1, p)]
            if n == 7:
                q = 37
                assert degrees(f, q) == [1, 1, 1, 1, 3]
                assert value(f, 4, q) == value(f, 11, q) == 0
                assert pow(4, 12, q) != pow(11, 12, q)
                assert not square(-3*D)
        else:
            assert (1, p) in chart and chart[-1][0] == 0
            # Nonzero roots are simple by the differential equation.
            assert p*p > n and (a+n)//(p*p) == a//(p*p)


def remaining_small():
    missing3 = {-1683, -677, -290, -244, -51, -50, -26, -10, -5, -4,
                0, 1, 2, 7, 23, 47, 48, 241, 287, 674, 1680}
    missing4 = {-51, -5, 0, 1, 47}
    assert {a for a in parameters(3) if not large_lengths(3, a)} == missing3
    assert {a for a in parameters(4) if not large_lengths(4, a)} == missing4
    for a in sorted(missing4):
        f = poly(4, a)
        if a != 0:
            assert residue(f, 2, 359, "split")
        if a == 47:
            assert newton(f, 5) == [(2, 3), (0, 1)]
        else:
            assert newton(f, 3) == [(1, 3), (0, 1)]
    for a in sorted(missing3):
        f, D = poly(3, a), disc(3, a)
        if a not in (1, 2):
            assert residue(f, 2, 107, "split")
        assert square(-3*D) == (a in [-1683, -51])
        assert square(D) == (a in [1, 241])
        if a in [-1683, -51, 241]:
            p = {-1683: 29, -51: 5, 241: 11}[a]
            assert newton(f, p) == [(2, 1), (0, 2)] and D % p
        if a == 1:
            assert newton(f, 2) == [(3, 3)] and newton(f, 3) == [(1, 3)]
            continue
        found = False
        for p in [2, 3, 5, 7, 11, 13, 17, 29, 41]:
            vals = [Fraction(b, c) for b, c in newton(f, p)]
            if any(abs((u-v).numerator) in (1, 2, 3, 4, 6, 8, 9)
                   for u, v in combinations(vals, 2)):
                found = True
        if not found:
            assert a == 7 and newton(f, 2) == [(3, 1), (1, 2)]
            assert residue(f, 5, 191, "split") == 191
    print("Remaining cubic and quartic radical tests", len(missing3), len(missing4))
    f = poly(4, 23)
    assert newton(f, 5) == [(2, 2), (0, 2)]
    assert [x*5**j//25 % 5 for j, x in enumerate(f)] == [3, 0, 2, 0, 0]
    assert all(v % 5 == 0 for v in f[:2])


def unit_check():
    f = poly(3, 1)
    for ell in primes:
        if ell >= 61:
            break
        if ell < 5:
            continue
        for q in primes:
            if q > 1223:
                raise AssertionError(ell)
            if (q-1) % ell or degrees(f, q) != [1, 1, 1]:
                continue
            zeta = next(y for y in range(2, q) if pow(y, ell, q) == 1)
            log = {pow(zeta, j, q): j for j in range(ell)}
            u, v, w = [log[pow(x, (q-1)//ell, q)]
                       for x in range(1, q) if value(f, x, q) == 0]
            if (u*u+v*v+w*w-u*v-u*w-v*w) % ell:
                break
    for t, sign in [(Fraction(1, 4), -1), (2, 1), (6, -1), (8, 1)]:
        assert sign*sum(c*t**i for i, c in enumerate(f)) > 0
    # 36^(1/sqrt(61)) < 8/5, since sqrt(61)>39/5.
    assert 36**5*5**39 < 8**39 and Fraction(8, 5)-Fraction(5, 8) < 1
    print("Cyclic cubic unit checks passed")


def sign_identities():
    for a, y in [(1, [576, -144, 0, 1]), (2, [3600, 0, -30, 1])]:
        f = poly(3, a)
        other = [(-1)**(i+1)*v for i, v in enumerate(y)]
        assert times(y, other) == [0 if j % 2 else f[j//2]*(-f[0])**(3-j//2)
                                   for j in range(7)]
    # Clear denominators in R^2 = U modulo the sextic.
    D = times([24, 0, -1], [24, 0, -1])
    N = plus(times([0, 1], times([384, -96], [384, -96])), D, -96)
    g = plus(times([24, -72, 1], D), times([0, 0, 96, -16], [384, -96]))
    Q = plus(times([3840], N), D, -331776)
    P = plus(N, D, -576)
    P = plus(times(P, N), times(D, D), 34560)
    P = plus(times(P, N), times(D, times(D, D)), 663552)
    assert gcd_degree(g, mod(times(Q, D), g, 5), 5) == 0
    r = plus(times(P, P), times(times(N, times(D, times(D, D))), times(Q, Q)), -1)
    while len(r) >= len(g):
        r = plus(r, [0]*(len(r)-len(g))+g, -r[-1])
    assert not r
    print("Three even-power identities passed")



# Imaginary quadratic ratios. Elements are pairs (r,s) for r+s*sqrt(t).
def mult(t, a, b):
    x, y = a
    u, v = b
    return x*u+t*y*v, x*v+y*u


def power(t, b, m):
    r = (1, 0)
    for _ in range(m):
        r = mult(t, r, b)
    return r


def torsion(t):
    if square(-t):
        return 4, (0, Fraction(1, isqrt(-t)))
    if square(-3*t):
        return 6, (Fraction(1, 2), Fraction(3, 2*isqrt(-3*t)))
    return 2, (-1, 0)


def ratio(t):
    return Fraction(t+1, t-1), Fraction(2, t-1)


def table(t, w):
    Q = Fraction
    if t == -242:
        return 5, 0, (Q(1, 3), Q(2, 33))
    if t == -80:
        return 4, 1, (Q(2, 3), Q(-1, 12))
    if t == -63:
        return 4, 1, (Q(3, 4), Q(1, 12))
    if t in (-49, -1681):
        k, s = isqrt(-t), isqrt((1-t)//2)
        return 2, 3, (Q(1+k, 2*s), Q(k-1, 2*s*k))
    if square(1-t):
        c = Q(1, isqrt(1-t))
        return 2, w//2, (c, c)
    return 1, 0, ratio(t)


def admissible_m(t, w, zeta):
    D = (1-t)//gcd(1-t, 4)
    assert 1 < D <= 1805
    out = {1}
    for m in range(2, 11):
        r = next((j for j in range(2, 43) if j**m == D), None)
        if not r:
            continue
        for j in range(-2*r+1, 2*r):
            u = Fraction(j, 2*r)
            v2 = (1-u*u)/(-t)
            if square(v2.numerator) and square(v2.denominator):
                for sign in [1, -1]:
                    v = Fraction(sign*isqrt(v2.numerator), isqrt(v2.denominator))
                    B = power(t, (u, v), m)
                    for h in range(w):
                        if mult(t, B, power(t, zeta, h)) == ratio(t):
                            out.add(m)
    return out


def generators(t, w):
    if t > 0:
        M = 16*prod(p for p in primes if p > 2 and t % p == 0)
    elif w == 4:
        M = 16*prod(p for p in primes if p > 2 and (t-1) % p == 0)
    else:
        M = 72*prod(p for p in primes if p > 3 and (t-1) % p == 0)
    phi = M
    for p in primes:
        if M % p == 0:
            phi = phi//p*(p-1)
    G = {1} if t > 0 else {1, M-1}
    for p in primes:
        if p > 97:
            break
        if gcd(p, M*t*(t-1)) > 1 or (t < 0 and p % w != 1):
            continue
        extra, x = set(), p % M
        while x not in G:
            extra.update(x*y % M for y in G)
            x = x*p % M
        G |= extra
        if len(G) == phi:
            return p
    raise AssertionError(t)


def quadratic_checks():
    assert max(generators(1+s*s, 4) for s in range(1, 47)) == 29
    counts, limit = Counter(), 0
    for t in range(-1804, 0):
        if t in (-1, -3):
            continue
        w, zeta = torsion(t)
        m, h, b = table(t, w)
        assert b[0]**2-t*b[1]**2 == 1
        assert mult(t, power(t, zeta, h), power(t, b, m)) == ratio(t)
        assert all(m % k == 0 for k in admissible_m(t, w, zeta))
        counts[w, m] += 1
        if w > 2:
            limit = max(limit, generators(t, w))
    assert limit == 97
    print("Imaginary ratios by (w,m)", dict(sorted(counts.items())))
    assert counts == {(2, 1): 1699, (2, 2): 36, (2, 4): 2, (2, 5): 1,
                      (4, 1): 39, (4, 2): 2, (6, 1): 21, (6, 2): 2}


def main():
    quadratic_checks()
    quartic_checks()
    special_groups()
    cubic_characters()
    remaining_small()
    unit_check()
    sign_identities()
    remaining_large(large_checks())
    print("All checks passed.")


if __name__ == "__main__":
    main()
