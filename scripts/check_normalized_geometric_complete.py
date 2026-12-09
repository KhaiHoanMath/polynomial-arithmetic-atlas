#!/usr/bin/env python3
"""Exact supplementary checks for the normalized geometric-sum proof.

The unbounded assertions are proved in normalized-geometric-complete.html.
These independent resultant and subset-rank calculations check the displayed
identities, signs, repeated-root reductions, and graph normalization. They do
not infer an infinite-family theorem from a finite computation.

Run with --write to regenerate the small verification record; ordinary runs
compare the exact record with the checked-in certificate.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = ROOT / "content/named-updates/2026-12-09-completions/normalized-geometric-certificates.json"
X, Y, h, a, b, c = sp.symbols("X Y h a b c")


def same(left, right, label):
    if sp.cancel(left - right) != 0:
        raise AssertionError(label)


def geometric_sum(n, variable):
    return sum(variable ** j for j in range(n))


def collision_checks():
    checked = []
    for d in range(3, 13):
        Q = X ** (d + 1) + a * X ** d + b * X - c
        Qp = sp.diff(Q, X)
        rhs = d * b * X ** 2 + ((d - 1) * a * b - (d + 1) * c) * X - d * a * c
        same(((d + 1) * X + d * a) * Q - X * (X + a) * Qp, rhs, f"collision identity d={d}")
        same(sp.diff(Q, X, 2), d * X ** (d - 2) * ((d + 1) * X + (d - 1) * a), f"second derivative d={d}")
        checked.append(d)
    return checked


def universal_discriminant_checks():
    checked, normalized = [], []
    for d in range(3, 11):
        q = d - 1
        sign = (-1) ** (q * (q - 1) // 2)
        A = sum(X ** j for j in range(1, d))
        F = X ** d + h * (Y + A)
        full = sp.Poly(sp.discriminant(F, X), h, Y)
        assert all(monomial[0] >= q for monomial in full.monoms()), ("h-divisibility", d)
        D = sp.cancel(full.as_expr() / h ** q)
        Dh = sp.Poly(D, h)
        assert Dh.degree() == q
        same(D.subs(h, 0), (-1) ** (d * q // 2) * d ** d * Y ** q, f"D(0,Y), d={d}")
        same(D.subs({h: 1, Y: 0}), sign * d ** (d - 2), f"D(1,0), d={d}")
        L = Dh.nth(q)
        same(L, sp.discriminant(A + Y, X), f"top h coefficient, d={d}")
        assert all(sp.degree(Dh.nth(i), Y) <= q - 1 for i in range(1, q + 1))
        checked.append({"d": d, "degree_h": q, "degree_Y": sp.degree(D, Y)})
        # The last input has repeated zeros; the middle one has negative
        # leading coefficient. Both are sensitive to omitted signs/units.
        for H in [1 + 2 * Y, 1 + 2 * Y - 3 * Y ** 2, (1 + Y) ** 4]:
            R = sp.Poly(D.subs(h, H), Y)
            HP = sp.Poly(H, Y)
            m, leading = HP.degree(), HP.LC()
            assert R.degree() == m * q + q - 1
            same(R.LC(), sign * q ** q * leading ** q, f"R leading coefficient, d={d}, m={m}")
            assert sp.gcd(R, HP).degree() == 0
            same(R.eval(0), sign * d ** (d - 2), f"R(0), d={d}, m={m}")
            # Independent discriminant after substitution checks that the
            # universal calculation and normalization agree.
            same(sp.discriminant(X ** d + H * (Y + A), X), H ** q * R.as_expr(), f"specialized discriminant, d={d}, m={m}")
            normalized.append({"d": d, "H": str(H), "residual_degree": R.degree()})
    return checked, normalized


def residue_checks():
    checked = []
    # Prime powers and composite q explicitly exercise repeated roots of
    # 1-X^q in positive characteristic. No squarefreeness is assumed.
    for q in [3, 5, 7, 9, 11, 15, 21, 25, 27, 35, 45, 49, 63]:
        A = sum(X ** j for j in range(1, q + 1))
        sign = (-1) ** (q * (q - 1) // 2)
        for p in sorted(sp.factorint(q)):
            domain = sp.GF(p).poly_ring(Y)
            f = sp.Poly(A + Y, X, domain=domain)
            fp = sp.Poly(sp.diff(A, X), X, domain=domain)
            assert fp.degree() == q - 2
            result = sign * f.resultant(fp)
            assert sp.Poly(result - sign * Y ** (q - 2), Y, modulus=p).is_zero, (q, p)
            checked.append({"q": q, "p": int(p), "reduced_discriminant_degree": q - 2})
    return checked


def tutte_from_subsets(d, j, m):
    vertices = d + 1
    edges = []
    for i in range(vertices):
        multiplicity = m * j if i == vertices - 1 else m
        edges.extend([(i, (i + 1) % vertices)] * multiplicity)
    rank_size_counts = Counter()
    for mask in range(1 << len(edges)):
        parent = list(range(vertices))
        def find(v):
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            return v
        rank = 0
        for index, (u, v) in enumerate(edges):
            if mask >> index & 1:
                u, v = find(u), find(v)
                if u != v:
                    parent[u] = v
                    rank += 1
        rank_size_counts[(rank, mask.bit_count())] += 1
    return sp.expand(sum(count * (X - 1) ** (d - rank) * (Y - 1) ** (size - rank)
                         for (rank, size), count in rank_size_counts.items()))


def tutte_checks():
    checked = []
    for d in range(1, 4):
        for j in range(1, 4):
            Sd = geometric_sum(d, X)
            Sj = geometric_sum(j, Y)
            T = X ** d + Sj * (Y + sum(X ** i for i in range(1, d)))
            same(T, Sd * Sj + X ** d + Y ** j - 1, f"Tutte symmetry d={d},j={j}")
            for m in [1, 2]:
                Sm = geometric_sum(m, Y)
                transformed = sp.cancel(Sm ** d * T.subs({X: 1 + (X - 1) / Sm, Y: Y ** m}, simultaneous=True))
                direct = tutte_from_subsets(d, j, m)
                same(transformed, direct, f"uniform thickening d={d},j={j},m={m}")
                assert sp.Poly(direct, X).degree() == d
                checked.append({"d": d, "j": j, "m": m, "edges": (d + j) * m})
    return checked


def record():
    universal, normalized = universal_discriminant_checks()
    return {
        "description": "Exact supplementary checks for the complete normalized rational geometric-sum theorem; the proof is uniform and independent of these bounded checks.",
        "collision_identity_degrees": collision_checks(),
        "universal_discriminants": universal,
        "normalized_discriminant_examples": normalized,
        "positive_characteristic_top_coefficient": residue_checks(),
        "tutte_subset_rank_checks": tutte_checks(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = record()
    # Convert SymPy integer scalars at the serialization boundary.
    serialized = json.dumps(result, ensure_ascii=False, indent=2, default=int) + "\n"
    result = json.loads(serialized)
    if args.write:
        CERTIFICATE.parent.mkdir(parents=True, exist_ok=True)
        CERTIFICATE.write_text(serialized)
    else:
        assert result == json.loads(CERTIFICATE.read_text()), "stored verification record differs"
    print(f"Normalized geometric sums: {len(result['universal_discriminants'])} universal discriminants, "
          f"{len(result['normalized_discriminant_examples'])} exact specializations, "
          f"{len(result['positive_characteristic_top_coefficient'])} residue resultants, "
          f"{len(result['tutte_subset_rank_checks'])} direct Tutte subset checks passed.")


if __name__ == "__main__":
    main()
