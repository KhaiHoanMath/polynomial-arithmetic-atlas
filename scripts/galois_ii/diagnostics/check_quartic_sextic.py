"""Independent exact checks for the quartic and sextic corollaries.

The finite checks concern identities, the stated exceptional factors,
small specializations and necessary Frobenius cycle conditions. They
do not replace the proofs covering all powers.
"""
from functools import lru_cache
from math import gcd, isqrt
from flint import fmpz_poly, nmod_poly

X = fmpz_poly([0, 1])


def disc(f):
    assert f.leading_coefficient() == 1
    n = f.degree()
    return (-1)**(n*(n-1)//2) * int(f.resultant(f.derivative()))


def reduce_mod(f, p):
    return nmod_poly([int(c) % p for c in f.coeffs()], p)


def pullback(f, d, p):
    a = [0]*(f.degree()*d+1)
    a[::d] = f.coeffs()
    return nmod_poly(a, p)


def irred(f):
    fac = f.factor()[1]
    return len(fac) == 1 and fac[0][1] == 1


def symbol(n, p):
    a = pow(n, (p-1)//2, p)
    assert a in [1, p-1]
    return 1 if a == 1 else -1


@lru_cache(None)
def block_patterns(r, d, u, parity, modulus):
    # Frobenius on a cycle of r blocks sends j to u*j+v_i on
    # the ith block. If the v_i have prescribed parity, track it.
    # Keep the total shift modulo modulus as well as the return
    # map on the first block. Its cycles have lengths multiplied by r.
    states = {(0, 0)}
    shifts = range(d) if parity is None else range(parity, d, 2)
    for _ in range(r):
        states = {((u*t+v) % d, (s+v) % modulus)
                  for t, s in states for v in shifts}
    patterns = {}
    for t, s in states:
        a = pow(u, r, d)
        seen = set()
        lengths = []
        for j in range(d):
            if j in seen:
                continue
            k, count = j, 0
            while k not in seen:
                seen.add(k)
                count += 1
                k = (a*k+t) % d
            assert k == j
            lengths.append(count*r)
        patterns.setdefault(tuple(sorted(lengths)), set()).add(s)
    return patterns


def check_prime(f, p, d, parity, modulus, target):
    sums = {0}
    base = reduce_mod(f, p).factor()[1]
    assert all(e == 1 for _, e in base)
    assert (-1)**(f.degree()-len(base)) == symbol(disc(f), p)
    for g, _ in base:
        factors = pullback(g, d, p).factor()[1]
        assert all(e == 1 for _, e in factors)
        pattern = tuple(sorted(h.degree() for h, _ in factors))
        choices = block_patterns(g.degree(), d, p % d, parity, modulus)[pattern]
        sums = {(s+t) % modulus for s in sums for t in choices}
    assert target in sums, (f, p, d, parity, modulus, target, sums)


def base_levels():
    # Test the linear-root criterion and all claims about orbit degrees.
    # At a reducible nonzero level, modulo an unramified prime a type
    # (2,3) in the quintic complement gives a transposition by cubing.
    cases, witnesses = 0, 0
    for n in [4, 6]:
        for eps in [-1, 1]:
            base = X**n+eps*X
            integers = {int(base(t)) for t in range(-101, 102)}
            for c in sorted(set(range(-300, 301)) | integers):
                f = base-c
                factors = f.factor()[1]
                ds = sorted(g.degree() for g, e in factors)
                if c == 0:
                    assert ds == [1, 1, n-2]
                elif c in integers:
                    assert ds == [1, n-1]
                    g = max((g for g, e in factors), key=lambda h:h.degree())
                    assert disc(f) % (8 if n == 4 else 3) == (5 if n == 4 else 2)
                    if n == 6:
                        for p in range(2, 1000):
                            if any(p % i == 0 for i in range(2, isqrt(p)+1)):
                                continue
                            if sorted(h.degree() for h, e in reduce_mod(g, p).factor()[1]) == [2, 3]:
                                witnesses += 1
                                break
                        else:
                            raise AssertionError((n, eps, c))
                else:
                    assert ds == [n]
                cases += 1
    print("Verified", cases, "base levels and", witnesses, "quintic transposition witnesses.")


def rational_example():
    f = 8*X**6+8*X+41
    assert f == 8*(X**3-X-2)**2 + (4*X**2+4*X-3)**2
    Y = reduce_mod(X, 5)
    G = Y**6+Y+2
    assert reduce_mod(f, 5) == 3*G
    assert (Y**25-Y) % G == Y**5+3*Y**4+4*Y**3+2*Y**2
    assert (Y**125-Y) % G == Y**5+2*Y**4+4*Y**3+3*Y**2
    assert all(G.gcd(Y**k-Y).degree() == 0 for k in (25, 125))
    Z = reduce_mod(X, 3)
    F = reduce_mod(f, 3)
    assert F == 2*(Z-1)*(Z**2-Z-1)*(Z**3-Z**2+Z+1)
    assert sorted(g.degree() for g, e in F.factor()[1]) == [1, 2, 3]
    print("Verified the Johnstone-Spearman rational sextic example.")


def main():
    rational_example()
    base_levels()
    P = X**4-2*X**3+2*X**2-7*X+12
    assert P*P(-X) == X**8-X**2+144
    assert disc(P) == 160557
    assert disc(X**4-X+144) == 69**2*160557 == 764411877
    assert [v**3-576*v-1 for v in [1, -1]] == [-576, 574]
    primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
    tests = patterns = 0
    for eps in [-1, 1]:
        quartic = X**4+eps*X+144
        for d in range(1, 25):
            Y = X**d
            if eps == -1 and d % 2 == 0:
                Z = X**(d//2)
                assert quartic(Y) == P(Z)*P(-Z)
                assert irred(P(Z)) and irred(P(-Z))
            else:
                assert irred(quartic(Y))
            tests += 1
            if d % 2:
                continue
            # In this range J=2 exactly when d is divisible by 12.
            # The other possible quadratic conductor is 4*109*491.
            modulus = 4 if d % 12 == 0 else 2
            for p in primes:
                if gcd(p, d*144*disc(quartic)) > 1:
                    continue
                target = 2 if modulus == 4 and symbol(12, p) < 0 else 0
                parity = 0 if eps == -1 else (p-1)//2 % 2
                check_prime(quartic, p, d, parity, modulus, target)
                patterns += 1
        for n in [4, 6]:
            base = X**n+eps*X
            R, rem = divmod(base-2, X-eps)
            assert not rem
            assert disc(R) == (-83 if n == 4 else 30533)
            mod_two = reduce_mod(R, 2)
            assert mod_two.gcd(mod_two.derivative()).degree() == 0
            if n == 6:
                assert sorted(g.degree() for g, e in reduce_mod(R, 3).factor()[1]) == [2, 3]
            for d in range(1, 17):
                assert irred(R(X**d))
                tests += 1
                t = 2*d if eps == -1 else d
                modulus = 2 if t % 8 == 0 else 1
                for p in primes:
                    if gcd(p, d*disc(R)) > 1:
                        continue
                    target = 1 if modulus == 2 and symbol(-2*eps, p) < 0 else 0
                    check_prime(R, p, d, None, modulus, target)
                    patterns += 1
            for q in (2, 3, 5, 7, 11, 13, 17, 19):
                for e in range(4):
                    for c in (-q**(2**e), q**(2**e)):
                        if c == 2:
                            continue
                        for d in (1, 2, 3, 4, 5, 6, 8, 9):
                            assert irred((base-c)(X**d)), (n, eps, c, d)
                            tests += 1
    print("Verified", tests, "factorization cases and", patterns, "Frobenius patterns.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
