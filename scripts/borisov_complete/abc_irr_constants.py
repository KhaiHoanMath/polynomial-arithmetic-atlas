#!/usr/bin/env python3
"""Rational checks of numerical inequalities in Sections 6 and 7.

The proof supplies the monotonicity arguments. This script checks the
numerical endpoints and error budgets. Only the standard library is used.
Run as "python3 abc_irr_constants.py" with assertions enabled.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

if not __debug__:
    raise RuntimeError("Run without -O, so all checks are executed.")


def log_reduced(z):
    """Enclose log(z) for rational 1 <= z <= 2 using the atanh series."""
    assert 1 <= z <= 2
    t = (z - 1) / (z + 1)
    s = 2 * sum(t**j / j for j in range(1, 40, 2))
    return s, s + 2 * t**41 / (41 * (1 - t*t))


@lru_cache(None)
def bounds(z):
    z = Q(z)
    assert z > 0
    if z < 1:
        l, h = bounds(1/z)
        return -h, -l
    k = 0
    while z >= 2:
        k += 1
        z /= 2
    l, h = log_reduced(z)
    a, b = log_reduced(Q(2))
    unit = Q(1, 10**15)
    return (l + k*a)//unit * unit, -((-(h + k*b))//unit) * unit


def lo(z):
    return bounds(z)[0]


def hi(z):
    return bounds(z)[1]


def phi_upper(z):
    # Phi_C increases in C for C <= z and equals z for C >= z.
    c = hi(4)
    return z if z <= c else c*(1 + hi(z/c))


def boundary():
    assert lo(1000) > Q('6.9') and lo(Q(999, 1000)) > -Q('.002')
    assert lo(lo(1999)) > 2
    assert hi(2) + hi(2000)/999 < Q('.71')
    assert 2*hi(1000)/1000 < Q('.014')
    assert hi(1999)/999 < Q('.01')
    # sinh(t) <= t/(1-t^2) for 0 <= t < 1.
    assert 2/(1-Q('.01')**2) < Q('2.01')
    for v, stop in [(2, 3), (3, 7), (4, 12)]:
        assert Q('2.01')*v*hi(v) < stop
    assert lo(5) > Q('1.6') and hi(Q('4.02')) - 1 < Q('.4')
    small = [2, 3, 5, 7]
    first = Q('.04') + sum((Q(p, p*p-1)-Q('.1'))*hi(p) for p in small)
    second = sum((Q(1, p)-Q(1, 8))*hi(p) for p in small)
    assert first < Q('.998446') and second < Q('.644264')

    def H(n, m):
        return m/(n + Q('.71'))*(n + Q('1.998') - 3*m/2) - Q('.014')

    def crossing(n):
        m = 5*n/8 - Q(7, 4)
        return (n+Q('.71'))*(H(n, m) - n/8 - Q('.65'))

    assert H(Q('6.9'), Q('1.6')) > Q('1.32')
    assert crossing(Q('6.9')) == Q(2135761, 1600000)
    assert crossing(Q('16.84')) == Q(3861, 3200)
    # Equalities of polynomials of degree at most two.
    for n in map(Q, (1, 2, 3)):
        assert H(n, (n + Q('.71'))/2) == n/8 + Q('.71875')
        assert crossing(n) == -11*n*n/128 + 8109*n/4000 - Q(856169, 100000)
    print("Section 6 passed, including both local estimates and the crossing.")


def upper_H(x):
    # Upper bound for H(x) using the prime sum through T and the tail
    # from partial summation with theta(t) <= log(4)*t.
    T = 1000
    theta_lower = finite = 0
    for p in range(2, T+1):
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        theta_lower += lo(p)
        k = 1
        while p**(k+1)*x <= 1:
            k += 1
        finite += ((k-1)*x + Q(1, p**k*(p-1)))*hi(p)
    tail = (2*hi(4)-theta_lower/T)/(T-1)
    return finite + tail


def large():
    eps = Q('0.000001')
    j = Q(1, 10**100)  # e^(-1000) < j
    assert 100*hi(10) < 1000 and 3000*j < eps
    assert hi(9)+2000*j < Q('2.2') and 2*hi(3) < Q('2.2')
    assert lo(8) > 2  # 1 + exp(2) < 9
    for x, limit in [('.5', '.756194'), ('.008', '.221942'), ('.0027', '.129057')]:
        assert upper_H(Q(x)) < Q(limit)
    # Compare each affine lower bound with Phi(c*z) + h at z=z0.
    # The derivative of Phi(c*z) for z>=z0 is log(4)/z here.
    cases = [
        ('8', '.928', '2.243', '1.5', '.757', '.0457'),
        ('48', '.25', '3.423', '1.5', '.757', '.9577'),
        ('3.5', '1', '.90', '.55', '.223', '.5355'),
        ('2.7', '.956', '.000001', '1.022', '.223', '.0176'),
    ]
    for row in cases:
        z, slope, intercept, c, h, margin = map(Q, row)
        assert c*z > hi(4) and slope*z > hi(4)
        assert slope*z - intercept - phi_upper(c*z) - h > margin
    for x, cost in [('.048', '2.243'), ('.5', '3.423')]:
        t = Q(x)
        assert t*hi(2) + Q('3.5')*t**2 + Q('2.2') + eps < Q(cost)
    k = Q('20.4')
    assert 1 + (k + Q('1.1'))/1000 < Q('1.022')

    # beta >= 0.03
    assert Q(4, 3) > hi(3)
    assert Q(100, 97)*hi(Q(197, 3)) < Q('4.32')
    assert lo(Q('6.52')) - Q('3.26') > -Q('1.39')
    assert lo(Q('.03')*Q('.97')) > -Q('3.54')
    x = Q('.008')
    t = Q('4.32')*x
    assert 2*t/(1-t*t) < 1
    assert 2*k + hi(k/lo(2)) < 50
    assert lo(2) - x*Q('6.52')/2 > 0
    assert Q('1.77')*x + (x+j)*k + t/2 + Q('.695') + eps < Q('.90')
    x = Q('.0035')
    gap = Q('4.32')*x
    assert -hi(gap) - gap > Q('4.17')
    assert Q('4.17') - (x+2*j)*k - Q('1.39') - eps > Q('2.70')

    # beta < 0.03
    assert (1+hi(2)/1000)/Q('.97') < Q('1.032')
    assert lo(Q('.97')) > -Q('.031')
    assert (1-Q('.031')/1000 - Q('1.032')*Q('.008')
            - Q('.004')*Q('1.007') - Q('.03')*Q('1.032')) > Q('.956')
    x = Q('.0027')
    m = Q('2.79')
    assert Q('1.032')*Q('2.7') < m and -hi(Q('.06')) > m
    assert x*Q('2.2') < Q('.06')
    assert Q('.97')*Q('.06')/x - hi(2) > Q('20.8') > 9*hi(10)
    tiny = Q(1, 10**9)
    assert tiny*m + x*hi(2) < Q('.0019')
    err = Q('.0019') + x*(Q('.031')+m) + x*Q('2.7')*Q('1.007')/2 + tiny*m + eps
    assert err < Q('.013189')
    term = 8/(3*lo(3)) * (m-lo(2)+Q('4.4')*tiny)
    assert x*(hi(4) + 4*m + hi(term)) < Q('.038269')
    assert min(lo(u+1)-phi_upper(hi(u)) for u in range(2, 7)) > Q('.19855')
    assert 6*lo(6) > 7*hi(4)
    print("Section 7 passed, including the three H bounds and all four comparisons.")


if __name__ == "__main__":
    boundary()
    large()
