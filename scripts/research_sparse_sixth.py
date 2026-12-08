#!/usr/bin/env python3
# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
"""Exact checks for the common-prime and common-divisor-six Perron theorems.

All numerical comparisons use integers.  The universal statements are proved
in the accompanying notes; sampled coefficient checks do not replace them.
"""
from fractions import Fraction
from math import comb, gcd, lcm


def vp(value, prime):
    assert value
    value = abs(value)
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def power_product_less(factors, upper):
    """Compare product(p**a) < upper with rational a and upper, exactly."""
    upper = Fraction(upper)
    denominator = lcm(*(a.denominator for _, a in factors))
    left = upper.denominator**denominator
    for prime, exponent in factors:
        left *= prime ** (exponent.numerator *
                         (denominator // exponent.denominator))
    return left < upper.numerator**denominator


def check_discriminant_bounds():
    # (p, v_p(n), q, v_q(n), first removed prime, table row, lower, upper)
    rows = [
        (2, 2, 3, 2, 3, 72, '15.323', '9'),
        (2, 2, 5, 2, 5, 600, '20.329', '14'),
        (2, 2, 7, 2, 7, 1332, '21.144', '19'),
        (3, 2, 5, 2, 5, 600, '20.329', '19'),
        (3, 3, 7, 3, 7, 100000, '22.308', '22.1'),
        (3, 5, 7, 2, 3, 31970, '22.226', '22'),
        (2, 6, 11, 3, 11, 1000000, '22.348', '22.3'),
    ]
    for p, a, q, b, first, table_degree, lower, upper in rows:
        d, e = p**a, q**b
        degree = d*(d-1) if first == p else e*(e-1)
        assert degree >= table_degree
        assert Fraction(upper) < Fraction(lower)
        assert power_product_less(
            [(p, Fraction(d, d-1)), (q, Fraction(e, e-1))],
            Fraction(upper))
    final_rows = [(2, 4, 12, '7.395', 3),
                  (3, 9, 72, '15.323', 4),
                  (7, 49, 1332, '21.144', 8)]
    for p, d, table_degree, lower, upper in final_rows:
        assert d*(d-1) >= table_degree
        assert upper < Fraction(lower)
        assert power_product_less([(p, Fraction(d, d-1))], upper)
    # Stronger coefficient-valuation-one subranges.
    assert Fraction(1) + Fraction(1, 2) + Fraction(1, 2)*Fraction(2, 3) == Fraction(11, 6)
    assert Fraction(1) + Fraction(1, 4) + Fraction(1, 4)*Fraction(4, 5) == Fraction(29, 20)
    extra = [
        ([(2, Fraction(8, 7)), (3, Fraction(11, 6))], 17),
        ([(2, Fraction(16, 15)), (3, Fraction(11, 6))], 16),
        ([(2, Fraction(5, 2)), (3, Fraction(27, 26))], 18),
        ([(2, Fraction(32, 31)), (5, Fraction(29, 20))], Fraction(43, 2)),
    ]
    for factors, upper in extra:
        assert power_product_less(factors, upper)
    assert lcm(8*7, 3) == 168 >= 160
    assert Fraction(17) < Fraction('17.826')
    assert 16*15 == 240 and Fraction(16) < Fraction('18.788')
    assert 27*26 == 702 >= 600 and Fraction(18) < Fraction('20.329')
    assert lcm(32*31, 5) == 4960 >= 2400
    assert 64*63 == 4032 >= 2400
    assert Fraction(43, 2) < Fraction('21.535')
    return len(rows) + len(final_rows) + len(extra)


def check_cluster_valuations():
    count = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        for exponent in (2, 3):
            d = p**exponent
            for m in (1, 2, 3, 5, 7):
                if m % p == 0:
                    continue
                n = d*m
                # Binomial coefficients after a unit-centred translation.
                for i in range(1, min(d, 200)):
                    assert vp(comb(n, i), p) == exponent-vp(i, p)
                    # Root-difference edge: every intermediate point lies
                    # strictly above the edge (0,d)--(d-1,0).
                    if i >= 2:
                        value = d*vp(comb(n, i), p)
                        assert value*(d-1) > d*(d-i)
                    count += 1
                assert vp(comb(n, d), p) == 0
                # The two derivative summands have distinct valuations.
                assert d*exponent > d
    return count


def check_hypotheses():
    # Samples from all seven rows, with extra factors in the degree and both
    # coefficient signs.  The general statement itself is not inferred here.
    seeds = [(6, 36), (10, 100), (14, 196), (15, 225),
             (21, 9261), (21, 11907), (22, 85184)]
    count = 0
    for common, degree in seeds:
        for multiplier in (1, 2, 3, 7):
            n = degree*multiplier
            for k in range(-23, 24):
                if k == 0:
                    continue
                c = common*k
                if gcd(n, c) != common:
                    continue
                for p in (2, 3, 5, 7, 11):
                    if common % p == 0:
                        assert vp(c, p) == 1
                        assert vp(n, p) >= 2
                count += 1
    return count


def check_weak_common_six():
    # All rows in the rank-exclusion table.  None denotes the limiting
    # dyadic exponent 2, used as a strict upper bound at unbounded rank.
    excluded = [
        (1, Fraction(3, 2), '11', 54, 52, '14.066'),
        (2, Fraction(3, 2), '15', 108, 100, '16.454'),
        (3, Fraction(3, 2), '18', 216, 200, '18.379'),
        (4, Fraction(3, 2), '19.5', 432, 400, '19.742'),
        (5, Fraction(3, 2), '20', 864, 840, '20.722'),
        (None, Fraction(3, 2), '21', 1728, 1200, '21.059'),
        (4, Fraction(7, 6), '13.5', 48, 48, '13.736'),
        (None, Fraction(7, 6), '14.5', 96, 96, '16.321'),
        (4, Fraction(25, 18), '17', 144, 140, '17.466'),
        (None, Fraction(25, 18), '18.5', 288, 280, '19.104'),
        (1, Fraction(25, 18), '9.2', 18, 18, '9.280'),
    ]
    for rank, exponent3, upper, degree, row, lower in excluded:
        exponent2 = (Fraction(2) if rank is None else
                     Fraction(2) - Fraction(2, 2**rank))
        assert power_product_less([(2, exponent2), (3, exponent3)],
                                  Fraction(upper))
        assert degree >= row and Fraction(upper) < Fraction(lower)
    possible = [
        (1, 1, '7.3', 12, '7.395', 6),
        (2, 1, '10.2', 22, '10.229', 12),
        (2, 2, '13.1', 42, '13.172', 36),
        (3, 1, '12.2', 34, '12.243', 24),
        (3, 2, '15.5', 76, '15.520', 72),
    ]
    for r, s, upper, cap, lower, degree in possible:
        exponent2 = Fraction(2)-Fraction(2, 2**r)
        exponent3 = Fraction(3, 2)-Fraction(1, 3**s)
        assert power_product_less([(2, exponent2), (3, exponent3)],
                                  Fraction(upper))
        assert Fraction(upper) < Fraction(lower)
        assert list(range(2**r*3**s, cap, 2**r*3**s)) == [degree]
    assert power_product_less([(2, Fraction(2)), (3, Fraction(9, 8))], 14)
    assert power_product_less([(3, Fraction(3, 2))], Fraction('5.646'))
    assert power_product_less([(3, Fraction(7, 6))], 4)
    assert power_product_less([(2, Fraction(1)), (3, Fraction(7, 6))],
                              Fraction('7.3'))
    assert Fraction('7.3') < Fraction('7.926')
    # Higher ternary coefficient valuation: tame inertia has order two.
    for rank, cap, lower in [(1, 5, '3.927'),
                             (2, 7, '5.121'),
                             (3, 9, '6.134')]:
        assert power_product_less(
            [(2, Fraction(2)-Fraction(2, 2**rank)), (3, Fraction(1, 2))],
            Fraction(lower))
        assert set(range(2**rank, cap, 2**rank)) <= {2, 4, 8}
    assert power_product_less([(2, Fraction(2)), (3, Fraction(1, 2))], 7)
    assert Fraction(7) < Fraction('8.725')
    assert power_product_less([(3, Fraction(1, 2))], Fraction('2.513'))
    assert power_product_less([(3, Fraction(11, 6))], 8)
    assert Fraction(8) < Fraction('9.280')

    discriminants = residues = 0
    for n in range(6, 300, 8):
        if n % 3:
            continue
        m = n//2
        for k in range(-65, 66, 2):
            c = 2*k
            if gcd(n, c) != 6:
                continue
            bracket = m**(2*m)-(2*m-1)**(2*m-1)*k**(2*m)
            assert bracket % 8 == 4
            assert vp(2**n*bracket, 2) == n+2
            discriminants += 1
    for n in range(6, 300, 12):
        m = n//2
        for c in range(-240, 241, 12):
            if c == 0 or gcd(n, c) != 6:
                continue
            k = c//2
            bracket = m**(2*m)-(2*m-1)**(2*m-1)*k**(2*m)
            assert bracket % 2 == 1
            assert vp(2**n*bracket, 2) == n
            discriminants += 1
    for n in range(6, 300, 12):
        m = n//2
        for k in range(-65, 66, 2):
            if gcd(n, 2*k) != 6:
                continue
            bracket = m**(2*m)+(2*m-1)**(2*m-1)*k**(2*m)
            assert bracket % 4 == 2
            assert vp(2**n*bracket, 2) == n+1
            discriminants += 1
    for h in range(2, 200, 2):
        if h % 3 == 0:
            continue
        for a in (1, 2):
            assert pow(a, h, 3) == 1
            assert (-pow(h, h, 3)) % 3 == 2
            # For the minus sign the same criterion is always satisfied.
            assert pow(a, h, 3) == pow(h, h, 3)
            residues += 1
    quadratic_discriminants = {
        d: (d if d % 4 == 1 else 4*d)
        for d in (-6, -3, -2, -1, 2, 3, 6)
    }
    assert [d for d, disc in quadratic_discriminants.items()
            if abs(disc) == 12] == [3]
    assert [d for d, disc in quadratic_discriminants.items()
            if abs(disc) <= 4 and abs(disc) & (abs(disc)-1) == 0] == [-1]
    return len(excluded)+len(possible)+10, discriminants, residues


def check_higher_coefficient_valuations():
    lower_bounds = {
        3: '2.513', 4: '3.250', 5: '3.927', 6: '4.549',
        7: '5.121', 8: '5.646', 11: '7.004', 12: '7.395',
        15: '8.423', 16: '8.725', 24: '10.638', 30: '11.675',
        32: '11.969', 48: '13.736', 56: '14.364', 92: '16.180',
    }
    # Prime, all nontrivial divisors of p-1, strict degree caps, max index.
    rows = [
        (3, [2], [3], 1),
        (5, [2, 4], [3, 5], 1),
        (7, [2, 3, 6], [4, 5, 7], 1),
        (11, [2, 5, 10], [5, 11, 16], 2),
        (13, [2, 3, 4, 6, 12], [5, 8, 11, 16, 24], 2),
        (17, [2, 4, 8, 16], [6, 15, 32, 56], 3),
        (19, [2, 3, 6, 9, 18], [6, 12, 30, 48, 92], 5),
    ]
    comparisons = valuation_checks = 0
    for p, orders, caps, max_index in rows:
        assert orders == [e for e in range(2, p) if (p-1) % e == 0]
        actual_max = 0
        for e, cap in zip(orders, caps):
            assert power_product_less([(p, Fraction(e-1, e))],
                                      Fraction(lower_bounds[cap]))
            actual_max = max(actual_max, (cap-1)//e)
            comparisons += 1
        assert actual_max == max_index
        for m in range(1, 40):
            if m % p == 0:
                continue
            n = p*m
            for i in range(1, p):
                assert vp(comb(n, i), p) == 1
                valuation_checks += 1
            assert comb(n, p) % p != 0
            for s in (2, 3, 4):
                for c in (p**s, -p**s, 2*p**s):
                    # At the rational cluster zeta=1, constant c and
                    # linear n+c have the asserted different valuations.
                    assert vp(c, p) == s
                    assert vp(n+c, p) == 1
                    valuation_checks += 2
    assert power_product_less([(19, Fraction(1, 2))], Fraction('4.4'))
    assert Fraction('4.4') < Fraction(lower_bounds[6])
    assert power_product_less([(19, Fraction(2, 3))], Fraction('7.2'))
    assert Fraction('7.2') < Fraction(lower_bounds[12])
    comparisons += 2
    # The dyadic minus case has a separable quadratic after Y=2Z;
    # the plus case has constant valuation one and derivative valuation one.
    for m in range(1, 40, 2):
        n = 2*m
        for c in range(-64, 65, 4):
            if c == 0:
                continue
            assert (m+c//2) % 2 == 1
            assert comb(n, 2) % 2 == 1
            assert vp(2+c, 2) == 1
            assert vp(n+c, 2) == 1
            valuation_checks += 4
    return comparisons, valuation_checks


def check_complete_common_six():
    rows = [
        ([(2, Fraction(4, 3)), (3, Fraction(1, 2))], '4.4', '7.395'),
        ([(2, Fraction(4, 3)), (3, Fraction(11, 6))], '18.9', '18.955'),
        ([(2, Fraction(31, 24)), (3, Fraction(31, 18))], '16.3', '16.321'),
        ([(2, Fraction(7, 6)), (3, Fraction(97, 54))], '16.3', '16.454'),
        ([(2, Fraction(7, 6)), (3, Fraction(31, 18))], '15', '15.112'),
        ([(2, Fraction(4, 3)), (3, Fraction(3, 2))], '13.1', '13.172'),
        ([(2, Fraction(7, 6)), (3, Fraction(25, 18))], '10.6', '10.638'),
        ([(2, Fraction(7, 6)), (3, Fraction(7, 6))], '8.1', '8.102'),
    ]
    for factors, upper, lower in rows:
        assert power_product_less(factors, Fraction(upper))
        assert Fraction(upper) < Fraction(lower)
    assert [(r, s) for r in range(1, 8) for s in range(1, 8)
            if 4**r*3**(s+1) < 260] == [(1, 1), (1, 2), (2, 1)]
    assert 4**8*3**2 > 260 and 4*3**9 > 260
    assert 144 >= 96 and 108 >= 100
    assert list(range(36, 68, 36)) == [36]
    assert [(r, s) for r in range(1, 8) for s in range(1, 8)
            if 4**r*3**s < 42] == [(1, 1), (1, 2)]
    assert 4**8*3 > 42 and 4*3**8 > 42
    assert 36 >= 24
    assert list(range(12, 14, 12)) == [12]
    for rank in range(1, 8):
        # Integrate upper ramification groups directly.
        assert (Fraction(1)-Fraction(1, 3*4**rank)
                + Fraction(1, 3)*(1-Fraction(1, 4**rank))) == (
                    Fraction(4, 3)-Fraction(2, 3*4**rank))
        assert (Fraction(1)-Fraction(1, 2*3**(rank+1))
                + Fraction(1, 2)*(1-Fraction(1, 3**(rank+1)))
                + Fraction(1, 2)*Fraction(2, 3)) == (
                    Fraction(11, 6)-Fraction(1, 3**(rank+1)))
    return len(rows)


def check():
    bounds = check_discriminant_bounds()
    valuations = check_cluster_valuations()
    parameters = check_hypotheses()
    weak_bounds, discriminants, residues = check_weak_common_six()
    tame_bounds, higher_valuations = check_higher_coefficient_valuations()
    complete_six_bounds = check_complete_common_six()
    print(f'PASS: {bounds} exact discriminant comparisons; '
          f'{valuations} binomial valuations and Newton-edge checks; '
          f'{parameters} signed parameter checks; '
          f'{weak_bounds} common-six rank and final comparisons; '
          f'{discriminants} dyadic discriminant valuations; '
          f'{residues} ternary residue criteria; '
          f'{tame_bounds} tame degree comparisons; '
          f'{higher_valuations} higher-coefficient valuation checks; '
          f'{complete_six_bounds} full-common-six comparisons and rank exhaustion.')


if __name__ == '__main__':
    check()
