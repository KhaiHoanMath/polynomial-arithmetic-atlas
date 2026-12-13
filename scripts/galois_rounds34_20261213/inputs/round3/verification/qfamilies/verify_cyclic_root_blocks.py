#!/usr/bin/env python3
"""Exact normalization and finite-group diagnostics for the cyclic-root theorem.

The infinite field-degree statements are proved in cyclic_root_blocks.tex.
This program uses exact polynomial arithmetic modulo cyclotomic polynomials
and exact permutation-group algorithms; no floating-point root computation.
"""
from __future__ import annotations
import argparse
import itertools
import json
import math
from pathlib import Path
import sympy as s
from sympy.combinatorics import Permutation, PermutationGroup

q, a, y, z, b = s.symbols('q a y z b')


def block_identities(max_order: int = 8):
    results = []
    for ell in range(1, max_order + 1):
        phi = s.Poly(s.cyclotomic_poly(ell, q), q, domain=s.ZZ[a, y, z, b])

        def red(expr):
            return s.Poly(s.expand(expr), q, domain=s.ZZ[a, y, z, b]).rem(phi).as_expr()

        def qp(j):
            return q ** (j % ell)

        nmax = 2 * ell + min(ell - 1, 2)
        U = [s.Integer(1), y - a - 1]
        for j in range(1, nmax):
            U.append(red((y - (a + 1) * qp(j)) * U[-1]
                         + a * qp(j - 1) * (1 - qp(j)) * U[-2]))
        block = y ** ell - a ** ell - 1
        asc_checks = 0
        for n in range(nmax + 1):
            m, r = divmod(n, ell)
            assert red(U[n] - block ** m * U[r]) == 0, ('ASC', ell, n)
            asc_checks += 1

        gaussian = [[s.Integer(1)]]
        for n in range(1, nmax + 1):
            prev = gaussian[-1]
            row = []
            for j in range(n + 1):
                t1 = prev[j] if j < n else 0
                t2 = qp(n - j) * prev[j - 1] if j > 0 else 0
                row.append(red(t1 + t2))
            gaussian.append(row)

        K = []
        for n in range(nmax + 1):
            poch = s.Integer(1)
            ans = s.Integer(1)
            for j in range(1, n + 1):
                poch = red(poch * (1 + a * qp(n + j - 1)))
                coefficient = (-1) ** j * qp(j * (j - 1) // 2 - (n - 1) * j)
                ans = red(ans + coefficient * gaussian[n][j] * poch * y ** j)
            K.append(ans)
        kblock = 1 - (1 - (-a) ** ell) * y ** ell
        alt_checks = 0
        for n in range(nmax + 1):
            m, r = divmod(n, ell)
            assert red(K[n] - kblock ** m * K[r]) == 0, ('alternative', ell, n)
            alt_checks += 1

        norm = s.Integer(1)
        for j in range(ell):
            norm = red(norm * (qp(j) * z - b))
        assert red(norm - (-1) ** (ell + 1) * (z ** ell - b ** ell)) == 0
        results.append({'order': ell, 'cyclotomic_degree': s.totient(ell),
                        'asc_identities': asc_checks, 'alternative_identities': alt_checks,
                        'norm_identity': True})
    return results


def root_permutation(ell: int, d: int, v, shift=0, unit=1):
    return Permutation([((shift + unit * j) % ell) * d +
                        ((unit * r + v[j]) % d)
                        for j in range(ell) for r in range(d)])


def geometric_generators(ell: int, d: int, h: int, reciprocal: bool):
    out = []
    for j in range(1, ell):
        v = [0] * ell
        v[j] = 1
        v[0] = -1
        out.append(root_permutation(ell, d, v))
    v = [0] * ell
    v[0] = h
    out.append(root_permutation(ell, d, v))
    v = [0] * ell
    if reciprocal:
        v[0] = 1
    # ell=1 reciprocal has h=1; no nontrivial seed rotation is needed.
    if ell > 1:
        out.append(root_permutation(ell, d, v, shift=1))
    return out


def exact_group_checks():
    output = []
    cases = list(itertools.product(range(1, 6), range(1, 7), [1, 2, 3, 6]))
    for ell, d, N in cases:
        for reciprocal in [False, True]:
            h = math.gcd(d, N, ell) if reciprocal else math.gcd(d, N)
            gens = geometric_generators(ell, d, h, reciprocal)
            geom = PermutationGroup(gens)
            expected = ell * d ** ell // h
            assert geom.order() == expected, (ell, d, N, reciprocal, 'order')
            expected_orbits = h if ell == 1 and not reciprocal else 1
            assert len(geom.orbits()) == expected_orbits

            # Normalized root-of-unity scalar: direct c=(-1)^(ell+1),
            # reciprocal c=-1.  This tests the actual character action.
            minus = reciprocal or ell % 2 == 0
            conductor = math.lcm(d, ell, 2 * h if minus else 1)
            arith_gens = list(gens)
            for unit in range(1, conductor + 1):
                if math.gcd(unit, conductor) != 1:
                    continue
                v = [0] * ell
                v[0] = ((unit - 1) // 2) % h if minus else 0
                arith_gens.append(root_permutation(ell, d, v, unit=unit))
            arithmetic = PermutationGroup(arith_gens)
            target = expected * int(s.totient(conductor))
            assert arithmetic.order() == target, (ell, d, N, reciprocal, 'arithmetic', conductor)
            output.append({'ell': ell, 'd': d, 'N': N,
                           'orientation': 'reciprocal' if reciprocal else 'direct',
                           'h': h, 'geometric_order': expected,
                           'geometric_orbits': expected_orbits,
                           'constant_cyclotomic_index': conductor,
                           'arithmetic_order': target})
    return output


def nonic_presentations():
    results = {}
    ell = d = h = 3
    V = root_permutation(3, 3, [1, -1, 0])
    direct_R = root_permutation(3, 3, [0, 0, 0], shift=1)
    reciprocal_R = root_permutation(3, 3, [1, 0, 0], shift=1)
    for name, R, exponent in [('heisenberg', direct_R, 3),
                               ('modular', reciprocal_R, 9)]:
        G = PermutationGroup([R, V])
        assert G.order() == 27
        orders = [g.order() for g in G.generate_schreier_sims()]
        assert math.lcm(*orders) == exponent
        center = G.center()
        assert center.order() == 3
        assert not G.is_abelian
        # SymPy multiplies permutations left-to-right.  One conjugation
        # direction has exponent 4 and the reverse direction exponent 7.
        if name == 'modular':
            assert R.order() == 9 and V.order() == 3
            conjugates = [V * R * ~V, ~V * R * V]
            assert set(conjugates) == {R ** 4, R ** 7}
        else:
            assert R.order() == 3 and V.order() == 3
            comm = R * V * ~R * ~V
            assert comm.order() == 3 and comm in center
        results[name] = {'order': 27, 'exponent': exponent,
                         'center_order': 3,
                         'element_order_counts': {str(o): orders.count(o) for o in sorted(set(orders))}}
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-order', type=int, default=8)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    args = parser.parse_args()
    result = {'status': 'PASS', 'sympy_version': s.__version__,
              'polynomial_checks': block_identities(args.max_order),
              'group_checks': exact_group_checks(),
              'nonic_presentations': nonic_presentations(),
              'scope': 'Exact diagnostics. Infinite proofs are in cyclic_root_blocks.tex.'}
    args.output.write_text(json.dumps(result, indent=2, default=int) + '\n')
    print(json.dumps({'status': result['status'],
                      'primitive_orders': len(result['polynomial_checks']),
                      'group_cases': len(result['group_checks']),
                      'nonic_presentations': result['nonic_presentations']}, indent=2, default=int))


if __name__ == '__main__':
    main()
