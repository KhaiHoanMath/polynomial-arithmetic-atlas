#!/usr/bin/env python3
"""Exact rational checks for the constants in cube-root-analytic-prime-supply.md.

The source inputs are the stated Ramaré–Rumely and Brun–Titchmarsh theorems;
this script checks their numerical specialization, not those primary theorems.
"""

from fractions import Fraction as F


def log_unit_bounds(x, terms=40):
    """Bounds for log(x), 1 <= x <= 2, from the positive atanh series."""
    assert F(1) <= x <= F(2)
    z = (x - 1) / (x + 1)
    z2 = z * z
    power = z
    partial = F(0)
    for k in range(terms):
        partial += 2 * power / (2 * k + 1)
        power *= z2
    error = 2 * power / ((2 * terms + 1) * (1 - z2))
    return partial, partial + error


def log_bounds(x):
    x = F(x)
    assert x >= 1
    exponent = 0
    while x >= 2:
        exponent += 1
        x /= 2
    a, b = log_unit_bounds(x)
    c, d = log_unit_bounds(F(2))
    return a + exponent * c, b + exponent * d


def main():
    lower_L, upper_L = log_bounds(10**9)
    assert lower_L > F('20.7') and upper_L < 21
    for x, bound in ((F(21, 16), '0.272'), (480, '6.18'),
                     (9600, '9.17'), (96, '4.57')):
        assert log_bounds(x)[1] < F(bound), (x, bound)
    assert 31600**2 < 10**9
    assert F('4.144')**2 * F(21, 16) < F('4.75')**2
    assert F(1, 32) - F('4.75') / 31600 > F('0.0298')
    assert F(1, 32) - F(7, 16) * F('0.003228') == F('0.02983775')
    assert F('0.02983775') > F('0.0298')
    assert F('0.0298') * F('20.7') / (F('20.7') + F('0.272')) > F('0.0294')
    assert F('20.7') / (64 * (F('20.7') - F('6.18'))) < F('0.0223')
    assert F('20.7') / (96 * (F('20.7') - F('9.17'))) < F('0.0188')
    assert F('20.7') / (192 * (F('20.7') / 2 - F('4.57'))) < F('0.0187')
    assert F(21, 96 * 31600) + F(21, 10**9) < F('0.000007')
    assert F('0.0223') + F('0.000007') < F('0.0294')
    assert F(10**9) * (F(1, 8) - F(1, 31600)) > F(1, 3)
    print('All exact cube-root analytic constant checks passed.')


if __name__ == '__main__':
    main()
