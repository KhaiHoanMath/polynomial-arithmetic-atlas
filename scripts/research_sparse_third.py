#!/usr/bin/env python3
"""Exact certificates for the unrestricted prime-degree quadrinomial theorem.

The proof is in content/named-updates/2026-12-07-third/sparse.html.
Default checks include every odd exponent pair in degrees 17 and 257 for
the characteristic-two Fermat obstruction. They use exact polynomial bit
arithmetic, not an unverified finite-field factorization table.

The optional --full-discriminants checks all 8128 degree-257 discriminants
as integers. This is deliberately separate: it is an exhaustive finite
certificate, not an input to the universal A_p/S_p classification.
"""

from __future__ import annotations

import argparse
from hashlib import sha256
from functools import lru_cache
from itertools import product
from math import factorial, gcd, isqrt, lcm
from time import monotonic
import warnings

import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning


X, P, C0 = sp.symbols("X P C0")
warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)


def shapes(p: int):
    """Exactly the strict odd pairs p>a>b>0, without endpoint duplication."""
    for a in range(3, p, 2):
        for b in range(1, a, 2):
            yield a, b


def polynomial(p: int, a: int, b: int, sign: int = 1):
    assert p > a > b > 0 and p % 2 == a % 2 == b % 2 == 1
    assert sign in (-1, 1)
    return sp.Poly.from_dict({(p,): 1, (a,): 1, (b,): 1, (0,): sign}, X)


def gf2_rem(a: int, b: int) -> int:
    """Remainder of bit-encoded polynomials over F_2."""
    assert b > 0
    degree = b.bit_length() - 1
    while a.bit_length() - 1 >= degree:
        a ^= b << (a.bit_length() - 1 - degree)
    return a


def gf2_gcd(a: int, b: int) -> int:
    while b:
        a, b = b, gf2_rem(a, b)
    return a


def gf2_square(a: int) -> int:
    """Square by inserting one zero bit between consecutive coefficients."""
    answer = 0
    while a:
        lowest = a & -a
        a -= lowest
        answer ^= 1 << (2 * (lowest.bit_length() - 1))
    return answer


def gf2_frobenius_x(modulus: int, iterations: int) -> int:
    """Return X^(2^iterations) modulo modulus."""
    value = 2
    for _ in range(iterations):
        value = gf2_rem(gf2_square(value), modulus)
    return value


def gf2_to_sympy(bits: int):
    return sp.Poly.from_dict(
        {(j,): 1 for j in range(bits.bit_length()) if bits >> j & 1},
        X, modulus=2,
    )


def check_binary_arithmetic() -> int:
    """Compare the independent bit implementation with polynomial division."""
    count = 0
    for p in (5, 7, 11, 17):
        for a, b in shapes(p):
            bits = (1 << p) | (1 << a) | (1 << b) | 1
            modulus = polynomial(p, a, b).set_modulus(2)
            value = sp.Poly(X, X, modulus=2)
            for j in range(1, 9):
                value = (value * value).rem(modulus)
                assert gf2_to_sympy(gf2_frobenius_x(bits, j)) == value
                bit_gcd = gf2_gcd(bits, gf2_frobenius_x(bits, j) ^ 2)
                assert gf2_to_sympy(bit_gcd) == modulus.gcd(value-sp.Poly(X, X, modulus=2))
                count += 1
    return count


