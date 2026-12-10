#!/usr/bin/env python3
"""Exact checks for the complete Carlitz irreducibility proof.

These finite checks are safeguards against transcription/identity mistakes;
they are not substitutes for the uniform arguments in
content/named-updates/2026-12-10-carlitz/carlitz-complete-irreducibility.html.
The supplied manuscript's checker is retained, with independently reviewed
scope counterexamples added for the web edition of 10 December 2026.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial
import json
import time

import sympy as sp


def plus_shift(dest, source, shifts):
    for exponent, coefficient in source.items():
        for shift in shifts:
            dest[exponent + shift] += coefficient


def carlitz_rows(nmax):
    rows = [[Counter({0: 1})]]
    for n in range(2, nmax + 1):
        prev = rows[-1]
        row = []
        for k in range(n):
            p = Counter()
            if k < n - 1:
                plus_shift(p, prev[k], range(k + 1))
            if k:
                plus_shift(p, prev[k - 1], range(k, n))
            row.append(p)
        rows.append(row)
    return rows


def permutation_polynomial(n):
    row = [Counter() for _ in range(n)]
    for p in permutations(range(n)):
        descent_positions = [i + 1 for i in range(n - 1) if p[i] > p[i + 1]]
        row[len(descent_positions)][sum(descent_positions)] += 1
    return row


def boundary_rows(nmax, depth=3):
    """Independently use the recurrence after extracting its smallest power."""
    rows = [[[1] + [0] * (depth - 1)]]
    for n in range(2, nmax + 1):
        prev = rows[-1]
        row = [[0] * depth for _ in range(n)]
        for k in range(n):
            for old_k, length in ((k, k + 1), (k - 1, n - k)):
                if 0 <= old_k < n - 1:
                    for degree in range(depth):
                        row[k][degree] += sum(prev[old_k][degree - shift]
                                              for shift in range(min(length, degree + 1)))
        rows.append(row)
    return rows


def coeff(n, k, which, boundary):
    return boundary[n - 1][k][which] if 0 <= k < n else 0


def branch_two_terms_direct(n, j, boundary):
    """Hensel lift the original T polynomial, without the root-sum formula."""
    c = lambda k: F(coeff(n, k, 0, boundary))
    d = lambda k: F(coeff(n, k, 1, boundary))
    u0 = -c(j - 1) / c(j)
    g1 = c(j - 2) / u0 + d(j - 1) + d(j) * u0 + c(j + 1) * u0**2
    u1 = -g1 / c(j)
    return -1 / u0, u1 / u0**2


def check_arithmetic(kmax=4000, amax=4000):
    hits = []
    for k in range(2, kmax + 1):
        m = k + 1
        for a in range(3, amax + 1):
            d = (a - 1) * k + 1
            # Divisibility needed before either epsilon can work.
            if a * a * m % d:
                continue
            denominator = m * d
            for epsilon in (0, 1):
                numerator = a * (a - epsilon) * d - a * a * m
                if numerator % denominator == 0:
                    hits.append([a, k, epsilon, numerator // denominator])
    return hits


def main():
    started = time.time()
    output = {}
    full = carlitz_rows(12)
    for n in range(1, 9):
        assert full[n - 1] == permutation_polynomial(n), n
    output['permutation_enumeration'] = {'n': [1, 8], 'status': 'exact match'}

    boundary = boundary_rows(200)
    for n, row in enumerate(boundary, 1):
        for k, (c, d, f) in enumerate(row):
            assert c == comb(n - 1, k), (n, k, 'c')
            assert d == (n + 1) * comb(n - 1, k) - comb(n + 1, k + 1), (n, k, 'd')
    output['boundary_coefficients'] = {'n': [1, 200], 'status': 'exact match'}

    checked = 0
    for n in range(3, 201):
        for j in range(1, n):
            r, b = branch_two_terms_direct(n, j, boundary)
            assert r == F(n - j, j), (n, j, 'r')
            assert b == F(n*n*(n-2*j), j*j*(j+1)*(n-j+1)), (n, j, 'b')
            checked += 1
    output['independent_hensel_coefficients'] = {'branches': checked, 'n': [3, 200], 'status': 'exact match'}

    output['arithmetic_hits'] = check_arithmetic()
    assert output['arithmetic_hits'] == [[4, 5, 1, 1]]
    output['arithmetic_box'] = {'a': [3, 4000], 'k': [2, 4000]}

    t, q, z = sp.symbols('T q z')
    factor_degrees = {}
    for n in range(3, 13):
        C = sp.Poly.from_dict({(k, power): count for k, row in enumerate(full[n - 1])
                              for power, count in row.items()}, (t, q)).as_expr()
        factors = sp.factor_list(C)[1]
        degrees = sorted((sp.degree(factor, t), multiplicity) for factor, multiplicity in factors)
        expected = [(n - 1, 1)] if n % 2 else [(1, 1), (n - 2, 1)]
        assert degrees == expected, (n, degrees)
        factor_degrees[n] = [list(map(int, deg)) for deg in degrees]
    output['bivariate_factorization_T_degrees'] = factor_degrees

    # Reconstruct all relevant local data of the n=20 exceptional branch.
    output['n20_boundary_table'] = {k: boundary[19][k] for k in range(3, 8)}
    c = lambda k: sp.Integer(coeff(20, k, 0, boundary))
    d = lambda k: sp.Integer(coeff(20, k, 1, boundary))
    f = lambda k: sp.Integer(coeff(20, k, 2, boundary))
    f0 = c(4)*z**2 - c(5)*z
    f1 = -c(3)*z**3 + d(4)*z**2 - d(5)*z + c(6)
    f2 = -d(3)*z**3 + f(4)*z**2 - f(5)*z + d(6)
    alpha = -f1.subs(z, 3) / sp.diff(f0,z).subs(z,3)
    beta = -(sp.diff(f0,z,2).subs(z,3)*alpha**2/2 + sp.diff(f1,z).subs(z,3)*alpha + f2.subs(z,3)) / sp.diff(f0,z).subs(z,3)
    trace0 = beta + sp.Rational(160,189)
    trace1 = trace0 + sp.Rational(13,7)
    output['n20_local'] = {key: str(value) for key, value in {
        'F0': f0, 'F1': f1, 'F2': f2, 'alpha': alpha, 'beta': beta,
        'trace_q7_without_7': trace0, 'trace_q7_with_7': trace1,
    }.items()}
    assert alpha == sp.Rational(5,3)
    assert beta == -sp.Rational(1805,1836)
    assert trace0 == -sp.Rational(65,476)
    assert trace1 == sp.Rational(117,68)

    # Derive ordinary Eulerian coefficients separately from the n-recurrence.
    E = [1]
    for n in range(2,21):
        E = [sum(((k+1)*E[k] if k < len(E) else 0,
                  (n-k)*E[k-1] if k > 0 else 0)) for k in range(n)]
    Epoly = sp.Poly(sum(c*t**i for i,c in enumerate(E)), t)
    P, remainder = sp.div(Epoly, sp.Poly(1+t,t))
    assert remainder.is_zero
    shifted = sp.Poly(P.as_expr().subs(t,1+z),z)
    assert shifted.degree() == 18
    assert shifted.LC() == 1
    assert all(coefficient % 19 == 0 for coefficient in shifted.all_coeffs()[1:])
    constant = int(shifted.TC())
    assert constant == factorial(20)//2
    assert constant % 19 == 0 and constant % (19*19) != 0
    output['n20_eisenstein'] = {'degree': 18, 'leading': 1, 'prime': 19,
                              'constant': constant, 'constant_div_19_mod_19': (constant//19)%19,
                              'status': 'all Eisenstein conditions exact'}
    # Symbolic identities used in the all-index argument.
    nn, jj, aa, kk = sp.symbols('n j a k')
    rj = (nn-jj)/jj
    rprev = (nn-jj+1)/(jj-1)
    rnext = (nn-jj-1)/(jj+1)
    bj = nn**2*(nn-2*jj)/(jj**2*(jj+1)*(nn-jj+1))
    assert sp.factor(nn*(rnext-rj**2/rprev)-bj) == 0
    mm, dd = kk+1, (aa-1)*kk+1
    rr0 = aa**2/mm-aa**2/dd
    rr1 = aa*(aa-1)/mm-aa**2/dd
    assert sp.factor(rr0-aa**2*(aa-2)*kk/(mm*dd)) == 0
    assert sp.factor((rr1+aa)/kk-aa*(aa-1)*(aa+kk-1)/(mm*dd)) == 0
    MM = (kk-1)**2*(kk+1)
    assert sp.expand((2*kk+1)*(kk*(kk-1)/2+1)-MM-kk*(kk+5)/2) == 0
    assert sp.factor((rr0/kk).subs(aa,kk*(kk-1))-kk**2*(kk-2)/(kk+1)) == 0
    assert sp.factor(((rr1+aa)/kk).subs(aa,kk*(kk-1))-kk*(kk**2-kk-1)/(kk+1)) == 0
    assert sp.factor(((rr1+aa)/kk).subs(aa,kk-1)-(2-6/(kk+1))) == 0
    output['all_index_symbolic_identities'] = '8 exact zero differences'

    # Uniform two-layer closure at n=20 (no third coefficient).
    r = lambda j: F(20-j,j)
    b = lambda j: F(400*(20-2*j),j*j*(j+1)*(21-j))
    force7 = [r(5)*b(6)+b(5)*r(6)+e*r(5)*r(7) for e in (0,1)]
    assert force7 == [F(45,7),F(12)]
    assert r(5)*r(6)*r(7)*r(8) == F(39,2)
    leading = r(1)*r(2)*r(3)*r(4)*r(8)
    assert leading == 5814
    relative = sum(b(j)/r(j) for j in (1,2,3,4,8))
    bad = [leading*relative+e*r(1)*r(2)*r(3)*r(4)*r(9) for e in (0,1)]
    assert bad == [F(3433490,39),F(1206082,13)]
    assert all(v.denominator % 13 == 0 for v in bad)
    output['n20_two_layer'] = {'force_branch_7':list(map(str,force7)),
        'branch_8_leading_coefficient':'39/2',
        'complement_coefficients':list(map(str,bad)),
        'status':'both complementary coefficients nonintegral'}

    # The first layer alone does not imply the theorem.
    P6 = (1+q**3*t)*(1+5*q*t+q**6*t**2)*(1+2*q**2*t+q**6*t**2)
    P6 = sp.Poly(sp.expand(P6),t)
    for k in range(6):
        qpoly = sp.Poly(P6.nth(k),q)
        power = min((e[0] for e,c in qpoly.terms() if c))
        assert power == k*(k+1)//2
        assert qpoly.nth(power) == comb(5,k)
    output['first_layer_counterexample'] = 'same leading boundary; three nonconstant factors'

    # Exact boundaries of the two-layer and rational-base-change statements.
    def check_layers(expression, n):
        polynomial = sp.Poly(sp.expand(expression), t)
        assert polynomial.degree() == n - 1 and polynomial.nth(0) == 1
        for k in range(n):
            coefficient = sp.Poly(polynomial.nth(k), q)
            e = k*(k+1)//2
            assert all(coefficient.nth(j) == 0 for j in range(e))
            assert coefficient.nth(e) == comb(n-1,k)
            assert coefficient.nth(e+1) == (n+1)*comb(n-1,k)-comb(n+1,k+1)

    nonintegral = (1+(4*q+sp.Rational(15,2)*q**2)*t+q**5*t**2)*(1+(sp.Rational(3,2)*q**2+sp.Rational(19,16)*q**3)*t+q**5*t**2)
    check_layers(nonintegral, 5)
    assert sp.Poly(nonintegral,t).nth(4) == q**10
    varying_central = (1+(q**2+q**4)*t)*(1+(3*q+4*q**2+3*q**3)*t+q**4*t**2)
    check_layers(varying_central, 4)
    assert sp.Poly(varying_central,t).nth(3) == q**6+q**8
    s = sp.symbols('s')
    denominator = 3-4*s-4*s**2
    phi = 8*s/denominator
    square_root = (3+4*s**2)/denominator
    assert sp.cancel(phi**2+phi+1-square_root**2) == 0
    C3 = 1+2*q*(1+q)*t+q**3*t**2
    y_plus = 16*s*(3+2*s)/denominator**2
    y_minus = 32*s**2*(1-2*s)/denominator**2
    assert sp.cancel(C3.subs(q,phi)-(1+y_plus*t)*(1+y_minus*t)) == 0
    assert C3.subs(q,-1) == 1-t**2
    output['scope_counterexamples'] = {
        'integrality_required': 'reducible n=5 example with rational higher coefficients',
        'monomial_leading_required': 'varying central factor at n=4',
        'denominator_degree_required': 'degree-two rational base change splits R3 exactly',
        'numeric_specialization_separate': 'R3(T,-1)=1-T^2',
        'status': 'all exact identities verified',
    }
    output['elapsed_seconds'] = round(time.time() - started, 3)
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
