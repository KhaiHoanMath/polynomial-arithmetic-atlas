"""Exact, standard-library checks accompanying the Shareshian--Wachs proof.

The two finite reductions in the proof are checked first. The independent
series checks are supplementary. Run with Python 3.10+.
"""

from math import comb


def mul(a, b, length):
    out = [0] * length
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:length - i]):
                out[i + j] += x * y
    return out


def traces(f, n, derangement):
    """Convert from the (1+T) basis. The result has not been divided by (-q)^i."""
    shift = int(derangement)
    N = n-shift
    m = (N-1)//2
    p = [row.copy() for row in f]
    out = []
    for i in range(m+1):
        c = p[i+shift].copy()
        out.append(c)
        d = N-1-2*i
        for j in range(d+1):
            u = comb(d, j)
            row = p[i+j+shift]
            for k, v in enumerate(c):
                row[k] -= u*v
    assert not any(any(row) for row in p)
    return out


def exact_finite(n, q, p):
    """Use only the elementary recurrence modulo p at the indicated q."""
    gaussian = [1]
    J = [[1]]
    for d in range(1, n+1):
        gaussian = [1]+[(gaussian[j]+pow(q, d-j, p)*gaussian[j-1]) % p
                        for j in range(1,d)]+[1]
        f = [0]*(d+1)
        for j in range(2, d+1):
            for k, c in enumerate(J[d-j]):
                for h in range(1, j):
                    f[h+k] += c*gaussian[j]
        J.append([v % p for v in f])
    f = J[n]
    out = []
    for i in range(n//2):
        c = f[i+1]
        out.append(c*pow(-q, -i, p) % p)
        d = n-2-2*i
        for j in range(d+1):
            f[i+1+j] = (f[i+1+j]-c*comb(d, j)) % p
    assert not any(f)
    return out


def remainder(f, exponent, p):
    """Remainder of x^exponent - x, in ascending degree order, f descending."""
    g = [0]*exponent+[1]
    g[1] = -1
    while len(g) >= len(f):
        c = g.pop()
        for i, v in enumerate(f[1:]):
            g[-1-i] = (g[-1-i]-v*c) % p
    return g


def small_cases():
    cubic = exact_finite(9,2,3)
    quintic = exact_finite(13,4,5)
    assert cubic == [1,1,2,1] and quintic == [1,4,1,1,0,1]
    assert all(sum(c*a**i for i,c in enumerate(cubic[::-1])) % 3 for a in range(3))
    assert remainder(quintic,25,5) == [0,0,0,3,2]
    assert quintic[-1] and sum(quintic) % 5
    print("Both finite reductions and their irreducibility checks passed.")


def U(n):
    a = [0]*(n+1)
    for j in range(n//2+1):
        a[n-2*j] = (-1)**j*comb(n-j, j)
    return a


def low_order(n, derangement, f, factorial):
    N = n-int(derangement)
    m = (N-1)//2
    delta = int(N % 2 == 0)
    b = 1+int(derangement)
    rows = traces(f, n, derangement)
    p = [[0]*(m+1) for _ in range(4)]
    for i, c in enumerate(rows):
        assert not any(c[:i])
        for j in range(4):
            p[j][m-i] = (-1)**i*c[i+j] - sum(factorial[k]*p[j-k][m-i]
                                               for k in range(1, j+1))
    assert p[0] == U(N-1)[delta::2]
    w = [0]*(m+1)
    for j, v in enumerate(U(N-2)):
        if not v:
            continue
        k = (j+1-delta)//2
        w[k] -= (b+j)*v
        if j:
            w[k-1] += j*v
    assert w == p[1], (n, derangement)
    if derangement and n % 2:
        K = N//2
        assert all(not v % 2 for v in p[1])
        assert all(not v % 2 for i,c in enumerate(rows) if i % 2 for v in c)
        v = U(K-2)
        check3 = [0]+v
        check2 = check3.copy()
        for i, c in enumerate(v):
            if i:
                check2[i-1] += i*c
                check2[i+1] += i*c
        assert all((a-b) % 2 == 0 for a,b in zip(p[2],check2))
        assert all((a-b) % 2 == 0 for a,b in zip(p[3],check3))


def test_series(limit):
    length = (limit-1)//2+4
    zero = [0]*length
    one = [1]+zero[1:]
    gaussian = [one]
    factorial = one
    E, J = [[one]], [[one]]
    for n in range(1,limit+1):
        gaussian = [one]+[
            [a+b for a,b in zip(gaussian[j],[0]*(n-j)+gaussian[j-1])]
            for j in range(1,n)]+[one]
        factorial = mul(factorial, [1]*n, length)
        for is_j, family in [(False,E),(True,J)]:
            f = [[0]*length for _ in range(n+1)]
            if not is_j:
                f[0][0] = 1
            for i in range(2,n+1):
                for k, row in enumerate(family[n-i]):
                    part = mul(gaussian[i],row,length)
                    for h in range(1,i):
                        f[k+h] = [a+b for a,b in zip(f[k+h],part)]
            family.append(f)
            if n-int(is_j)>=3:
                low_order(n,is_j,f,factorial)
    print("The Chebyshev, first-correction and dyadic expansions agree through n =",limit)


def dyadic_node():
    for h in range(2,10):
        K=2**h
        valuations=[]
        for j in range(K):
            c=comb(K+j,2*j+1)
            valuation=(c & -c).bit_length()-1
            assert valuation == h-j.bit_count()
            valuations.append(2*valuation+j)
        assert min(valuations) == 2*h-1
        assert [j for j,v in enumerate(valuations) if v==2*h-1] == [1,3]
    print("The two initial terms at the dyadic node agree for h = 2 through 9.")


if __name__ == "__main__":
    small_cases()
    test_series(30)
    dyadic_node()
