"""Frobenius certificates for non-linear factors of the two half-parameter Meixner families.
Requires Python 3 and python-flint; verification uses only polynomial gcd and modular powering.
"""

import argparse
import csv
import math
import time
from pathlib import Path

from flint import fmpz_poly, nmod_poly


def primes_up_to(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytes(1 + (limit - p * p) // p)
    return [x for x in range(2, limit + 1) if sieve[x]]


def residuals(beta, maximum):
    x = fmpz_poly([0, 1])
    a, b = fmpz_poly([0]), fmpz_poly([1])
    for n in range(1, maximum + 1):
        a, b = b, (x - (3 * (n - 1) + beta)) * b - 2 * (n - 1) * (n + beta - 2) * a
        factors = []
        if beta == 1 and n % 2:
            factors.append(n)
        if beta == 2:
            factors.append(n + (1 if n % 2 else -1))
            if n in (2, 6):
                factors.append(8 - n)
        f = b
        for root in factors:
            g, rem = divmod(f, x - root)
            assert not rem
            f = g
        yield n, f


def probe(f, p):
    g = nmod_poly([int(a % p) for a in f], p)
    if g.gcd(g.derivative()).degree():
        return []
    return sorted(h.degree() for h, m in g.factor()[1])


def ddf(f, p):
    """For squarefree f, gcd(f,X^(p^j)-X) detects precisely the factors whose degrees divide j."""
    x = nmod_poly([0, 1], p)
    rem = nmod_poly([int(a) % p for a in f], p)
    assert not rem.gcd(rem.derivative()).degree()
    h = x
    ans = []
    k = 0
    while 2 * (k + 1) <= rem.degree():
        k += 1
        h = h.pow_mod(p, rem)
        g = (h - x).gcd(rem)
        if g.degree():
            assert g.degree() % k == 0
            ans.extend([k] * (g.degree() // k))
            rem = rem // g
            if rem.degree() > 0:
                h = h % rem
    if rem.degree() > 0:
        ans.append(rem.degree())
    return sorted(ans)


def matches(d, m):
    return (
        d == [m],
        d == [1, m - 1],
        d.count(2) == 1 and all(i == 2 or i % 2 for i in d),
    )


def search(mmax, prime_limit, destination, betas):
    primes = primes_up_to(prime_limit)
    with destination.open("w", newline="") as handle:
        out = csv.writer(handle)
        out.writerow(["beta", "n", "degree", "p_full", "p_fix", "p_swap", "group"])
        for beta in betas:
            for n, f in residuals(beta, mmax):
                m = f.degree()
                if m < 2:
                    continue
                witnesses = [0, 0, 0]
                exceptional = (beta, n) == (2, 6)
                for p in primes:
                    if p <= n:
                        continue
                    d = probe(f, p)
                    for j, ok in enumerate(matches(d, m)):
                        if ok and not witnesses[j]:
                            witnesses[j] = p
                    if witnesses[0] and (
                        m == 2 or all(witnesses) or exceptional and witnesses[2]
                    ):
                        break
                if m == 2:
                    witnesses[1:] = [0, 0]
                out.writerow(
                    [beta, n, m, *witnesses, "D4" if exceptional else "S" + str(m)]
                )
                handle.flush()
                if not witnesses[0] or (
                    m > 2 and not exceptional and not all(witnesses)
                ):
                    print("missing", beta, n, witnesses, flush=True)
                if n % 10 == 0:
                    print("completed", beta, n, time.strftime("%H:%M:%S"), flush=True)


def verify(path):
    data = list(csv.DictReader(path.open()))
    primes = set(
        primes_up_to(
            max(int(row[key]) for row in data for key in ("p_full", "p_fix", "p_swap"))
        )
    )
    keys = set()
    for beta in {int(row["beta"]) for row in data}:
        local = {int(row["n"]): row for row in data if int(row["beta"]) == beta}
        for n, f in residuals(beta, max(local)):
            if n not in local:
                continue
            row = local[n]
            m = f.degree()
            assert int(row["degree"]) == m
            for j, col in enumerate(["p_full", "p_fix", "p_swap"]):
                if m == 2 and j or (beta, n, j) == (2, 6, 1):
                    continue
                p = int(row[col])
                assert p in primes
                d = ddf(f, p)
                assert matches(d, m)[j], (beta, n, p, d)
            if (beta, n) == (2, 6):
                assert row["group"] == "D4" and f == fmpz_poly(
                    [504, -3750, 775, -50, 1]
                )
                # The cubic 2+2-partition resolvent has the quadratic factor T^2-625T+91734
                A, B, C, D = tuple(reversed(f.coeffs()[:-1]))
                Y = fmpz_poly([0, 1])
                assert Y**3 - B * Y**2 + (A * C - 4 * D) * Y + (
                    4 * B * D - A**2 * D - C**2
                ) == (Y - 150) * (Y**2 - 625 * Y + 91734)
            else:
                assert row["group"] == "S" + str(m)
            keys.add((beta, n))
    assert len(keys) == len(data)
    print("Verified", len(keys), "residuals", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    parser.add_argument("--maximum", type=int, default=40)
    parser.add_argument("--limit", type=int, default=5000)
    parser.add_argument("--betas", type=int, nargs="+", default=[1, 2])
    parser.add_argument("--verify", action="store_true")
    a = parser.parse_args()
    if a.verify:
        verify(a.csv)
    else:
        search(a.maximum, a.limit, a.csv, a.betas)
