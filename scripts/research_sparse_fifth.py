#!/usr/bin/env python3
"""Exact supporting checks for the fifth Perron update.

The unbounded statements are proved in the companion notes.  This program
checks their finite arithmetic identities, strict discriminant bounds, and
four independent finite-field group certificates; it is not a search-based
substitute for those proofs.  Requires SymPy.
"""

from fractions import Fraction
from math import comb, factorial, gcd
import warnings

import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning

warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)
X = sp.symbols("X")


def vp(a, p):
    """Exact p-valuation of a nonzero integer."""
    a = abs(int(a))
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def lower_hull(points):
    hull = []
    for point in points:
        while len(hull) >= 2:
            a, b = hull[-2:]
            if (b[0]-a[0]) * (point[1]-b[1]) > (b[1]-a[1]) * (point[0]-b[0]):
                break
            hull.pop()
        hull.append(point)
    return hull


def check_local_clusters():
    identities = polygons = 0
    for p in (2, 3, 5):
        for n in range(p*p, 501, p*p):
            e = vp(n, p)
            d = p**e
            for i in range(1, d):
                assert vp(comb(n, i), p) == e-vp(i, p)
                identities += 1
            assert comb(n, d) % p != 0
            # The wild-cluster root-difference polynomial over E has
            # constant valuation d and these higher coefficient valuations.
            points = [(0, d)]
            points.extend((i-1, d*vp(comb(n, i), p)) for i in range(2, n+1))
            hull = lower_hull(points)
            assert hull[:2] == [(0, d), (d-1, 0)]
            polygons += 1
            # At zeta=-epsilon for odd n, and at zeta=1 in the dyadic
            # case, the shifted polynomial has rational coefficients.
            for c in (-30, -14, -10, -6, -5, -3, 3, 5, 6, 10, 14, 30):
                if gcd(n, c) != p:
                    continue
                for epsilon in (-1, 1):
                    if p % 2 and n % 2 == 0 and epsilon == 1:
                        continue  # This cluster needs a nonrational Teichmuller lift.
                    zeta = -epsilon if n % 2 else 1
                    coefficients = [comb(n, i)*zeta**(n-i) for i in range(n+1)]
                    coefficients[0] += c*zeta+epsilon
                    coefficients[1] += c
                    points = [(i, vp(a, p)) for i, a in enumerate(coefficients) if a]
                    hull = lower_hull(points)
                    if p == 2 and epsilon == 1:
                        assert hull[:3] == [(0, vp(c+2, 2)), (1, 1), (d, 0)]
                    else:
                        assert hull[:2] == [(0, 1), (d, 0)]
                    polygons += 1
    print(f"local clusters: {identities} binomial valuations and {polygons} Newton polygons")


def check_discriminant_bounds():
    # B(N)=(pi/4)*(N^N/N!)^(2/N).  Use the rational lower bound pi>157/50.
    for n, bound in ((3, Fraction(2)), (12, Fraction(4)), (600, Fraction(57, 10))):
        assert Fraction(157, 200)**n * Fraction(n**n, factorial(n))**2 > bound**n
    assert 2**4 < 3**3
    assert 3**9 < 4**8
    assert Fraction(5)**25 < Fraction(27, 5)**24
    print("discriminant bounds: six strict root-discriminant inequalities")


def check_residue_multiplicities():
    count = 0
    examples = ((4, 6), (8, -6), (9, 3), (12, 10), (18, -3), (25, 5), (50, -5), (75, 5))
    for n, c in examples:
        p = gcd(n, c)
        assert p in (2, 3, 5) and n % (p*p) == 0
        for epsilon in (-1, 1):
            for ell in sp.primerange(2, 100):
                if ell == p:
                    continue
                f = sp.Poly(X**n+c*X+epsilon, X, modulus=ell)
                common = sp.gcd(f, f.diff())
                assert common.degree() <= 1
                if common.degree() == 1:
                    assert sp.gcd(common, f.diff().diff()).degree() == 0
                    assert ell != 2
                count += 1
    print(f"away-prime inertia: {count} exact residue multiplicity checks")


