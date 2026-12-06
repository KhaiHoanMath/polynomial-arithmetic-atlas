import json, math, sys
from flint import fmpz_poly, nmod_poly
from atlas4_meixcert import ddf, primes_up_to
from atlas4_yvcert import cycle_data, elementary_profile, johnson, sum_mask

X = fmpz_poly([0, 1])


def traces(mx):
    for n in range(4, mx + 1):
        f = (n - 1) * (X ** (n + 1) - 1) - (n + 1) * (X**n - X)
        g, rem = divmod(f, (X - 1) ** 3 * ((X + 1) if n % 2 else 1))
        assert not rem
        d = g.degree() // 2
        u, v = fmpz_poly([2]), X
        R = fmpz_poly([g[d]])
        for j in range(1, d + 1):
            R += g[d + j] * v
            u, v = v, X * v - u
        assert R.degree() == d
        yield n, R


if __name__ == "__main__":
    for n, R in traces(int(sys.argv[1])):
        D = int(R.discriminant())
        N = int(R(2) * R(-2))
        d = R.degree()
        sq = lambda a: a >= 0 and math.isqrt(a) ** 2 == a
        small = ""
        if n <= 10:
            small = str(R)
        print(n, d, "disc-sq", sq(D), "N-sq", sq(N), "N/disc", sq(D * N), small)
