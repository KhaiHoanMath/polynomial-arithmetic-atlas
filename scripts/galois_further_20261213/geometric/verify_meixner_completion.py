#!/usr/bin/env python3
"""Exact certificates for meixner_odd_power_completion.md.

Default: reconstruct every square-root obstruction from the defining
Meixner sum, recompute the two integer resultants, and check the recorded
degree-preserving finite-field Bezout identities.  No numerical sampling
is used in this finite part of the proof.
"""
from __future__ import annotations

import json
from pathlib import Path
import time

import sympy as S

ROOT = Path(__file__).resolve().parent
Y, p, a, z, Z = S.symbols("Y p a z Z")


def canonical(expr, *gens):
    poly = S.Poly(expr, *gens, domain=S.QQ).clear_denoms()[1].primitive()[1]
    return -poly if poly.LC() < 0 else poly


def from_terms(terms):
    return sum(S.Integer(c) * a**ij[0] * z**ij[1] for ij, c in terms)


def from_vector(vec, var=a):
    return S.Poly(sum(S.Integer(c) * var**i for i, c in enumerate(vec)), var)


def meixner(n):
    result = S.Poly(0, Y)
    falling = S.Poly(1, Y)
    for j in range(n + 1):
        if j:
            falling *= S.Poly(Y - j + 1, Y)
        result += falling * S.binomial(n, j) * S.rf(a + j, n - j) * p**(n - j)
    return result


def invariant_to_z(expr):
    poly = S.Poly(S.expand(expr), p)
    result = 0
    while not poly.is_zero:
        degree = poly.degree()
        assert degree % 2 == 0
        coefficient = poly.LC()
        j = degree // 2
        result += coefficient * z**j
        poly = S.Poly(S.expand(poly.as_expr() - coefficient * (p * (p - 1))**j), p)
    assert S.expand(result.subs(z, p * (p - 1)) - expr) == 0
    return result


def reconstruct_obstructions(n):
    m = n // 2
    q = meixner(n)
    shift = S.Rational(n - 1, 2) - (a + n - 1) * p
    coefficients = [S.expand(sum(q.nth(k) * S.binomial(k, j) * shift**(k - j)
                                for k in range(j, n + 1)))
                    for j in range(n + 1)]
    root = [S.S.Zero] * (m + 1)
    root[m] = 1
    for j in range(1, m + 1):
        degree = n - j
        old = sum(root[i] * root[degree - i] for i in range(m + 1)
                  if 0 <= degree - i <= m)
        root[m - j] = S.expand((coefficients[degree] - old) / 2)
    errors = []
    for degree in (m - 1, m - 2, m - 3):
        square = sum(root[i] * root[degree - i] for i in range(m + 1)
                     if 0 <= degree - i <= m)
        errors.append(S.factor(coefficients[degree] - square))
    even, odd = errors[:2] if m % 2 else errors[1::-1]
    third = errors[2]
    odd = S.cancel(odd / (p * (p - 1) * (2 * p - 1) * (a + n - 1)))
    if not m % 2:
        third = S.cancel(third / (p * (p - 1) * (2 * p - 1)))
    return [canonical(invariant_to_z(expr), a, z) for expr in (even, odd, third)]


def check_symbolic_identities():
    for n in range(1, 9):
        q = meixner(n).as_expr()
        eq = (p * (Y + a) * q.subs(Y, Y + 1)
              + (p - 1) * Y * q.subs(Y, Y - 1)
              - (n + (2 * p - 1) * Y + a * p) * q)
        assert S.expand(eq) == 0
        assert S.expand(q.subs(p, 0) - S.prod(Y - j for j in range(n))) == 0
        assert S.expand(q.subs(p, 1) - S.rf(Y + a, n)) == 0
        assert S.expand(q.subs(Y, 0) - S.rf(a, n) * p**n) == 0
        assert S.expand(q - (-1)**n * q.subs({Y: -a - Y, p: 1 - p}, simultaneous=True)) == 0
        ode = (p * (1 - p) * S.diff(q, p, 2)
               + (1 + Y - n + (a + 2*n - 2)*p) * S.diff(q, p)
               - n * (n + a - 1) * q)
        assert S.expand(ode) == 0
        assert S.Poly(q, Y).nth(n - 1) == S.expand(-S.Rational(n*(n-1), 2) + n*(a+n-1)*p)
    # At phi=pi/2 the monic transformed polynomials have a positive
    # Jacobi recurrence; verify the exact recurrence normalization.
    prev, current = 0, 1
    for n in range(0, 8):
        normalized = S.expand((2*S.I)**n * meixner(n).as_expr().subs({Y: -a/2-S.I*Z, p: S.Rational(1, 2)}))
        assert S.expand(normalized - current) == 0
        prev, current = current, S.expand(2*Z*current - n*(n+a-1)*prev)
    # Coefficient identity in the sharp Wronskian argument.
    ss, tt, uu = S.symbols("ss tt uu")
    for m in range(1, 9):
        poly = Y**m + ss*Y**(m-1)
        if m >= 2:
            poly += tt*Y**(m-2)
        if m >= 3:
            poly += uu*Y**(m-3)
        plus, minus = poly.subs(Y, Y+1), poly.subs(Y, Y-1)
        for ell in (3, 5, 7):
            w = S.expand(-a*plus*minus + ell*Y*(Y+a)*(S.diff(plus,Y)*minus-plus*S.diff(minus,Y)))
            w = S.Poly(w, Y)
            assert w.degree() == 2*m
            assert S.expand(w.LC() + a + 2*ell*m) == 0
            expected = -2*a*ss + 4*ell*(1-m)*ss - 2*ell*m*a
            assert S.expand(w.nth(2*m-1)-expected) == 0
    print("Passed finite-series, difference, ODE, reflection, trace, Pollaczek, and Wronskian identities.", flush=True)


