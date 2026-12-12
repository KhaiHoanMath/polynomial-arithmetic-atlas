"""Independent checks of the normalization and small exceptional degrees.

Use exact integer arithmetic, with python-flint for resultants and
polynomial arithmetic. This is separate from the larger block sieve.
"""
from itertools import combinations
from math import gcd, isqrt, prod
from flint import fmpz_poly

X = fmpz_poly([0, 1])


def primes(bound):
    for n in range(2, bound+1):
        if all(n % p for p in range(2, isqrt(n)+1)):
            yield n


def disc(f):
    n = f.degree()
    assert f.leading_coefficient() == 1
    return (-1)**(n*(n-1)//2) * int(f.resultant(f.derivative()))


def conduct(c):
    # The nontrivial square class of c has a quadratic field of
    # conductor |D| with D its fundamental discriminant.
    for i in range(2, isqrt(abs(c))+1):
        while c % (i*i) == 0:
            c //= i*i
    assert c != 1
    return abs(c) if c % 4 == 1 else 4*abs(c)


def degrees():
    small = {}
    for p, q, r in combinations(primes(43), 3):
        if q*r >= 130:
            continue
        lam = gcd(p-1, q-1, r-1)
        d = (p*q*r-1)//lam
        if d <= 130:
            small.setdefault(d, []).append((p,q,r))
    assert sorted(small) == [29, 41, 52, 65, 69, 77, 82, 97, 101, 109, 113, 115, 127, 129]
    assert small[52] == [(3,5,7)]
    assert gcd(2*5616, 5) == 1
    print("Verified", len(small), "small degrees and the degree-52 exclusion.")


def normalized_polynomials():
    count = checks = 0
    for size in range(1, 5):
        for support in combinations(primes(97), size):
            m = prod(support)
            if m > 100:
                continue
            lam = gcd(*(p-1 for p in support))
            folded = sum((-1)**e*prod(s)*X**((m-prod(s))//lam)
                         for e in range(size+1)
                         for s in combinations(support, e))
            P = sum((-1)**e*X**(m//prod(s))
                    for e in range(size+1)
                    for s in combinations(support, e))
            for u in [1,2,3,4]:
                w = lam*u
                reciprocal = fmpz_poly(folded.coeffs()[::-1])
                assert P(X**u).derivative() == (-1)**size*u*X**(u-1)*reciprocal(X**w)
                for t in [-2,-1,0,1,2]:
                    left = disc(P(X**u)-t)
                    right = u**(m*u)*t**(u-1)*disc(P-t)**u
                    assert abs(left) == abs(right)
                    checks += 1
            count += 1
            if m == 6:
                delta = disc(folded)
                assert delta == -16*27*37087
                assert all(37087 % d for d in range(2, 193))
                assert [conduct(c) for c in [delta, -6, -6*delta]] == [12*37087, 24, 8*37087]
    print("Verified", count, "squarefree supports and", checks, "level discriminant identities.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    degrees()
    normalized_polynomials()