def factor_degrees(n, c, epsilon, ell):
    f = sp.Poly(X**n+c*X+epsilon, X, modulus=ell)
    assert sp.gcd(f, f.diff()).degree() == 0
    return sorted(int(h.degree()) for h, multiplicity in sp.factor_list(f)[1]
                  for _ in range(multiplicity))


def check_group_certificates():
    # Perron proves transitivity. A prime cycle of length >n/2 rules out
    # proper blocks; a transposition then proves S_n by its conjugate graph.
    cases = (
        (9, 3, 1, (11, [1, 3, 5]), (13, [2, 7])),
        (12, 10, -1, (71, [1, 4, 7]), (73, [2, 3, 7])),
        (25, 5, 1, (19, [1, 11, 13]), (53, [2, 3, 7, 13])),
        (50, 5, -1, (2, [2, 5, 14, 29]), (3, [2, 3, 45])),
    )
    for n, c, epsilon, prime_certificate, transposition_certificate in cases:
        ell, degrees = prime_certificate
        assert factor_degrees(n, c, epsilon, ell) == degrees
        assert any(sp.isprime(r) and n < 2*r and r < n-2 for r in degrees)
        ell, degrees = transposition_certificate
        assert factor_degrees(n, c, epsilon, ell) == degrees
        assert degrees.count(2) == 1 and all(r == 2 or r % 2 for r in degrees)
    print("independent finite group certificates: S_9, S_12, S_25, S_50")


