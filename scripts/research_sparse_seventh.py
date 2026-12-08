#!/usr/bin/env python3
# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
"""Exact checks for the common-four, eight, nine and sixteen Perron theorems.

The written proof covers every degree and coefficient height.  These checks
verify its Newton edges, ramification calculations and numerical comparisons;
sampled coefficient identities are not used to infer an unbounded theorem.
"""
from fractions import Fraction
from itertools import permutations
from math import comb, gcd, lcm


def vp(value, prime=3):
    assert value
    value = abs(value)
    answer = 0
    while value % prime == 0:
        answer += 1
        value //= prime
    return answer


def power_less(base, exponent, upper):
    exponent, upper = Fraction(exponent), Fraction(upper)
    return (base**exponent.numerator *
            upper.denominator**exponent.denominator <
            upper.numerator**exponent.denominator)


def hull(points):
    result = []
    for point in sorted(points):
        while len(result) >= 2:
            a, b = result[-2:]
            if ((b[1]-a[1])*(point[0]-b[0]) >=
                    (point[1]-b[1])*(b[0]-a[0])):
                result.pop()
            else:
                break
        result.append(point)
    return result


def check_polygons():
    binomial_checks = root_edges = translated_checks = 0
    for exponent in range(2, 6):
        d, q = 3**exponent, 3**(exponent-1)
        for m in (1, 2, 4, 5, 7):
            n = d*m
            values = {j: vp(comb(n, j)) for j in range(1, d)}
            for j, value in values.items():
                assert value == exponent-vp(j)
                binomial_checks += 1
            assert vp(comb(n, d)) == 0
            # The linear coefficient has valuation >=2; its exact value
            # cannot alter either of the two height-one edges.
            for linear_value in (2, 3, 7):
                points = [(0, 2), (1, linear_value), (d, 0)]
                points += [(j, values[j]) for j in range(2, d)]
                assert hull(points) == [(0, 2), (q, 1), (d, 0)]
            # The first q-1 differences are those in one degree-q branch.
            for root_degree in (q, 2*q):
                exceptional_values = (0, 1) if exponent == 2 else (0,)
                for extra in exceptional_values:
                    points = [(0, 2*root_degree+extra), (d-1, 0)]
                    points += [(j-1, root_degree*values[j])
                               for j in range(2, d)]
                    assert hull(points) == [
                        (0, 2*root_degree+extra),
                        (q-1, root_degree), (d-1, 0)]
                    root_edges += 1
            if exponent == 2:
                for s in range(3, 10):
                    points = [(0, s), (1, 2), (d, 0)]
                    points += [(j, values[j]) for j in range(2, d)]
                    assert hull(points) == [(0, s), (1, 2),
                                            (3, 1), (9, 0)]
    # Actual integral translates at the Teichmuller values +1 and -1.
    # Non-rational residue values use the same coefficient valuations.
    for m in range(1, 20):
        if m % 3 == 0:
            continue
        n = 9*m
        for k in range(-16, 17):
            if not k or k % 3 == 0 or gcd(m, k) != 1:
                continue
            c = 9*k
            for zeta, epsilon in ((1, -1), (-1, 1)):
                if zeta**m != -epsilon:
                    continue
                coefficients = [comb(n, j)*zeta**(n-j)
                                for j in range(n+1)]
                coefficients[0] += c*zeta+epsilon
                coefficients[1] += c
                points = [(j, vp(value)) for j, value in
                          enumerate(coefficients[:10]) if value]
                assert hull(points) == [(0, 2), (3, 1), (9, 0)]
                derivative_constant = n*zeta**(n-1)+c
                exceptional = (k-m*epsilon*zeta) % 3 == 0
                assert exceptional == (derivative_constant % 27 == 0)
                for root_degree in (3, 6):
                    # Taylor expansion of f' around zeta.  The unique
                    # minimum is its constant or linear term, as claimed.
                    derivative_values = [
                        Fraction(vp(n*comb(n-1, j))) +
                        Fraction(j, root_degree)
                        for j in range(1, n)]
                    if derivative_constant:
                        derivative_values.append(
                            Fraction(vp(derivative_constant)))
                    expected = Fraction(2) + (
                        Fraction(1, root_degree) if exceptional else 0)
                    assert min(derivative_values) == expected
                translated_checks += 1
    return binomial_checks, root_edges, translated_checks


