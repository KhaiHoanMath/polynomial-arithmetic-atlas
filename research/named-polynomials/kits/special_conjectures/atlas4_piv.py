"""Monic physicists' Hermite Wronskians, variable z=2*x, via the Jacobi Wronskian identity."""

from functools import lru_cache
from flint import fmpz_poly
import sys, math

X = fmpz_poly([0, 1])


@lru_cache(maxsize=10000)
def H(n):
    if n == 0:
        return fmpz_poly([1])
    if n == 1:
        return X
    return X * H(n - 1) - 2 * (n - 1) * H(n - 2)


@lru_cache(maxsize=10000)
def wr(seq):
    if not seq:
        return fmpz_poly([1])
    if len(seq) == 1:
        return H(seq[0])
    a, b = wr(seq[:-1]), wr(seq[1:])
    num = a * b.derivative() - a.derivative() * b
    den = (b.degree() - a.degree()) * wr(seq[1:-1])
    F, rem = divmod(num, den)
    assert not rem and F[F.degree()] == 1
    return F


def objects(fam, M):
    for m in range(0 if fam == "Okamoto" else 1, M + 1):
        for n in range(0 if fam == "Okamoto" else 1, M + 1):
            seq = (
                tuple(
                    sorted(
                        [1 + 3 * j for j in range(m)] + [2 + 3 * j for j in range(n)]
                    )
                )
                if fam == "Okamoto"
                else tuple(range(m, m + n))
            )
            F = wr(seq)
            r = next(i for i, a in enumerate(F.coeffs()) if a)
            e = 0
            for i, a in enumerate(F.coeffs()):
                if a:
                    e = math.gcd(e, i - r)
            if e:
                f = fmpz_poly(F.coeffs()[r::e])
            else:
                f = fmpz_poly([1])
            yield m, n, r, e, f


if __name__ == "__main__":
    for fam in ("Hermite", "Okamoto"):
        from collections import Counter

        counts = Counter()
        for m, n, r, e, f in objects(fam, int(sys.argv[1])):
            D = int(f.discriminant()) if f.degree() >= 2 else 1
            factors = f.factor()[1]
            if len(factors) > 1 or any(k > 1 for h, k in factors):
                print(
                    fam,
                    m,
                    n,
                    r,
                    e,
                    "reducible",
                    [(h.degree(), k) for h, k in factors],
                    flush=True,
                )
            counts[(e, bool(D >= 0 and math.isqrt(D) ** 2 == D))] += 1
        print(fam, "types", counts, flush=True)
