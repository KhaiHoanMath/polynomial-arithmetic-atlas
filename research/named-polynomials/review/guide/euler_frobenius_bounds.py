"""Verify the rational bounds in the Euler–Frobenius real-root argument."""

from fractions import Fraction as F
from math import factorial


def exponential_upper(x, degree=16):
    """Bound exp(x) above by a Taylor polynomial and its geometric tail."""
    assert 0 <= x < degree + 2
    partial = sum(x**k / factorial(k) for k in range(degree + 1))
    first_omitted = x ** (degree + 1) / factorial(degree + 1)
    return partial + first_omitted / (1 - x / (degree + 2))


def negative_exponential_upper(x, degree=16):
    """Invert a lower Taylor bound for exp(x)."""
    return 1 / sum(x**k / factorial(k) for k in range(degree + 1))


def verify():
    start = 1500
    assert 38**2 < start
    assert 2 / (1 + F(2, 38)) > F(9, 5)
    left = negative_exponential_upper(F(2))
    right = negative_exponential_upper(F(9, 5))
    assert left / (1 - left) + right / (1 - right) < F(36, 100)
    assert F(36, 100) + F(94, 100)**start < 1

    # The two elementary inequalities 3.14 < pi and pi^2 < 10 suffice.
    quadratic = 4 * (1 + F(1, start))**2 + F(10, start)
    assert quadratic < F(42, 10)
    assert F(42, 10) / (2 * F(314, 100)**2) < F(22, 100)
    assert 6 * 38 < 38**2 and exponential_upper(F(1, 2)) < 2
    assert 2 * (1 + F(1, start)) < 3 and F(18, 38) < F(1, 2)
    assert F(3 * start, 2**start) < F(1, 100)

    disk_radius = F(5, 4)
    for a, j in ((F(1, 3), 2), (F(5, 8), 3)):
        s = j - a
        assert a / s * exponential_upper(1 + a / s) < F(94, 100)
        scale = s / a
        for ell in (*range(1, j), j + 1):
            # Take the j-th power to eliminate the radical in the ratio.
            ratio_power = ((ell - a) / a)**j / scale**ell
            assert ratio_power < F(93, 100)**j
        consecutive_ratio_power = (1 + 1 / (j + 1 - a))**j / scale
        assert consecutive_ratio_power < F(85, 100)**j
        head = sum(disk_radius**ell for ell in range(1, j))
        tail = disk_radius ** (j + 1) / (1 - disk_radius * F(85, 100)**start)
        assert head + tail < 15
        assert disk_radius**j < scale**start
    assert 15 * F(93, 100)**start < F(1, 4)


if __name__ == "__main__":
    verify()
    print("All rational bounds for the analytic argument verified")
