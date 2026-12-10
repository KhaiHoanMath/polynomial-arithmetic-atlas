"""Exact rational certificates for the numerical inequalities in b1_analytic.tex."""
from fractions import Fraction as F
from functools import lru_cache


def unitlog(q, steps=28):
    """Return rational lower/upper enclosures of log(q), 1<=q<=2."""
    q = F(q)
    assert 1 <= q <= 2
    t = (q - 1) / (q + 1)
    lo = 2 * sum(t ** (2 * j + 1) / (2 * j + 1) for j in range(steps))
    tail = 2 * t ** (2 * steps + 1) / ((2 * steps + 1) * (1 - t * t))
    return lo, lo + tail


@lru_cache(None)
def log(q):
    q = F(q)
    assert q >= 1
    k = 0
    while q >= 2:
        q /= 2
        k += 1
    l, u = unitlog(q)
    l2, u2 = unitlog(2)
    return l + k * l2, u + k * u2


def test():
    lo = lambda q: log(q)[0]
    hi = lambda q: log(q)[1]
    assert lo(1000) > F('6.9')
    assert hi(F(1000, 999)) < F('.002')
    assert lo(1999) > F('7.5') and lo(F('7.5')) > 2
    assert hi(2) + hi(2000) / 999 < F('.71')
    assert hi(1999) / 999 < F('.01')
    assert 2 * hi(1000) / 1000 < F('.014')
    assert 2 / (1 - F('.01') ** 2 / 6) < F('2.01')
    for v, limit in ((2, 3), (3, 7), (4, 12)):
        assert F('2.01') * v * hi(v) < limit
    assert lo(5) > F('1.6')
    assert hi(F('4.02')) - 1 < F('.4')
    psmall = (2, 3, 5, 7)
    adj1 = sum((F(p, p * p - 1) - F('.1')) * hi(p) for p in psmall)
    adj2 = sum((F(1, p) - F(1, 8)) * hi(p) for p in psmall)
    assert adj1 < F('.959') and adj2 < F('.65')
    assert F('1.6') * (F('6.9') - F('.402')) / F('7.61') - F('.014') > F('1.32')
    for N, expected in ((F('6.9'), F(2135761, 1600000)), (F('16.84'), F(3861, 3200))):
        M = F(5, 8) * N - F(7, 4)
        H = M * (N + F('1.998') - F('1.5') * M) / (N + F('.71')) - F('.014')
        diff = (N + F('.71')) * (H - N / 8 - F('.65'))
        assert diff == -11 * N * N / 128 + 8109 * N / 4000 - F(856169, 100000)
        assert diff == expected > 0
    print('All rational checks passed for the boundary-coordinate analytic proof.')


if __name__ == '__main__':
    test()
