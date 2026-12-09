#!/usr/bin/env python3
"""Verify every finite step in the two complete Taylor-family proofs.

Run from any directory with Python 3 and python-flint installed:
    python scripts/check_taylor_complete.py

The mathematical proof is in content/named-updates/2026-12-09-completions/
taylor-complete.html.  Infinite ranges are established there by explicit
inequalities, not inferred from this program.  This verifier checks:
  * all 319 small Catalan irreducibility certificates;
  * the exact Catalan annulus base and prime products for 320 <= n < 1600;
  * the two finite interval covers and every primality/gcd assertion;
  * every low-degree Frobenius cycle certificate;
  * the rational constants and logarithm enclosures in the analytic bridge.

Factor degrees are recomputed by squarefree decomposition and distinct-degree
gcds with X^(p^j)-X.  The verifier does not call a polynomial factorization or
Galois-group routine.  Certificate generation used a separate factorization
algorithm; no generated factorization is assumed here.

All-degree source attribution: S. Seki, arXiv:2609.10526v1, and
K.-H. Nguyen-Dang, Hexagon 2610.00527v3, Theorems D and E.  The finite prime
tables and Catalan Frobenius witnesses come from the latter manuscript.
The explicit irreducibility completion and the simpler central-binomial
witnesses in degrees 10, 12, 24 were recomputed for this atlas review.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations
import json
from math import comb, gcd, isqrt
from pathlib import Path

try:
    from flint import nmod_poly
except ImportError as exc:
    raise SystemExit("This exact verifier requires the python-flint package.") from exc


ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = ROOT / "content/named-updates/2026-12-09-completions/taylor-finite-certificates.json"


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def monic(f):
    if f.degree() < 0:
        return f
    return f * pow(int(f[f.degree()]), -1, int(f.modulus()))


def squarefree_parts(f, p):
    """Return (squarefree polynomial, root multiplicity) in characteristic p."""
    f = monic(f)
    if f.degree() <= 0:
        return []
    c = monic(f.gcd(f.derivative()))
    w = f // c
    result = []
    multiplicity = 1
    while w.degree() > 0:
        y = monic(w.gcd(c))
        z = w // y
        if z.degree() > 0:
            result.append((z, multiplicity))
        w = y
        c = c // y
        multiplicity += 1
    if c.degree() > 0:
        assert all(int(c[i]) == 0 for i in range(c.degree() + 1) if i % p)
        root = nmod_poly([int(c[i]) for i in range(0, c.degree() + 1, p)], p)
        result.extend((g, e * p) for g, e in squarefree_parts(root, p))
    assert sum(g.degree() * e for g, e in result) == f.degree()
    return result


def factor_degree_counts(coefficients, p):
    """Exact irreducible factor-degree multiplicities, without factoring."""
    assert prime(p)
    f = nmod_poly([int(c) % p for c in coefficients], p)
    assert f.degree() == len(coefficients) - 1, "Reduction lost the leading term"
    squarefree = f.gcd(f.derivative()).degree() == 0
    degrees = Counter()
    x = nmod_poly([0, 1], p)
    for rem, multiplicity in squarefree_parts(f, p):
        h = x % rem
        d = 1
        while 2 * d <= rem.degree():
            h = pow(h, p, rem)
            g = monic(rem.gcd(h - x))
            if g.degree() > 0:
                assert g.degree() % d == 0
                degrees[d] += multiplicity * (g.degree() // d)
                rem = rem // g
                if rem.degree() <= 0:
                    break
                h %= rem
            d += 1
        if rem.degree() > 0:
            degrees[rem.degree()] += multiplicity
    assert sum(d * m for d, m in degrees.items()) == f.degree()
    return degrees, squarefree


def catalans(n):
    return [comb(2 * j, j) // (j + 1) for j in range(n + 1)]


def possible_degrees(degrees, n):
    bits = 1
    for d, count in degrees.items():
        for _ in range(count):
            bits |= bits << d
    return {d for d in range(1, n) if bits >> d & 1}


def check_catalan_irreducibility(data):
    rows = data["catalanIrreducibility"]
    assert [row["n"] for row in rows] == list(range(1, 320))
    witnesses = 0
    for row in rows:
        n = row["n"]
        coefficients = catalans(n)[::-1]  # Q_n = X^n P_n(1/X), monic.
        possible = set(range(1, n))
        for witness in row["witnesses"]:
            degrees, _ = factor_degree_counts(coefficients, witness["prime"])
            assert sorted(degrees.items()) == [tuple(v) for v in witness["degrees"]], (n, witness)
            possible &= possible_degrees(degrees, n)
            witnesses += 1
        assert not possible, (n, possible)
    return witnesses


def check_catalan_annulus_and_products():
    n = 320
    c = catalans(n + 1)
    # Multiply Delta_320 < 4 c_320 by 8^321: this is an integer comparison.
    numerator = 31 ** (n + 1)
    numerator += sum((4 * c[n - j] - c[n - j + 1]) * 31**j * 8 ** (n + 1 - j)
                     for j in range(1, n + 1))
    assert numerator < 4 * c[n] * 8 ** (n + 1)
    assert Q(31, 8) * (8 - Q(641, 161)) < 4 * Q(641, 161)

    limit = 2 * 1599
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p:limit + 1:p] = b"\x00" * ((limit - p * p) // p + 1)
    primorial = [1] * (limit + 1)
    for k in range(2, limit + 1):
        primorial[k] = primorial[k - 1] * (k if sieve[k] else 1)
    for n in range(320, 1600):
        product = primorial[2 * n] // primorial[n + 1]
        assert product**5 > 2 ** (6 * n), n
    # The elementary comparison needed in the resultant step starts at 320.
    assert (3 * 320 * 321)**5 < 2 ** (6 * 320)


def check_interval_cover(rows, first, last, kind):
    end = first - 1
    for row in sorted(rows, key=lambda r: r["from"]):
        u, v, primes = row["from"], row["through"], row["primes"]
        assert u <= v and u <= end + 1
        assert len(set(primes)) == len(primes) and all(prime(p) for p in primes)
        indices = [(p - 1) // 2 for p in primes]
        if kind == "central":
            assert u > 64 and u > max(indices)
            assert (u - max(indices))**2 > u
            assert v < 2 * min(indices)
            assert all(gcd(a, b) == 1 for a, b in combinations(indices, 2))
        elif kind == "catalan":
            assert min(primes) > v + 1 and 3 * max(primes) <= 4 * u
            assert reduce(gcd, indices) == 1
            assert {p % 4 for p in primes} == {1, 3}
        else:
            raise AssertionError(kind)
        end = max(end, v)
    assert end >= last


def check_small_groups(data):
    covered = set()
    for u, v, p in data["centralSmallCycleIntervals"]:
        assert prime(p)
        j = (p - 1) // 2
        for n in range(u, v + 1):
            assert n + 1 < p <= 2 * n - 3
            assert gcd(n, j) == 1 and n / 2 < j < n - 1
            covered.add(n)
    assert set(range(5, 65)) - {6, 10, 12, 24} <= covered
    for row in data["centralSmallFrobenius"]:
        n, p = row["n"], row["prime"]
        counts, squarefree = factor_degree_counts([comb(2 * j, j) for j in range(n + 1)], p)
        assert squarefree and counts == Counter(row["degrees"])
        if n == 6:
            assert counts[2] == 1 and all(d == 2 or d % 2 for d in counts)
        else:
            assert counts[3] == 1 and all(d == 3 or d % 3 for d in counts)
        assert prime(2 * n - 1)  # Supplies the (n-1)-cycle and primitivity.
    for row in data["catalanSmallFrobenius"]:
        n = row["n"]
        coefficients = catalans(n)[::-1]
        counts, squarefree = factor_degree_counts(coefficients, row["longPrime"])
        assert squarefree and counts == Counter([1, n - 1])
        counts, squarefree = factor_degree_counts(coefficients, row["transpositionPrime"])
        assert squarefree and counts == Counter(row["degrees"])
        assert counts[2] == 1 and all(d == 2 or d % 2 for d in counts)
    assert [r["n"] for r in data["catalanSmallFrobenius"]] == list(range(3, 33))


def logarithm_bounds(x, terms=24):
    """Rational enclosures, using the convergent atanh series after scaling."""
    x = Q(x)
    assert x >= 1

    def one_to_two(y):
        z = (y - 1) / (y + 1)
        lower = 2 * sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), Q(0))
        error = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z*z))
        return lower, lower + error

    exponent = 0
    while x >= 2:
        x /= 2
        exponent += 1
    lo, hi = one_to_two(x)
    lo2, hi2 = one_to_two(Q(2))
    return lo + exponent * lo2, hi + exponent * hi2


def check_analytic_constants():
    for x, lower, upper in [(10**6, Q(138, 10), Q(14)),
                            (16384, Q(9), Q(10)),
                            (2, Q(0), Q(7, 10)),
                            (240, Q(0), Q(549, 100)),
                            (4800, Q(0), Q(848, 100)),
                            (48, Q(0), Q(388, 100)),
                            (Q(7, 4), Q(0), Q(56, 100)),
                            (Q(4, 3), Q(0), Q(3, 10))]:
        lo, hi = logarithm_bounds(x)
        assert lower < lo and hi < upper, (x, lower, lo, hi, upper)

    # Central-binomial large-degree prime count and exclusion constants.
    assert Q(4144, 1000)**2 * Q(7, 4) < Q(55, 10)**2
    assert Q(1, 16) - Q(55, 10) / 1000 == Q(57, 1000)
    assert Q(1, 16) - Q(399, 100000) > Q(57, 1000)
    assert Q(57, 1000) * Q(345, 359) > Q(547, 10000)
    L = Q(138, 10)
    assert L / (32 * (L - Q(549, 100))) < Q(52, 1000)
    assert L / (48 * (L - Q(848, 100))) < Q(541, 10000)
    assert L / (96 * (L / 2 - Q(388, 100))) < Q(48, 1000)
    assert Q(14, 48000) + Q(14, 10**6) < Q(31, 100000)
    assert Q(541, 10000) + Q(31, 100000) < Q(547, 10000)

    # Catalan residue-class estimates, density bound and prime-product bound.
    assert Q(4144, 1000)**2 * Q(4, 3) < Q(24, 5)**2
    assert Q(1000, 6) - Q(1, 2) - 5 * 32 > 0
    assert Q(1, 6) - Q(608, 100000) > 0
    assert Q(30, 31) * (Q(1, 3) - Q(1, 16384) - Q(3, 80)) == Q(72689, 253952)
    assert Q(72689, 253952) > Q(2, 7)
    assert Q(5, 18) < Q(2, 7)
    assert 16384**2 > 40**5
    assert 10 * (Q(1, 40) + Q(1, 16384)) == Q(2053, 8192) < Q(2, 7)
    assert Q(4144, 1000)**2 * 2 < 36
    assert 1 - Q(1, 1600) - Q(6, 40) > Q(84, 100)
    assert 1 - Q(1, 1600) - Q(852, 10**6) > Q(84, 100)
    # Nagura's three-prime interval and integer size comparison at n >= 33.
    assert Q(216, 125) * 34 < 66
    assert 34**3 > 5 * 33**2 + 33


def main():
    data = json.loads(CERTIFICATE.read_text())
    witnesses = check_catalan_irreducibility(data)
    check_catalan_annulus_and_products()
    check_interval_cover(data["centralPrimeIntervals"], 65, 10**6, "central")
    check_interval_cover(data["catalanPrimeIntervals"], 33, 16384, "catalan")
    check_small_groups(data)
    check_analytic_constants()
    print(f"Verified Catalan irreducibility in all 319 initial degrees using {witnesses} exact modular witnesses.")
    print("Verified the exact annulus base and all 1,280 prime-product comparisons for degrees 320–1599.")
    print("Verified both prime interval covers, every small-degree Frobenius witness, and all analytic constants.")
    print("All finite steps of the complete central-binomial and Catalan proofs passed.")


if __name__ == "__main__":
    main()