def check_certificates():
    data = json.loads((ROOT / "meixner_square_fiber_certificates.json").read_text())
    assert [r["n"] for r in data["certificates"]] == list(range(6, 21, 2))
    for row in data["certificates"]:
        start = time.monotonic()
        n = row["n"]
        computed = reconstruct_obstructions(n)
        recorded = [canonical(from_terms(row[key]), a, z) for key in ("F", "G", "H")]
        assert computed == recorded, n
        assert [f.degree(z) for f in recorded] == row["degrees_z"]
        f, g, h = [f.as_expr() for f in recorded]
        u = canonical(S.resultant(f, g, z), a)
        v = canonical(S.resultant(f, h, z), a)
        assert u == canonical(from_vector(row["U"]), a), n
        assert v == canonical(from_vector(row["V"]), a), n
        assert [u.degree(), v.degree()] == row["degrees_resultants"]
        prime = row["prime"]
        assert S.isprime(prime)
        um = S.Poly(u.as_expr(), a, modulus=prime)
        vm = S.Poly(v.as_expr(), a, modulus=prime)
        assert [um.degree(), vm.degree()] == [u.degree(), v.degree()]
        bu = S.Poly(from_vector(row["bezout_U"]).as_expr(), a, modulus=prime)
        bv = S.Poly(from_vector(row["bezout_V"]).as_expr(), a, modulus=prime)
        assert bu*um + bv*vm == S.Poly(1, a, modulus=prime)
        print(f"n={n}: exact obstruction polynomials and resultants; Bezout modulo {prime}; "
              f"degrees {u.degree()},{v.degree()}; {time.monotonic()-start:.2f}s", flush=True)
    print("Passed all eight uniform-in-shape square-fiber certificates.", flush=True)


def check_rational_shape_extension():
    shapes = [(u, v) for v in range(1, 6) for u in range(1, 111-20*v)
              if S.gcd(u, v) == 1]
    assert len(shapes) == 182
    assert [sum(v == d for u, v in shapes) for d in range(1, 6)] == [90, 35, 34, 15, 8]
    for n in range(21, 501):
        primes = list(S.primerange(n//2+1, n))
        assert len(primes) >= 2
        for u, v in shapes:
            assert v <= n/2 and 4*(u+(n-1)*v) < n*n
            assert any((v*(u+(n-1)*v)) % q != 0 for q in primes)
    # Verify both modular reductions for all residue shapes in selected
    # characteristics. Their all-prime proof in the note uses Lucas.
    for prime in (3, 5, 7):
        for h in range(1, prime):
            n = prime+h
            for aa in range(prime):
                qn = meixner(n).as_expr().subs(a, aa)
                qh = meixner(h).as_expr().subs(a, aa)
                residual = S.Poly(S.expand(qn-(Y**prime-Y)*qh), Y, p, modulus=prime)
                assert residual.is_zero
                slopes_n = sum(S.binomial(n,j)*S.rf(aa+j,n-j)*Y**j for j in range(n+1))
                slopes_h = sum(S.binomial(h,j)*S.rf(aa+j,h-j)*Y**j for j in range(h+1))
                residual = S.Poly(S.expand(slopes_n-Y**prime*slopes_h), Y, modulus=prime)
                assert residual.is_zero
    print("Passed 182-shape count, rational-reduction identities, and bounded prime-choice diagnostics.", flush=True)


if __name__ == "__main__":
    started = time.monotonic()
    check_symbolic_identities()
    check_certificates()
    check_rational_shape_extension()
    print(f"All exact checks completed in {time.monotonic()-started:.2f}s.", flush=True)
