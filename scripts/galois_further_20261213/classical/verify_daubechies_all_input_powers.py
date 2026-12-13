#!/usr/bin/env python3
"""Exact diagnostics for the complete written Daubechies input-power theorem."""
from collections import Counter
from itertools import permutations, product
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import json
from verify_daubechies_degree_classes import sieve, assert_irreducible


def valuation(n, p):
    assert n
    answer = 0
    while n % p == 0:
        n //= p
        answer += 1
    return answer


def factorial_valuation(n, p):
    answer = 0
    while n:
        n //= p
        answer += n
    return answer


def bareiss(matrix):
    a = [list(row) for row in matrix]
    sign, denominator = 1, 1
    for i in range(len(a) - 1):
        if not a[i][i]:
            j = next((j for j in range(i + 1, len(a)) if a[j][i]), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i + 1, len(a)):
            for k in range(i + 1, len(a)):
                numerator = pivot * a[j][k] - a[j][i] * a[i][k]
                assert numerator % denominator == 0
                a[j][k] = numerator // denominator
            a[j][i] = 0
        denominator = pivot
    return sign * a[-1][-1]


def discriminant(c):
    n = len(c) - 1
    f = c[::-1]
    g = [i * c[i] for i in range(1, n + 1)][::-1]
    size = 2 * n - 1
    matrix = [[0] * i + f + [0] * (size - i - len(f)) for i in range(n - 1)]
    matrix += [[0] * i + g + [0] * (size - i - len(g)) for i in range(n)]
    result = bareiss(matrix)
    assert result % c[-1] == 0
    return (-1) ** (n * (n - 1) // 2) * result // c[-1]


def quadratic_data(n):
    delta = (-1) ** ((n - 1) // 2) * (comb(2 * n, n) // (n + 1))
    s, t = (-1) ** ((n - 1) // 2), 1
    for p in sieve(2 * n):
        e = factorial_valuation(2 * n, p) - 2 * factorial_valuation(n, p) - valuation(n + 1, p)
        assert e >= 0
        s *= p ** (e % 2)
        t *= p ** (e // 2)
    assert s * t * t == delta and s != 1
    return delta, s, s if s % 4 == 1 else 4 * s


def trial_prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def sign(sigma):
    return (-1) ** sum(sigma[i] > sigma[j] for i in range(len(sigma)) for j in range(i + 1, len(sigma)))


def verify_bridge():
    rows = json.loads(Path(__file__).with_name("daubechies_all_power_prime_bridge.json").read_text())["witnesses"]
    assert [r["degree"] for r in rows] == list(range(3, 2450, 2))
    counts = Counter()
    largest = 0
    for row in rows:
        n, qs = row["degree"], row["primes"]
        assert qs and len(qs) == len(set(qs))
        g = 0
        for q in qs:
            assert trial_prime(q) and n < q < 2 * n
            g = gcd(g, q - n - 1)
            largest = max(largest, q)
        assert g == 1
        counts[len(qs)] += 1
    assert counts == {1: 361, 2: 697, 3: 117, 4: 37, 5: 7, 6: 4, 7: 1}
    assert largest == 2467
    return {"degrees": len(rows), "list_length_counts": dict(counts), "largest_prime": largest,
            "coverage": "Every odd degree 3 <= n < 2450, exactly once", "primality": "Exhaustive trial division"}


def verify_binary_actions():
    reports = []
    for d in (2, 4):
        actions = set()
        involution_lifts = 0
        for sigma in permutations(range(3)):
            for h in range(d):
                if gcd(h, d) != 1:
                    continue
                for e in product(range(d), repeat=3):
                    if (-1) ** sum(e) != sign(sigma):
                        continue
                    action = tuple(d * sigma[i] + (h * j + e[sigma[i]]) % d for i in range(3) for j in range(d))
                    assert sorted(action) == list(range(3 * d))
                    actions.add(action)
                    if d == 4 and sigma == (1, 0, 2) and h == 1:
                        involution_lifts += all(action[action[i]] == i for i in range(3 * d))
        expected = d ** 3 * 6 * sum(gcd(h, d) == 1 for h in range(d)) // 2
        assert len(actions) == expected and {a[0] for a in actions} == set(range(3 * d))
        if d == 4:
            assert involution_lifts == 0
        reports.append({"n": 3, "d": d, "M": d, "order": len(actions), "transitive": True,
                        "transposition_involution_lifts_with_cyclotomic_identity": involution_lifts if d == 4 else "not requested"})
    return reports


def main():
    bridge = verify_bridge()
    binary_actions = verify_binary_actions()
    for n in range(3, 102, 2):
        c = [comb(n + j, j) for j in range(n + 1)]
        derivative = [(j + 1) * c[j + 1] for j in range(n)]
        for j in range(n + 1):
            actual = (derivative[j] if j < n else 0) - (derivative[j - 1] if j else 0) - (n + 1) * c[j]
            assert actual == (-(2 * n + 1) * c[-1] if j == n else 0)
        quadratic_data(n)
    for n in range(3, 20, 2):
        c = [comb(n + j, j) for j in range(n + 1)]
        assert discriminant(c) == (-1) ** (n * (n - 1) // 2) * c[-1] ** (n - 2) * (n + 1) * (2 * n + 1) ** (n - 1)
    polygon_count = valuation_count = 0
    for n in range(3, 202, 2):
        for q in sieve(2 * n):
            if not n < q < 2 * n:
                continue
            ell, r = q - n - 1, 2 * n + 1 - q
            assert 1 <= ell <= n - 2 and 2 <= r <= n - 1
            for j in range(n + 1):
                assert valuation(comb(n + j, j), q) == int(j >= q - n)
                valuation_count += 1
            polygon_count += 1
    assert quadratic_data(13) == (742900, 7429, 7429)
    assert 7429 == 17 * 19 * 23 and gcd(7429, factorial(13)) == 1

    def character(h):
        assert gcd(h, 7429) == 1
        answer = 1
        for p in (17, 19, 23):
            residue = pow(h % p, (p - 1) // 2, p)
            assert residue in (1, p - 1)
            answer *= 1 if residue == 1 else -1
        return answer

    counts = Counter(character(h) for h in range(7429) if gcd(h, 7429) == 1)
    assert counts == {1: 3168, -1: 3168}
    conductor_witnesses = []
    for p in (17, 19, 23):
        smaller = 7429 // p
        h = next(1 + k * smaller for k in range(p) if gcd(1 + k * smaller, 7429) == 1 and character(1 + k * smaller) == -1)
        assert h % smaller == 1 and character(1) == 1
        conductor_witnesses.append({'removed_prime': p, 'same_class_modulo': smaller, 'units': [1, h], 'characters': [1, -1]})
    actions = set()
    for sigma in permutations(range(3)):
        for h in range(1, 5):
            for e in product(range(5), repeat=3):
                action = tuple(5 * sigma[i] + (h * j + e[sigma[i]]) % 5 for i in range(3) for j in range(5))
                assert sorted(action) == list(range(15))
                actions.add(action)
    assert len(actions) == 3000 and {a[0] for a in actions} == set(range(15))
    examples = []
    for n, d, p in ((3, 5, 41), (5, 7, 29), (9, 11, 23)):
        assert gcd(d, factorial(n)) == 1
        leading = comb(2 * n, n) % p
        assert leading
        c = [0] * (n * d + 1)
        for j in range(n + 1):
            c[j * d] = comb(n + j, j) * pow(leading, -1, p) % p
        assert_irreducible(c, p)
        examples.append({'seed_degree': n, 'power': d, 'prime': p, 'irreducible_degree': n * d})
    print(json.dumps({'status': 'PASS', 'kind': 'Complete finite proof bridge plus exact diagnostics of the unbounded written theorem.', 'one_class_finite_bridge': bridge, 'binary_parity_actions': binary_actions, 'derivative_identities_and_quadratic_classes': 50, 'independent_sylvester_discriminants': 9, 'newton_polygons': polygon_count, 'exact_coefficient_valuations': valuation_count, 'fundamental_discriminant_at_n13': 7429, 'primitive_conductor_witnesses': conductor_witnesses, 'quadratic_character_counts': dict(counts), 'faithful_small_action_order': len(actions), 'rabin_irreducible_reductions': examples, 'arithmetic': 'Exact integer and finite-field arithmetic; standard library only.'}, indent=2))


if __name__ == '__main__':
    main()
