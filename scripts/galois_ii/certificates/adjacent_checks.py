"""Exact checks in Adjacent Chebyshev combinations and linear Salem--Boyd seeds.

No packages are required. Coefficient lists are in ascending order.
The proof for all degrees does not depend on an extrapolation from this file.
"""
from functools import lru_cache
from math import factorial, prod


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return c


def product(*polys):
    c = [1]
    for b in polys:
        c = mul(c, b)
    return c


def sub(a, b, q=1):
    assert len(a) >= len(b)
    return [v-q*b[i] if i < len(b) else v for i, v in enumerate(a)]


def polynomial(kind, n, a):
    assert kind in 'DEVW' and n >= 1
    f = [2 if kind == 'D' else 1]
    g = [{'D': 0, 'E': 0, 'V': -1, 'W': 1}[kind], 1]
    for _ in range(1, n):
        f, g = g, sub([0]+g, f)
    return sub(g, f, a)


def determinant(A):
    """Fraction-free elimination."""
    n, sign, div = len(A), 1, 1
    assert all(len(r) == n for r in A)
    for k in range(n-1):
        i = next(i for i in range(k, n) if A[i][k])
        if i != k:
            A[i], A[k] = A[k], A[i]
            sign *= -1
        for i in range(k+1, n):
            for j in range(k+1, n):
                A[i][j], rem = divmod(A[k][k]*A[i][j] - A[i][k]*A[k][j], div)
                assert rem == 0
        div = A[k][k]
    return sign*A[-1][-1]


def discriminant(poly):
    n = len(poly)-1
    assert poly[-1] == 1
    deriv = [j*poly[j] for j in range(1, n+1)]
    m = 2*n-1
    A = [[0]*i + f[::-1] + [0]*(m-i-len(f))
         for f in (poly, deriv) for i in range(m+1-len(f))]
    return (-1)**(n*(n-1)//2)*determinant(A)


def power_sums(f, limit):
    """Successive Newton identities for the power sums."""
    n = len(f)-1
    assert f[-1] == 1
    s = [n]
    for k in range(1, limit+1):
        c = k*f[n-k] if k <= n else 0
        s.append(-c-sum(f[n-j]*s[k-j] for j in range(1, min(n, k-1)+1)))
    return s


def compositions(k, b):
    if b == 1:
        yield (k,)
    else:
        for i in range(k+1):
            for tail in compositions(k-i, b-1):
                yield (i,) + tail


def cycles(f):
    """Power sums of edge sums of all undirected pentagons."""
    p = power_sums(f, 24)

    @lru_cache(None)
    def distinct(a):
        if not a:
            return 1
        ans = p[a[-1]]*distinct(a[:-1])
        for i in range(len(a)-1):
            ans -= distinct(tuple(sorted(a[:i] + (a[i]+a[-1],) + a[i+1:-1])))
        return ans

    for k in range(13):
        total = 0
        for u in compositions(k, 5):
            coeff = factorial(k)//prod(factorial(x) for x in u)
            total += coeff*distinct(tuple(sorted(u[i-1]+u[i] for i in range(5))))
        assert total % 10 == 0
        yield total//10


def verify():
    if not __debug__:
        raise SystemExit("Run Python without -O or -OO")
    f = polynomial('V', 3, 2)
    assert f == [3, 0, -3, 1] and discriminant(f) == 81
    assert sum(c*2**i for i, c in enumerate(f)) == -1
    assert sum(c*(-2)**i for i, c in enumerate(f)) == -17
    g = polynomial('E', 4, 2)
    assert g == [1, 4, -3, -2, 1] and discriminant(g) == 4752
    e, d, c, b, _ = g
    resolvent = [4*c*e-b*b*e-d*d, b*d-4*e, -c, 1]
    assert resolvent == mul([4, 1], [-8, -1, 1])
    assert b*b == 4*(c+4) and 16-4*e == 12
    assert 19**2 < 4752//12 < 20**2
    print("Cyclic cubic and dihedral quartic certificates passed.")

    f = polynomial('W', 5, 11)
    assert f == [-10, 25, 30, -15, -10, 1] and discriminant(f) == 423500**2
    f3 = product([-1, 1], [-1, -1, 1], [-1, 1, 1])
    assert all((x-y)%3 == 0 for x, y in zip(f3, f))
    assert all((x*x+s*x-1)%3 for s in (1, -1) for x in range(3))
    c = product([-20, 1], [35, 1], [193500, 19000, -4375, -400, 10, 1],
                [-21000, -1625, 6625, 1250, 65, 1])
    assert list(cycles(f)) == power_sums(c, 12)
    assert sum(i*v*20**(i-1) for i, v in enumerate(c) if i) != 0
    print("Dihedral quintic pentagon resolvent and reduction modulo three passed.")


if __name__ == "__main__":
    verify()