def check_fermat_remainders() -> dict[int, int]:
    """Exhaust all strict odd pairs in degrees 17 and 257.

    The theorem shows that a projective candidate forces the remainder to
    vanish. These checks identify every shape for which that obstruction
    vanishes. The surviving shape has discriminant 3 modulo 5 by a separate
    universal proof and certificate below.
    """
    counts = {}
    for e in (4, 8):
        q = 1 << e
        p = q + 1
        candidates = []
        count = 0
        for a, b in shapes(p):
            f = (1 << p) | (1 << a) | (1 << b) | 1
            remainder = gf2_frobenius_x(f, 2 * e) ^ 2
            if remainder == 0:
                # The only surviving shape also has the exact projective
                # Frobenius pattern: 1^(1) (2e)^(q/(2e)). All proper
                # subfields of F_(q^2) lie in F_q because 2e is a 2-power.
                assert gf2_gcd(f, gf2_frobenius_x(f, e) ^ 2) == 0b11
                candidates.append((a, b))
            count += 1
        assert count == (q // 2) * (q // 2 - 1) // 2
        assert candidates == [(p - 2, 1)], (p, candidates)
        counts[p] = count
    assert counts == {17: 28, 257: 8128}
    return counts


def check_discriminant_determinants() -> int:
    """Independent determinant and polynomial-discriminant computations."""
    count = 0
    for p in (5, 7, 11, 13):
        for a, b in shapes(p):
            f = polynomial(p, a, b)
            companion = sp.zeros(p)
            for j in range(p - 1):
                companion[j + 1, j] = 1
            for j in (0, a, b):
                companion[j, p - 1] = -1
            assert companion.det() == -1
            matrix = (p * sp.eye(p)
                      + (p - a) * companion**a
                      + (p - b) * companion**b)
            determinant = (-1)**((p - 1)//2) * matrix.det(method="domain-ge")
            disc = int(f.discriminant())
            assert determinant == disc
            assert disc % 2 == 1
            assert (disc < 0) == (p % 4 == 3)
            assert polynomial(p, a, b, -1).discriminant() == disc
            count += 1
    return count


def check_small_symmetric_seed() -> None:
    f = polynomial(5, 3, 1)
    assert int(f.discriminant()) == 4477 == 11**2 * 37
    quadratic = sp.Poly(X**2 - 2*X - 1, X, modulus=5)
    cubic = sp.Poly(X**3 + 2*X**2 + X - 1, X, modulus=5)
    assert quadratic * cubic == f.set_modulus(5)
    assert all(int(quadratic.eval(t)) % 5 for t in range(5))
    assert all(int(cubic.eval(t)) % 5 for t in range(5))
    assert quadratic.gcd(cubic).degree() == 0


def check_fermat_extreme_congruence() -> int:
    """Check the finite-field identities used for every p=17 mod 120."""
    qpoly = sp.Poly(3*X**2 + X + 2, X, modulus=5)
    assert int(qpoly.discriminant()) % 5 == 2
    assert qpoly.is_irreducible
    assert sp.Poly(X**24 - 1, X, modulus=5).rem(qpoly).is_zero
    assert (sp.Poly(2*X**16 + 1, X, modulus=5).rem(qpoly)
            == sp.Poly(X + 1, X, modulus=5))
    # Trace(beta)=3 and norm(beta)=4; norm(beta+1)=3 in F_5.
    assert (1 + 3 + 4) % 5 == 3
    count = 0
    for n in (17, 137, 257, 377, 497, 617):
        assert n % 120 == 17
        f = polynomial(n, n - 2, 1)
        assert int(f.discriminant()) % 5 == 3
        reduced = f.set_modulus(5)
        derivative = sp.Poly(2*X**(n-1) + 1, X, modulus=5)
        assert reduced.diff() == derivative
        assert int(derivative.resultant(qpoly)) % 5 == 3
        count += 1
    return count


def check_inertia_identity() -> tuple[int, int]:
    first = 2*P*(P-2) - C0*P**2 - 2*P**2
    assert sp.expand(first + P*(C0*P+4)) == 0
    second = (P-2)**2 - 2*C0*P*(P-2) - P**2
    assert sp.simplify(second.subs(C0, -4/P) - 4*(P-3)) == 0
    shapes_checked = reductions_checked = 0
    for p in sp.primerange(7, 20):
        for a, b in shapes(p):
            f = polynomial(p, a, b)
            mod2 = f.set_modulus(2)
            assert mod2.gcd(mod2.diff()).degree() == 0
            assert (sp.Poly(X, X, modulus=2) * mod2.diff()
                    - mod2 - sp.Poly(1, X, modulus=2)).is_zero
            for ell in sp.primerange(3, 20):
                _, factors = f.set_modulus(ell).sqf_list()
                odd_degree = sum(g.degree() for g, exponent in factors
                                 if exponent % 2)
                # This allows coinciding clusters and repeated roots of h.
                assert odd_degree != 1, (p, a, b, ell)
                reductions_checked += 1
            shapes_checked += 1
        g = X**p + X**(p-2) + X
        identity = sp.Poly((X**2-C0)*sp.diff(g, X)**2
                           - p**2*(g**2-1), X)
        assert sp.expand(identity.nth(2*p-2)
                         - (2*p*(p-2)-C0*p**2-2*p**2)) == 0
        assert sp.expand(identity.nth(2*p-4)
                         - ((p-2)**2-2*C0*p*(p-2)-p**2)) == 0
        if p >= 11:
            assert sp.expand(identity.nth(2*p-6) + C0*(p-2)**2) == 0
    return shapes_checked, reductions_checked


def transpose_pairs(v, pairs):
    out = list(v)
    for i, j in pairs:
        out[i], out[j] = out[j], out[i]
    return out


def alternating_module_certificate(v, ell):
    """Construct the actual two-double-transposition difference certificate."""
    p = len(v)
    assert p >= 7 and len(set(v)) > 1
    i = 0
    j = next(j for j in range(1, p) if v[j] != v[i])
    k, l = [k for k in range(p) if k not in (i, j)][:2]
    moved = transpose_pairs(v, ((i, j), (k, l)))
    w = [(a - b) % ell for a, b in zip(moved, v)]
    assert w[i] != 0  # also essential in characteristic two
    assert sum(bool(a) for a in w) <= 4
    zeros = [j for j, a in enumerate(w) if a == 0]
    assert len(zeros) >= 3
    r = next(i for i, a in enumerate(w) if a)
    s, t, u = zeros[:3]
    moved_again = transpose_pairs(w, ((r, s), (t, u)))
    difference = [(a-b) % ell for a, b in zip(moved_again, w)]
    assert difference[r] == -w[r] % ell
    assert difference[s] == w[r]
    assert all(difference[j] == 0 for j in range(p) if j not in (r, s))
    return difference


def check_alternating_modules() -> int:
    count = 0
    # Exhaust the boundary degree in both dangerous small characteristics.
    for ell in (2, 3):
        for v in product(range(ell), repeat=7):
            if len(set(v)) == 1:
                continue
            alternating_module_certificate(v, ell)
            count += 1
    # Exercise characteristic equal to p, including the quotient A/T.
    for p in (7, 11, 13, 17):
        for ell in (2, 3, 5, p):
            for support in range(1, p):
                vector = [1]*support + [0]*(p-support)
                alternating_module_certificate(vector, ell)
                count += 1
            assert (p % ell == 0) == (ell == p)
            # A three-cycle acts nontrivially on A/(A intersect T).
            vector = [1, -1] + [0]*(p-2)
            moved = [0, 1, -1] + [0]*(p-3)
            difference = [(a-b) % ell for a, b in zip(moved, vector)]
            assert any(difference) and len(set(difference)) > 1
            assert sum(difference) % ell == 0
    return count


def check_projective_counts() -> int:
    count = 0
    for d in (3, 5, 7):
        for q in (2, 3, 4, 5, 7, 8, 9, 11, 16, 25, 27):
            if q % 2:
                for r in range(1, d):
                    fixed = (q**r-1)//(q-1) + (q**(d-r)-1)//(q-1)
                    assert fixed >= q+2
                    count += 1
            else:
                fixed = (q**((d+1)//2)-1)//(q-1)
                assert fixed >= q+1
                count += 1
    # Check the sign of an elementary F_2 transvection on its actual points.
    for e in range(3, 10):
        image = [x ^ ((x >> 1 & 1) << 0) for x in range(1 << e)]
        exchanged_pairs = sum(image[x] != x for x in range(1 << e)) // 2
        assert exchanged_pairs == 2**(e-2)
        assert exchanged_pairs % 2 == 0
    return count


def check_outer_involutions() -> int:
    """Enumerate the outer involutions in PGL_2(F_16) times Frob_4.

    This independently checks the fixed-point input at the first Fermat
    degree. The written descent proof, rather than this enumeration,
    proves the assertion over every finite field of square order.
    """
    modulus = sp.Poly(X**4+X+1, X, modulus=2)
    verify_finite_field_irreducibility(modulus, 2)

    def multiply(a, b):
        value = 0
        while b:
            if b & 1:
                value ^= a
            a <<= 1
            b >>= 1
        return gf2_rem(value, 0b10011)

    table = [[multiply(a, b) for b in range(16)] for a in range(16)]
    inverse = {a: next(b for b in range(1, 16) if table[a][b] == 1)
               for a in range(1, 16)}
    fourth = [table[table[a][a]][table[a][a]] for a in range(16)]
    assert sum(fourth[a] == a for a in range(16)) == 4
    count = 0
    for a, b, c, d in product(range(16), repeat=4):
        # Determinant-one representatives are unique in PGL_2(F_16).
        if table[a][d] ^ table[b][c] != 1:
            continue
        ap, bp, cp, dp = (fourth[z] for z in (a, b, c, d))
        norm = (table[a][ap] ^ table[b][cp],
                table[a][bp] ^ table[b][dp],
                table[c][ap] ^ table[d][cp],
                table[c][bp] ^ table[d][dp])
        if norm != (1, 0, 0, 1):
            continue
        image = []
        for x in range(16):
            numerator = table[a][fourth[x]] ^ b
            denominator = table[c][fourth[x]] ^ d
            image.append(table[numerator][inverse[denominator]] if denominator else 16)
        image.append(table[a][inverse[c]] if c else 16)
        assert sorted(image) == list(range(17))
        assert all(image[image[x]] == x for x in range(17))
        assert sum(image[x] == x for x in range(17)) == 5
        count += 1
    assert count == 68
    return count


def units(n):
    return [u for u in range(n) if gcd(u, n) == 1]


def check_power_groups() -> int:
    count = 0
    for p in (5, 7, 13):
        for m in (1, 2, 3, 4, 5, 6, 7, 10, 13, 14, 26, 49, 65, 169):
            two_part, odd_part = 1, m
            while odd_part % 2 == 0:
                two_part *= 2
                odd_part //= 2
            inverse = pow(p, -1, two_part) if two_part > 1 else 0
            h = lambda u: odd_part * inverse * ((u-1)//2) % m
            for u, v in product(units(2*m), repeat=2):
                composed = u*v % (2*m)
                assert (h(composed) - h(u) - u*h(v)) % m == 0
                assert (p*h(u) - odd_part*(u-1)//2) % m == 0
                assert (((composed-1)//2 - (u-1)//2
                         - u*((v-1)//2)) % m == 0)
            for alternating in ((False,) if p == 5 else (False, True)):
                group_order = factorial(p) // (2 if alternating else 1)
                plus = group_order * len(units(2*m)) * m**(p-1)
                minus = group_order * len(units(m)) * m**(p-1)
                assert plus == (1 if m % 2 else 2) * minus
                if alternating:
                    # No quadratic intersection factor in the A_p branch.
                    assert plus == factorial(p)//2 * int(sp.totient(2*m))*m**(p-1)
                count += 1
    # The degree-five quadratic field is Q(sqrt(37)), not Q(sqrt(-3)).
    for m in (1, 2, 5, 10, 37, 74, 185):
        assert (m % 37 == 0) == ((2*m) % 37 == 0)
        if m % 37 == 0:
            for u, v in product(units(37), repeat=2):
                chi = lambda t: int(sp.kronecker_symbol(37, t))
                assert chi(u*v % 37) == chi(u)*chi(v)
    return count


def certify_discriminants(p: int) -> tuple[int, str]:
    """A finite integer certificate, separate from the universal proof.

    No floating point is used: isqrt(D)^2 != D proves a positive integer
    nonsquare. The digest records the exact full table, in strict (a,b)
    order, without embedding hundreds of thousands of digits in the page.
    """
    assert sp.isprime(p) and p % 4 == 1
    digest = sha256()
    count = 0
    for a, b in shapes(p):
        disc = int(polynomial(p, a, b).discriminant())
        assert disc > 0 and isqrt(disc)**2 != disc, (p, a, b, disc)
        digest.update(f"{p},{a},{b},{disc}\n".encode("ascii"))
        count += 1
    assert count == ((p-1)//2) * (((p-1)//2)-1) // 2
    return count, digest.hexdigest()


# Independent certificates for the six binary-Stern dyadic towers.
# Each row is: large-prime cycle, transposition, and f(-X^2) certificates.
# A certificate records the residue prime and the complete factor degrees.
STERN_CERTIFICATES = {
    19: ((5, (4, 5)), (17, (2, 7)), (3, (4, 4, 4, 6))),
    23: ((3, (1, 3, 7)), (23, (1, 2, 3, 5)), (5, (2, 4, 4, 12))),
    47: ((3, (1, 2, 7, 13)), (3, (1, 2, 7, 13)), (19, (2, 4, 4, 8, 14, 14))),
    59: ((19, (6, 23)), (113, (2, 27)), (5, (6, 6, 10, 10, 10, 16))),
    67: ((31, (1, 2, 3, 8, 19)), (107, (1, 2, 5, 25)), (13, (8, 8, 8, 8, 10, 24))),
    71: ((3, (6, 10, 19)), (7, (2, 33)), (7, (4, 66))),
}


@lru_cache(None)
def binary_stern(n: int):
    if n < 2:
        return sp.Poly(n, X, domain=sp.ZZ)
    if n % 2 == 0:
        return sp.Poly.from_dict(
            {(2*i,): c for (i,), c in binary_stern(n//2).terms()}, X)
    return sp.Poly(X, X) * binary_stern(n-1) + binary_stern(n+1)


def poly_pow_mod(base, exponent: int, modulus):
    answer = sp.Poly(1, X, domain=modulus.domain)
    base = base.rem(modulus)
    while exponent:
        if exponent & 1:
            answer = (answer * base).rem(modulus)
        exponent >>= 1
        if exponent:
            base = (base * base).rem(modulus)
    return answer


def verify_finite_field_irreducibility(f, ell: int):
    """Rabin criterion, independent of the factorization routine.

    A monic degree-d polynomial is irreducible iff X^(ell^d)=X modulo f,
    and gcd(f, X^(ell^(d/r))-X)=1 for each prime r dividing d.
    """
    degree = f.degree()
    assert degree >= 1 and f.LC() == 1
    if degree == 1:
        return
    x = sp.Poly(X, X, modulus=ell)
    required = {degree//int(r) for r in sp.factorint(degree)}
    value = x
    for j in range(1, degree+1):
        value = poly_pow_mod(value, ell, f)
        if j in required:
            assert f.gcd(value-x).degree() == 0
    assert (value-x).rem(f).is_zero


def verified_factor_degrees(f, ell: int):
    reduced = f.set_modulus(ell)
    assert reduced.gcd(reduced.diff()).degree() == 0
    leading, factors = reduced.factor_list()
    reconstructed = sp.Poly(int(leading), X, modulus=ell)
    degrees = []
    for factor, multiplicity in factors:
        assert multiplicity == 1
        verify_finite_field_irreducibility(factor, ell)
        reconstructed *= factor
        degrees.append(factor.degree())
    assert reconstructed == reduced
    return tuple(sorted(degrees))


def power_cycle_degrees(degrees, exponent: int):
    answer = []
    for d in degrees:
        split = gcd(d, exponent)
        answer.extend([d//split] * split)
    return tuple(sorted(answer))


def check_binary_stern_towers() -> tuple[int, int]:
    factor_patterns = 0
    for h, (long_cycle, transposition, negative_square) in STERN_CERTIFICATES.items():
        seed = binary_stern(h)
        n = (h-1)//2
        assert seed.degree() == n and n % 2 == 1
        assert seed.LC() == seed.TC() == 1
        assert all(c in (0, 1) for c in seed.all_coeffs())
        assert verified_factor_degrees(seed, 2) == (n,)
        factor_patterns += 1
        for ell, expected in (long_cycle, transposition):
            assert verified_factor_degrees(seed, ell) == expected
            factor_patterns += 1
        prime_cycle = next(d for d in long_cycle[1]
                           if sp.isprime(d) and 2*d > n)
        exponent = lcm(*(d for d in long_cycle[1] if d != prime_cycle))
        assert gcd(exponent, prime_cycle) == 1
        assert power_cycle_degrees(long_cycle[1], exponent) == ((1,)*(n-prime_cycle)
                                                               + (prime_cycle,))
        assert transposition[1].count(2) == 1
        assert all(d == 2 or d % 2 for d in transposition[1])
        exponent = lcm(*(d for d in transposition[1] if d != 2))
        assert power_cycle_degrees(transposition[1], exponent) == (1,)*(n-2) + (2,)
        negative = sp.Poly.from_dict(
            {(2*i,): (-1)**i*c for (i,), c in seed.terms()}, X)
        ell, expected = negative_square
        assert verified_factor_degrees(negative, ell) == expected
        assert all(d % 2 == 0 for d in expected)
        factor_patterns += 1
        for j in range(5):
            m = 2**j
            substituted = sp.Poly.from_dict(
                {(m*i,): c for (i,), c in seed.terms()}, X)
            assert binary_stern(m*h) == substituted
            assert factorial(n)*int(sp.totient(2*m))*m**(n-1) == factorial(n)*m**n
            inverse = pow(n, -1, m) if m > 1 else 0
            splitting = lambda u: inverse*((u-1)//2) % m
            for u, v in product(units(2*m), repeat=2):
                assert (n*splitting(u) - (u-1)//2) % m == 0
                assert (splitting(u*v % (2*m)) - splitting(u)
                        - u*splitting(v)) % m == 0
    return len(STERN_CERTIFICATES), factor_patterns


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-discriminants", action="store_true",
                        help="also certify all 8128 degree-257 integer discriminants")
    args = parser.parse_args()
    start = monotonic()
    print("binary arithmetic cross-checks:", check_binary_arithmetic(), flush=True)
    print("discriminant determinant identities:", check_discriminant_determinants(), flush=True)
    check_small_symmetric_seed()
    print("degree-five factor and discriminant certificate: passed", flush=True)
    print("uniform modulo-five identity checks:", check_fermat_extreme_congruence(), flush=True)
    print("inertia shapes / residue primes:", check_inertia_identity(), flush=True)
    print("alternating-module certificates:", check_alternating_modules(), flush=True)
    print("projective fixed-point checks:", check_projective_counts(), flush=True)
    print("outer involutions over F_16:", check_outer_involutions(), flush=True)
    print("complete power-group checks:", check_power_groups(), flush=True)
    print("Fermat remainder certificates:", check_fermat_remainders(), flush=True)
    print("degree-17 nonsquare discriminants:", certify_discriminants(17), flush=True)
    print("binary-Stern towers / verified factor patterns:", check_binary_stern_towers(), flush=True)
    if args.full_discriminants:
        print("degree-257 nonsquare discriminants:", certify_discriminants(257), flush=True)
    print(f"All exact checks passed in {monotonic()-start:.2f} seconds.", flush=True)


if __name__ == "__main__":
    main()
