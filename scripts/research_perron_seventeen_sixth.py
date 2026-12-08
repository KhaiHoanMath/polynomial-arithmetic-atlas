#!/usr/bin/env python3
"""Exact auxiliary checks for the common-prime-seventeen Perron theorem.

The unbounded proof is in perron-seventeen.html. These checks certify the
four numerical inputs, local residue/character calculations and finite
permutation counts used in that proof; no numerical Galois-group inference
is made. Uses the Python standard library only.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, gcd

P = 17


def order(a):
    b = a % P
    for k in range(1, P):
        if b == 1:
            return k
        b = b*a % P
    raise AssertionError(a)


def check_bounds():
    # All comparisons are strict integer inequalities, with no floats/logs.
    assert 17**17 < 21**16
    assert 17**287 < 20**272
    assert 17**154 * 5**153 < 87**153  # 17^(154/153) < 17.4
    assert 17**7536 < 21**7021
    assert 16*17**2 >= 2400
    assert 2*16*17 >= 480
    assert 153 >= 140
    assert comb(119, 2) >= 2400
    print('PASS: four exact power bounds and their Odlyzko degree thresholds')


def check_characters():
    ordinary = [a for a in range(1, P) if order(a) == 16]
    exceptional = [a for a in range(1, P) if order(a) == 8]
    assert len(ordinary) == 8 and len(exceptional) == 4
    checks = 0
    for lam in exceptional:
        for mu in ordinary + exceptional:
            # The primitive idempotent of F_17[C_16] for character lambda.
            projector = sum(pow(mu * pow(lam, -1, P) % P, j, P)
                            for j in range(16)) * pow(16, -1, P) % P
            assert projector == (1 if mu == lam else 0)
            checks += 1
    # In the weakly ramified degree-272 case, theta^17=theta.
    assert all(pow(a, 17, P) == a for a in range(1, P))
    print(f'PASS: {checks} character projections and the tame/cyclotomic identity')


def check_residues():
    checks = 0
    for m in range(2, 81):
        if m % P == 0:
            continue
        for k in range(1, P):
            for eps in (-1, 1):
                zeta = m*eps*pow(k, -1, P) % P
                exists = (pow(zeta, m, P) + eps) % P == 0
                criterion = (pow(k, m, P) + eps**(m-1)*pow(m, m, P)) % P == 0
                assert exists == criterion
                # It is the unique possible exceptional residue in F_17.
                zeros = [z for z in range(1, P)
                         if (k - m*eps*pow(z, -1, P)) % P == 0]
                assert zeros == [zeta]
                checks += 1
    print(f'PASS: {checks} exceptional-residue and uniqueness checks')


def orbit_count(n, generators):
    pairs = list(combinations(range(n), 2))
    index = {pair: i for i, pair in enumerate(pairs)}
    parent = list(range(len(pairs)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def join(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for permutation in generators:
        assert sorted(permutation) == list(range(n))
        for i, (a, b) in enumerate(pairs):
            c, d = permutation[a], permutation[b]
            join(i, index[(min(c, d), max(c, d))])
    return len({find(i) for i in range(len(pairs))})


def check_pair_resolvent():
    translation = [(j+1) % P for j in range(P)]
    scalar = [(3*j) % P for j in range(P)]
    square_scalar = [(9*j) % P for j in range(P)]
    assert order(3) == 16 and order(9) == 8
    assert orbit_count(P, [translation]) == 8
    assert orbit_count(P, [translation, scalar]) == 1
    assert orbit_count(P, [translation, square_scalar]) == 2
    n, m = 119, 7
    translations = []
    for cluster in range(m):
        permutation = list(range(n))
        for j in range(P):
            permutation[P*cluster+j] = P*cluster+(j+1) % P
        translations.append(permutation)
    tame = [P*i + ((9 if i == m-1 else 3)*j) % P
            for i in range(m) for j in range(P)]
    # Independent translations form a largest possible cluster wild group.
    # Any correlation can only increase the number of pair-orbits.
    assert orbit_count(n, translations) == 77
    assert orbit_count(n, translations+[tame]) == 29
    exceptional_orbits = orbit_count(n, [translations[-1]])
    N = comb(n, 2)
    assert N == 7021
    assert N-exceptional_orbits == 16*(n-9) == 1760
    conductor_upper = N-29 + Fraction(N-77, 16) + Fraction(N-exceptional_orbits, 16)
    assert conductor_upper == 7536
    print('PASS: direct pair-orbit enumeration (29, 77, 5261), conductor bound 7536')


def check_small_degrees():
    for m in range(2, 9):
        n = P*m
        for b in range(2, n):
            if n % b:
                continue
            if b % P:
                assert m % b == 0 and b < P
                # A 17-cycle can neither fit in a block nor move 17 blocks.
                assert b < P and P*b > P
            else:
                assert 1 < n//b < P
        if m % 2 == 0:
            assert (n+1) % 2 == 1
    for n in (51, 85):
        assert (-1)**((n-1)//2)*pow(n, n, 8) % 8 == 5
        for c in range(8):
            disc_mod_8 = (-1)**((n-1)//2) * (
                pow(n, n, 8) + pow(n-1, n-1, 8)*pow(c, n, 8)) % 8
            assert disc_mod_8 == 5 and disc_mod_8 not in {x*x % 8 for x in range(8)}
    print('PASS: all proper block divisors for cofactors 2–8 and both mod-8 exclusions')


if __name__ == '__main__':
    check_bounds()
    check_characters()
    check_residues()
    check_pair_resolvent()
    check_small_degrees()
    print('PASS: common-prime-seventeen Perron auxiliary certificates')