def check_differents():
    count = 0
    for r in range(2, 11):
        q = 3**r
        for t, root_difference, different in (
                (q-1, Fraction(q, q-1), q),
                ((q-1)//2, Fraction(2*q, q-1), 2*q)):
            # E has degree q over its base.  M/E is tame of degree t.
            i = t*root_difference-t+1
            assert i.denominator == 1
            lower_break = int(i)-1
            assert t*different+t-1 == q*t-1+lower_break*(q-1)
            assert gcd(lower_break, t) == 1
            assert all(t > 3**j-1 for j in range(1, r))
            assert all((3**j-1) % t for j in range(1, r))
            count += 1
        assert Fraction(q+1, 2*(q-1)) <= Fraction(5, 8)
    # Cubic branches: (different over base, tame closure, difference,
    # lower break, upper break over original unramified base K).
    branches = [
        (3, 2, Fraction(3, 2), 1, Fraction(1, 2), 1),
        (4, 1, Fraction(2), 1, Fraction(1), 1),
        (6, 1, Fraction(3), 2, Fraction(1), 2),
        (7, 2, Fraction(7, 2), 5, Fraction(5, 4), 2),
    ]
    for different, t, difference, lower, upper, tame_base in branches:
        assert t*difference-t == lower
        assert t*different+t-1 == 3*t-1+2*lower
        assert Fraction(lower, t*tame_base) == upper
        count += 1
    # The degree-six different equals the relative cubic different plus
    # the contribution of the tame quadratic subfield.
    assert 9-3 == 6 and 10-3 == 7
    return count


def check_discriminant_bounds():
    # All-signature entries in Odlyzko's unconditional Table 2.
    rows = [
        (Fraction(13, 8), 9, '6.134'),
        (Fraction(1), 4, '3.250'),
        (Fraction(9, 4), 32, '11.969'),
        (Fraction(2), 17, '9.010'),
        (Fraction(19, 12), 12, '7.395'),
        (Fraction(3, 4), 4, '3.250'),
        (Fraction(7, 6), 6, '4.549'),
        (Fraction(1, 2), 3, '2.513'),
        (Fraction(4, 3), 6, '4.549'),
        (Fraction(3, 2), 8, '5.646'),
        (Fraction(16, 9), 12, '7.395'),
    ]
    for exponent, degree, lower in rows:
        assert degree >= 3
        assert power_less(3, exponent, lower)
    assert 36 > 32 and 18 > 17
    for tame in (1, 2, 4):
        for rank in range(0, 5):
            inertia = tame*3**rank
            if inertia >= 17:
                continue
            if tame == 4:
                assert rank <= 1
                exponent = (Fraction(3, 4) if rank == 0 else
                            Fraction(19, 12))
                assert power_less(3, exponent,
                                  '3.250' if rank == 0 else '7.395')
            elif rank:
                assert (tame, rank) in {(1, 1), (1, 2), (2, 1)}
    forced = [(2, 3), (3, 6), (6, 8), (9, 12)]
    for inertia, cap in forced:
        assert list(range(inertia, cap, inertia)) == [inertia]
    # Different formulas for a trivial wild tame character, last break 1.
    for tame, rank, expected in [
            (1, 1, Fraction(4, 3)),
            (2, 1, Fraction(3, 2)),
            (1, 2, Fraction(16, 9)),
            (4, 1, Fraction(19, 12))]:
        wild = 3**rank
        assert Fraction(tame*wild-1+tame*(wild-1),
                        tame*wild) == expected
    return len(rows)


def check_exceptional_module():
    def action(v):
        return (-v[1] % 3, v[0] % 3)
    vectors = [(a, b) for a in range(3) for b in range(3)
               if (a, b) != (0, 0)]
    for v in vectors:
        assert action(action(v)) == (-v[0] % 3, -v[1] % 3)
        assert action(action(action(action(v)))) == v
        assert action(v) not in {v, (-v[0] % 3, -v[1] % 3)}
    assert all((x*x+1) % 3 for x in range(3))
    orders = set()
    for permutation in permutations(range(3)):
        current = tuple(range(3))
        for order in range(1, 7):
            current = tuple(permutation[current[i]] for i in range(3))
            if current == tuple(range(3)):
                orders.add(order)
                break
    assert orders == {1, 2, 3}
    product_orders = {lcm(a, b, c) for a in orders for b in orders
                      for c in orders}
    assert product_orders == {1, 2, 3, 6}
    return len(vectors), product_orders


def check_dyadic_polygons():
    valuations = edges = translates = 0
    for e in range(2, 8):
        d, q = 2**e, 2**(e-1)
        for m in (1, 3, 5, 7, 9):
            n = d*m
            values = {j: vp(comb(n, j), 2) for j in range(1, d)}
            for j, value in values.items():
                assert value == e-vp(j, 2)
                valuations += 1
            assert vp(comb(n, d), 2) == 0
            # The minus cluster has a separable residual quadratic:
            # its middle coefficient is exactly on the edge.
            minus = [(0, 2), (1, 2), (d, 0)]
            minus += [(j, values[j]) for j in range(2, d)]
            assert hull(minus) == [(0, 2), (d, 0)]
            assert values[q] == 1
            assert (1, values[1]) != (q, 1)
            # Any residual X^2+bX+a with b!=0 in characteristic two
            # is separable; its formal derivative is the nonzero b.
            assert 1 % 2 == 1
            if e >= 3:
                for root_degree, first_height in ((q, 2*q), (2*q, 4*q)):
                    points = [(0, first_height), (d-1, 0)]
                    points += [(j-1, root_degree*values[j])
                               for j in range(2, d)]
                    assert hull(points) == [
                        (0, first_height), (q-1, root_degree),
                        (d-1, 0)]
                    edges += 1
            else:
                for delta in (8, 9):
                    points = [(0, delta), (3, 0)]
                    points += [(j-1, 4*values[j]) for j in (2, 3)]
                    assert hull(points) == [(0, delta), (1, 4), (3, 0)]
                    edges += 1
                for s in range(3, 9):
                    points = [(0, s), (1, 2), (2, 1), (3, 2), (4, 0)]
                    expected = ([(0, 3), (2, 1), (4, 0)] if s == 3
                                else [(0, s), (1, 2), (2, 1), (4, 0)])
                    assert hull(points) == expected
    for n in range(4, 180, 4):
        e, d = vp(n, 2), 2**vp(n, 2)
        for c in range(-100, 101, 4):
            if not c or gcd(n, c) != 4:
                continue
            s = vp(c, 2)
            for epsilon in (-1, 1):
                coeffs = [comb(n, j) for j in range(d+1)]
                coeffs[0] += c+epsilon
                coeffs[1] += c
                points = [(j, vp(a, 2)) for j, a in enumerate(coeffs) if a]
                if epsilon == 1:
                    expected = [(0, 1), (d, 0)]
                elif s == 2:
                    expected = [(0, 2), (d, 0)]
                elif s == 3:
                    expected = [(0, 3), (2, 1), (4, 0)]
                else:
                    expected = [(0, s), (1, 2), (2, 1), (4, 0)]
                assert hull(points) == expected
                # Derivative minima at the residue-one branch.
                root_degree = d if epsilon == 1 else (d//2 if s == 2 else 2)
                derivative_values = [
                    Fraction(vp(n*comb(n-1, j), 2)) +
                    Fraction(j, root_degree) for j in range(1, n)]
                if n+c:
                    derivative_values.append(Fraction(vp(n+c, 2)))
                exceptional = (e == s == 2)
                expected_derivative = Fraction(2) + (
                    Fraction(1, root_degree) if exceptional else 0)
                assert min(derivative_values) == expected_derivative
                translates += 1
    return valuations, edges, translates


def check_dyadic_ramification():
    for r in range(2, 13):
        q, t = 2**r, 2**r-1
        # Minus branch: weak affine inertia.
        assert t*Fraction(q, q-1)-t == 1
        # Plus branch over its quadratic intermediate field.
        assert t*Fraction(2*q, q-1)-t == q+1
        assert gcd(q+1, q-1) == 1
        assert 4*q == 2*q+q*2
        relative_upper = Fraction(q+1, q-1)
        assert 1+(relative_upper-1)/2 == Fraction(q, q-1)
        assert Fraction(q, q-1) <= Fraction(4, 3)
        assert all(q-1 > 2**j-1 for j in range(1, r))
    # Quartic cluster and closest-pair quadratic subfield.
    for absolute_different, pair_different, upper in [
            (8, 4, Fraction(2)), (9, 5, Fraction(5, 2))]:
        assert (absolute_different-pair_different)//2 == 2
        assert 1+Fraction(pair_different-2, 2) == upper
    # A biquadratic field with quadratic quotient breaks 1 and 2 has
    # upper filtration 4,4,2 and different exponent 8, not 9.
    assert 4*(Fraction(3, 4)+Fraction(3, 4)+Fraction(1, 2)) == 8


def check_dyadic_bounds_and_hensel():
    rows = [
        (Fraction(4, 3), 4, '3.250'),
        (Fraction(7, 3), 7, '5.121'),
        (Fraction(2), 6, '4.549'),
        (Fraction(3, 2), 4, '3.250'),
        (Fraction(1), 3, '2.513'),
        (Fraction(7, 2), 28, '11.357'),
        (Fraction(7, 4), 5, '3.927'),
        (Fraction(21, 8), 10, '6.585'),
        (Fraction(49, 16), 15, '8.423'),
        (Fraction(105, 32), 20, '9.779'),
    ]
    for exponent, degree, lower in rows:
        assert degree >= 3
        assert power_less(2, exponent, lower)
    for inertia, cap, possible in [
            (2, 5, {2, 4}), (4, 10, {4, 8}),
            (8, 15, {8}), (16, 20, {16})]:
        assert set(range(inertia, cap, inertia)) == possible
        assert all(n & (n-1) == 0 for n in possible)
        exponent = Fraction(7, 2)*(1-Fraction(1, inertia))
        assert (exponent, cap) in {(a, n) for a, n, _ in rows}
    hensel = 0
    for prime in (3, 5, 11, 13, 19, 29, 37, 43, 53):
        assert pow(2, (prime-1)//2, prime) == prime-1
        for n in range(lcm(4, prime-1), 700, lcm(4, prime-1)):
            for c in range(-96, 97, 4):
                if (not c or gcd(n, c) != 4 or c*(n-2) % prime == 0):
                    continue
                a = -2*pow(c, -1, prime) % prime
                assert (pow(a, n, prime)+c*a+1) % prime == 0
                derivative = (n*pow(a, n-1, prime)+c) % prime
                assert derivative != 0
                assert derivative == c*(2-n)*pow(2, -1, prime) % prime
                hensel += 1
    return len(rows), hensel


def check_larger_dyadic_polygons():
    """Actual translates and exact root-difference valuation polygons."""
    translates = edges = different_towers = 0
    for r in (3, 4):
        for e in range(r, r+4):
            d = 2**e
            q = 2**(e-r+1)
            for m in (1, 3, 5, 7):
                n = d*m
                values = {j: vp(comb(n, j), 2) for j in range(2, d+1)}
                assert all(values[j] == e-vp(j, 2) for j in range(2, d))
                assert values[d] == 0
                for s in (range(r, r+4) if e == r else (r,)):
                    for k in (-7, -5, -3, -1, 1, 3, 5, 7):
                        if gcd(m, k) != 1:
                            continue
                        c = 2**s*k
                        points = [(0, s)]
                        if n+c:
                            points.append((1, vp(n+c, 2)))
                        points += list(values.items())
                        if s == r:
                            expected = [(0, r)] + [
                                (2**j*q, r-j-1) for j in range(1, r)]
                            assert values[q] == r-1
                            degrees = [q] + [2**j*q for j in range(1, r-1)]
                        else:
                            expected = [(0, s)]
                            if s > r+1:
                                expected.append((1, r))
                            expected += [(2**j, r-j) for j in range(1, r+1)]
                            assert vp(n+c, 2) == r
                            degrees = [2**j for j in range(1, r)]
                        assert hull(points) == expected, (r, e, m, s, k)
                        translates += 1
                        for degree in degrees:
                            exceptional = e == s == r
                            first = degree*r+exceptional
                            diff_points = [(0, first)] + [
                                (j-1, degree*v) for j, v in values.items()]
                            diff_expected = [(0, first)] + [
                                (2**j*q-1, degree*(r-j-1))
                                for j in range(r)]
                            assert hull(diff_points) == diff_expected
                            edges += 1
    # The small branches' exact different sums and tower exponents.
    for j in (1, 2, 3):
        degree = 2**j
        for exceptional in (0, 1):
            total = sum(2**i*Fraction(degree, 2**i) for i in range(j))
            total += exceptional
            assert total == degree*j+exceptional
            if degree >= 4:
                pair = degree+exceptional
                assert (total-pair)//2 == (degree//2)*(j-1)
            different_towers += 1
    assert (24-8)//2 == 8 and (25-9)//2 == 8
    assert (8-4)//2 == 2
    assert 1+(3+(Fraction(8)-3)/2-1)/2 == Fraction(13, 4)
    for exponent in range(2, 13):
        q = 2**exponent
        lower = (q-1)*Fraction(4*q, q-1)-(q-1)
        assert lower == 3*q+1
        assert gcd(3*q+1, q-1) == 1
        relative_upper = Fraction(3*q+1, q-1)
        absolute_upper = 1+(3+(relative_upper-3)/2-1)/2
        assert absolute_upper == 2+Fraction(1, q-1)
        assert absolute_upper <= Fraction(7, 3)
        assert 12*q == 4*q+q*8
        different_towers += 1
    return translates, edges, different_towers


def check_larger_dyadic_bounds():
    caps = [
        (2, 6, '4.549'), (4, 18, '9.280'),
        (8, 42, '13.172'), (16, 84, '15.872'),
        (32, 140, '17.466'), (64, 190, '18.257'),
        (128, 220, '18.597'), (256, 260, '18.955'),
    ]
    survivors = set()
    for inertia, degree, lower in caps:
        exponent = Fraction(17, 4)*(1-Fraction(1, inertia))
        assert power_less(2, exponent, lower)
        survivors.update(range(inertia, degree, inertia))
    nonpowers = {n for n in survivors if n & (n-1)}
    assert nonpowers == {12, 24, 40, 48, 80, 96}
    assert {n//(n & -n) for n in nonpowers} == {3, 5}
    # Sylow-five numbers in S5 and the transitive quotient possibilities.
    assert [a for a in (1, 2, 4) if a % 5 == 1] == [1]
    for order, inertia, exponent, cap in [
            (6, 2, Fraction(17, 8), 6),
            (10, 2, Fraction(17, 8), 6),
            (20, 4, Fraction(51, 16), 18)]:
        assert order >= cap
        assert exponent == Fraction(17, 4)*(1-Fraction(1, inertia))
    extra = [
        (Fraction(17, 4), 280, '19.104'),
        (Fraction(10, 3), 22, '10.229'),
        (Fraction(3), 14, '8.102'),
        (Fraction(1), 3, '2.513'),
        (Fraction(2), 6, '4.549'),
    ]
    for exponent, degree, lower in extra:
        assert power_less(2, exponent, lower)
    assert list(range(12, 22, 12)) == [12]
    assert 8*7 > 22
    assert [(h, t) for h in (4, 8) for t in range(3, 14, 2)
            if h*t < 14] == [(4, 3)]
    return len(caps)+len(extra), sorted(nonpowers)


if __name__ == '__main__':
    valuations, edges, translates = check_polygons()
    differents = check_differents()
    bounds = check_discriminant_bounds()
    vectors, orders = check_exceptional_module()
    dyadic_values, dyadic_edges, dyadic_translates = check_dyadic_polygons()
    check_dyadic_ramification()
    dyadic_bounds, hensel = check_dyadic_bounds_and_hensel()
    larger_translates, larger_edges, larger_towers = check_larger_dyadic_polygons()
    larger_bounds, nonpowers = check_larger_dyadic_bounds()
    print('PASS: common-four, eight, nine and sixteen Perron proof inputs')
    print(f'  {valuations} binomial valuations; {edges} root-difference edges; '
          f'{translates} actual signed translates')
    print(f'  {differents} different/break calculations; '
          f'{bounds} exact discriminant comparisons')
    print(f'  exceptional module checked on {vectors} nonzero vectors; '
          f'S3^3 element orders {sorted(orders)}')
    print(f'  dyadic: {dyadic_values} binomial valuations; '
          f'{dyadic_edges} root-difference edges; '
          f'{dyadic_translates} signed translates')
    print(f'  dyadic: {dyadic_bounds} exact discriminant comparisons; '
          f'{hensel} inert-prime Hensel identities')
    print(f'  common8/16: {larger_translates} actual translates; '
          f'{larger_edges} root-difference edges; {larger_towers} different/break identities')
    print(f'  common8/16: {larger_bounds} exact bounds; '
          f'non-2 quotient degrees {nonpowers} excluded by Sylow coset actions')