def check_prime_degree_ranges():
    polygons = differents = 0
    for p in sp.primerange(5, 100):
        for c in (p*p, -p*p, p**3, 2*p*p):
            coefficients = [comb(p, i)*(-1)**(p-i) for i in range(p+1)]
            coefficients[0] += 1-c
            coefficients[1] += c
            hull = lower_hull([(i, vp(a, p)) for i, a in enumerate(coefficients) if a])
            assert hull == [(0, vp(c, p)), (1, 1), (p, 0)]
            polygons += 1
        for k in (p-1, 2*p-1, p*p-1):
            # In the Eisenstein field E, v_E(p)=p and the shifted root has
            # valuation 1. The derivative terms have a unique minimum p+1.
            coefficients = [p*comb(p-1, i)*(-1)**(p-1-i) for i in range(p)]
            coefficients[0] += p*k
            weights = [p*vp(a, p)+i for i, a in enumerate(coefficients) if a]
            assert min(weights) == p+1 and weights.count(p+1) == 1
            differents += 1
        # The odd-prime trinomial discriminant modulo eight.
        for c in range(8):
            delta = (-1)**((p-1)//2)*(p**p+(p-1)**(p-1)*c**p)
            assert delta % 8 == ((-1)**((p-1)//2)*p) % 8
    regular = []
    for p in sp.primerange(5, 100):
        if all(int(sp.numer(sp.bernoulli(i))) % p for i in range(2, p-2, 2)):
            regular.append(p)
    assert regular == [5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 43, 47, 53, 61, 71, 73, 79, 83, 89, 97]
    complete = [p for p in regular if p % 8 != 1]
    assert complete == [5, 7, 11, 13, 19, 23, 29, 31, 43, 47, 53, 61, 71, 79, 83]
    print(f"prime-degree ranges: {polygons} tame polygons, {differents} exact differents")
    print("regular primes below 100 with all Perron coefficients complete:", complete)


def check_analytic_extension():
    # These are the published lower bounds, not values computed by this
    # program. Odlyzko's 1976 Table 2 and its description (ii) state that
    # they apply unconditionally to all signatures in every degree >= n.
    lower_bound_480 = Fraction(20023, 1000)
    assert lower_bound_480 > 20
    valuations = 0
    for p in (7, 11, 13, 17, 19):
        # Any surviving wild quotient has degree >= p^2*(p^2-1),
        # but its local root-discriminant upper bound is below 20.
        assert p*p*(p*p-1) > 480
        assert p**(p*p) < 20**(p*p-1)
        for n in range(p*p, 1001, p*p):
            e = vp(n, p)
            d = p**e
            for i in range(1, d):
                assert vp(comb(n, i), p) == e-vp(i, p)
                valuations += 1
            assert comb(n, d) % p
    print(f"analytic extension: five exact bound comparisons and {valuations} binomial valuations")


def check_single_valuation_extension():
    # Each value is a downward-rounded, unconditional Odlyzko Table 2
    # input. The program checks comparisons, not the analytic theorem.
    bounds = {6: Fraction(4549, 1000), 8: Fraction(5646, 1000),
              18: Fraction(9280, 1000), 20: Fraction(9779, 1000),
              42: Fraction(13172, 1000), 100: Fraction(16454, 1000),
              110: Fraction(16756, 1000), 240: Fraction(18788, 1000),
              280: Fraction(19104, 1000), 1200: Fraction(21059, 1000)}
    comparisons = 0
    for p, row in ((3, 18), (5, 100), (7, 100), (11, 1200), (13, 1200)):
        assert p*p*(p-1) >= row
        assert p**(p+1) < bounds[row]**(p-1)
        comparisons += 1
    assert 3**7 < bounds[6]**6
    comparisons += 1
    for p, row in ((5, 20), (7, 20), (11, 110), (13, 110)):
        assert p*(p-1) >= row
        assert p**p < bounds[row]**(p-1)
        comparisons += 1
    exceptional = (
        (3, 1, 6, [3]), (3, 2, 8, [6]),
        (5, 1, 20, [10]), (5, 2, 20, []),
        (7, 1, 42, [21]), (7, 2, 42, []),
        (11, 1, 110, [55]), (11, 2, 110, []),
        (13, 1, 240, [78, 156, 234]), (13, 2, 280, [156]),
    )
    for p, delta, row, remaining in exceptional:
        t = (p-1)//2
        inertia = delta*p*t
        different = inertia-1+delta*(p-1)
        assert p**different < bounds[row]**inertia
        assert list(range(inertia, row, inertia)) == remaining
        # The final different tower is an exact identity.
        assert Fraction(different-(delta*t-1), delta*t) == p+1
        comparisons += 1
    assert 13 < bounds[6]**2
    comparisons += 1
    residues = differents = polygons = 0
    for p in (3, 5, 7, 11, 13):
        for m in range(1, 10):
            if m % p == 0:
                continue
            n = p*m
            for k in range(1, p):
                for epsilon in (-1, 1):
                    exceptional_residue = epsilon*m*pow(k, -1, p) % p
                    occurs = pow(exceptional_residue, m, p) == (-epsilon) % p
                    criterion = pow(k, m, p) == (-epsilon**(m-1)*pow(m, m, p)) % p
                    assert occurs == criterion
                    residues += 1
                    for residue in range(1, p):
                        if pow(residue, m, p) != (-epsilon) % p:
                            continue
                        # Hensel lift the cluster center modulo p^2.
                        zeta = next(residue+p*a for a in range(p)
                                    if pow(residue+p*a, m, p*p) == (-epsilon) % (p*p))
                        coefficients = [p*m*comb(n-1, i)*zeta**(n-1-i)
                                        for i in range(n)]
                        coefficients[0] += p*k
                        weights = [p*vp(a, p)+i for i, a in enumerate(coefficients) if a]
                        expected = p+1 if residue == exceptional_residue else p
                        assert min(weights) == expected and weights.count(expected) == 1
                        differents += 1
                        points = [(0, expected)]
                        points.extend((i-1, p*vp(comb(n, i), p)) for i in range(2, n+1))
                        assert lower_hull(points)[:2] == [(0, expected), (p-1, 0)]
                        polygons += 1
    print(f"single degree valuation: {comparisons} exact bound comparisons, "
          f"{residues} residue criteria, {differents} differents, {polygons} Newton edges")


if __name__ == "__main__":
    check_local_clusters()
    check_discriminant_bounds()
    check_residue_multiplicities()
    check_group_certificates()
    check_prime_degree_ranges()
    check_analytic_extension()
    check_single_valuation_extension()
    print("All fifth Perron checks passed.")
