"""Factor primitive division polynomials and compare the all-index criterion.

Requires Python 3.10+ and python-flint 0.9.0. The defining polynomials are
built from the ordinary Weierstrass recurrences; no torsion matrices are
used to decide their actual irreducibility.
"""
import json
from functools import cache
from math import gcd, lcm
from pathlib import Path

from flint import nmod_poly


def prime(n):
    return n >= 2 and all(n % i for i in range(2, int(n**0.5) + 1))


def primitive_quadratic(t, Q, ell):
    # Compute powers of the residue class x in F_ell[x]/(x^2-tx+Q).
    # Order ell^2-1 itself forces this algebra to be the quadratic field.
    a, b = 1, 0
    for j in range(1, ell*ell):
        a, b = (-b*Q) % ell, (a+b*t) % ell
        if (a, b) == (1, 0):
            return j == ell*ell-1
    return False


def criterion(t, Q, n):
    if prime(n):
        return primitive_quadratic(t, Q, n)
    if n == 4:
        return Q % 4 == 3 and t % 2 == 1
    if n == 6:
        return Q % 6 == 5 and gcd(t, 6) == 1
    return False


def primitive_polynomials(p, A, B, limit):
    x = nmod_poly([0, 1], p)
    cubic = x**3 + A*x + B
    two_y_fourth = 16*cubic**2

    @cache
    def division(n):
        if n == 1 or n == 2:
            return nmod_poly([1], p)
        if n == 3:
            return 3*x**4 + 6*A*x**2 + 12*B*x - A**2
        if n == 4:
            return 2*(x**6 + 5*A*x**4 + 20*B*x**3 - 5*A**2*x**2
                      - 4*A*B*x - 8*B**2 - A**3)
        m = n // 2
        if n % 2 == 0:
            return division(m)*(division(m+2)*division(m-1)**2
                                - division(m-2)*division(m+1)**2)
        first = division(m+2)*division(m)**3
        second = division(m-1)*division(m+1)**3
        return first-two_y_fourth*second if m % 2 else two_y_fourth*first-second

    exact = {2: cubic}
    for n in range(3, limit + 1):
        if n % p == 0:
            continue
        f = division(n)
        for d in range(3, n):
            if n % d == 0:
                f, rem = divmod(f, exact[d])
                assert not rem
        exact[n] = f * pow(int(f.leading_coefficient()), -1, p)
    return exact


def point_trace(p, A, B):
    squares = [sum(y*y % p == x for y in range(p)) for x in range(p)]
    return p - sum(squares[(x**3 + A*x+B) % p] for x in range(p))


def check(p, limit, maximum):
    data = []
    for A in range(p):
        for B in range(p):
            if (4*A**3+27*B*B) % p == 0:
                continue
            t = point_trace(p, A, B)
            result = {}
            for n, f in primitive_polynomials(p, A, B, limit).items():
                factors = f.factor()[1]
                assert all(e == 1 for _, e in factors)
                degrees = sorted(g.degree() for g, _ in factors)
                assert (len(factors) == 1) == criterion(t, p, n), (p, A, B, n, t, degrees)
                result[n] = {'degrees': degrees, 'group_order': lcm(*degrees)}
            data.append(dict(p=p, A=A, B=B, trace=t, results=result))
            if len(data) >= maximum:
                return data
    return data


if __name__ == '__main__':
    # Taking all smooth curves when p=5,7 encounters several exceptional images;
    # the larger-prime samples include generic and exceptional j-invariants.
    data = sum((check(p, 24, min(p*p, 48)) for p in (5, 7, 11, 13, 17, 19, 23)), [])
    Path(__file__).with_name('division-checks.json').write_text(json.dumps(data, separators=(',', ':'))+'\n')
    print(len(data), 'elliptic curves;', sum(len(row['results']) for row in data),
          'primitive polynomials completely factored')
