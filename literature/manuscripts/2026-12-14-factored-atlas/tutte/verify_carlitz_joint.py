#!/usr/bin/env python3
"""Exact normalization and finite permutation checks for the joint-field note.

These checks do not substitute for the all-parameter proofs in the TeX file.
No numerical root finding, floating point arithmetic, or inferred Galois
groups of specialized number fields are used.
"""
from collections import defaultdict, deque
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json
import sympy as sp

HERE = Path(__file__).resolve().parent
Y, a, q, X, t, z, c, B = sp.symbols("Y a q X t z c B")


def clean(poly):
    return {mon: val for mon, val in poly.items() if val}


def add_shift(target, source, ell, coefficient=1, dy=0, da=0, dq=0):
    for (iy, ia, iq), val in source.items():
        target[iy + dy, ia + da, (iq + dq) % ell] += coefficient * val


def multiply(left, right, ell):
    result = defaultdict(int)
    for (iy, ia, iq), val in left.items():
        for (jy, ja, jq), other in right.items():
            result[iy + jy, ia + ja, (iq + jq) % ell] += val * other
    return clean(result)


def cyclotomic_zero(poly, ell):
    by_ya = defaultdict(lambda: defaultdict(int))
    for (iy, ia, iq), val in poly.items():
        by_ya[iy, ia][iq] += val
    phi = sp.Poly(sp.cyclotomic_poly(ell, q), q, domain=sp.ZZ)
    for coeff in by_ya.values():
        p = sp.Poly.from_dict({(power,): val for power, val in coeff.items()}, q, domain=sp.ZZ)
        if not p.rem(phi).is_zero:
            return False
    return True


def subtract(left, right):
    result = defaultdict(int, left)
    for mon, val in right.items():
        result[mon] -= val
    return clean(result)


def recurrence_checks():
    records = []
    for ell in range(2, 17):
        polynomials = [{(0, 0, 0): 1}, {(1, 0, 0): 1, (0, 1, 0): -1, (0, 0, 0): -1}]
        for j in range(1, 2 * ell + 1):
            result = defaultdict(int)
            add_shift(result, polynomials[j], ell, dy=1)
            add_shift(result, polynomials[j], ell, coefficient=-1, da=1, dq=j)
            add_shift(result, polynomials[j], ell, coefficient=-1, dq=j)
            add_shift(result, polynomials[j - 1], ell, da=1, dq=j - 1)
            add_shift(result, polynomials[j - 1], ell, coefficient=-1, da=1, dq=2*j - 1)
            polynomials.append(clean(result))
        block = {(ell, 0, 0): 1, (0, ell, 0): -1, (0, 0, 0): -1}
        block_powers = [{(0, 0, 0): 1}, block, multiply(block, block, ell)]
        tested = []
        for n in range(ell, 2 * ell + 2):
            m, r = divmod(n, ell)
            expected = multiply(block_powers[m], polynomials[r], ell)
            assert cyclotomic_zero(subtract(polynomials[n], expected), ell), (ell, n)
            tested.append(n)
        records.append({"ell": ell, "indices": tested, "coefficient_ring": "Z[q]/Phi_ell(q)"})
    return records


def symbolic_checks():
    count = 0
    for ell in range(2, 17):
        norm = sp.resultant(z**ell - 1, z*Y - B, z)
        expected = (-1)**(ell+1) * (Y**ell - B**ell)
        assert sp.expand(norm - expected) == 0
        count += 1
    for d in range(1, 13):
        for s in range(1, 13):
            g = gcd(d, s)
            e, r = d//g, s//g
            result = sp.resultant(z**g - c, X**e - z*t**r, z)
            assert sp.expand(result - (X**d - c*t**s)) == 0
            assert gcd(e, r) == 1
            count += 1
    for ell in range(2, 25):
        # Exact exclusion of (B-1)^ell=-1 when B^ell=1.
        assert sp.degree(sp.gcd(B**ell - 1, (B-1)**ell + 1), B) == 0
        count += 1
    # The explicit named-family example.
    P = (X**4 + 1)**2 - 1 - t**2
    R = X**4 - t
    assert sp.expand(P - (X**8 + 2*X**4 - t**2)) == 0
    assert sp.gcd(P, R) == 1
    count += 2
    return count


def perm(ell, d, vector, rotation, w, multiplier=1):
    full = tuple(((j + rotation) % ell)*d + (multiplier*r + vector[j]) % d
                 for j in range(ell) for r in range(d))
    residual = tuple(ell*d + (multiplier*r + w) % d for r in range(d))
    return full + residual


def compose(p, other):
    """p after other."""
    return tuple(p[other[i]] for i in range(len(p)))


def generated(generators):
    identity = tuple(range(len(generators[0])))
    seen, pending = {identity}, deque([identity])
    while pending:
        p = pending.popleft()
        for gen in generators:
            nxt = compose(gen, p)
            if nxt not in seen:
                seen.add(nxt)
                pending.append(nxt)
    return seen


def order(p):
    seen, total = set(), 1
    for i in range(len(p)):
        if i not in seen:
            j, length = i, 0
            while j not in seen:
                seen.add(j)
                length += 1
                j = p[j]
            total = lcm(total, length)
    return total


def group_checks():
    records = []
    limits = {2: 8, 3: 6, 4: 4, 5: 3}
    for ell, max_d in limits.items():
        for d in range(1, max_d + 1):
            for s in range(1, 7):
                g, h = gcd(d, s), gcd(d, ell*s)
                group = set()
                for w in range(0, d, g):
                    for first in product(range(d), repeat=ell-1):
                        vector = first + ((ell*w-sum(first)) % d,)
                        for b in range(ell):
                            group.add(perm(ell, d, vector, b, w))
                expected = ell * d**ell // g
                assert len(group) == expected, (ell, d, s)
                generators = [perm(ell, d, (0,)*ell, 1, 0)]
                for j in range(ell-1):
                    vector = [0]*ell
                    vector[j], vector[-1] = 1 % d, -1 % d
                    generators.append(perm(ell, d, tuple(vector), 0, 0))
                vector = (0,)*(ell-1) + ((ell*g) % d,)
                generators.append(perm(ell, d, vector, 0, g % d))
                assert generated(generators) == group
                # The projected full-block group and kernel match the theorem.
                full_projection = {p[:ell*d] for p in group}
                residual_projection = {tuple(j-ell*d for j in p[ell*d:]) for p in group}
                assert len(full_projection) == ell*d**ell//h
                assert len(residual_projection) == d//g
                intersection = len(full_projection)*len(residual_projection)//len(group)
                assert intersection == d//h
                if ell == 2:
                    Aperm = perm(2, d, (1 % d, -1 % d), 0, 0)
                    reflection = perm(2, d, (0, 0), 1, 0)
                    central = perm(2, d, (g % d, g % d), 0, g % d)
                    assert order(Aperm) == d
                    assert order(reflection) == 2
                    assert order(central) == d//g
                    assert compose(central, Aperm) == compose(Aperm, central)
                    assert compose(central, reflection) == compose(reflection, central)
                    assert generated([Aperm, reflection, central]) == group
                records.append({"ell": ell, "d": d, "s": s,
                                "joint_order": len(group), "full_order": len(full_projection),
                                "residual_order": len(residual_projection),
                                "intersection_degree": intersection})
    return records


def arithmetic_example():
    group, geometric = set(), set()
    counts = {}
    for u in (1, 3, 5, 7):
        this = set()
        for b, v0, v1, w in product(range(2), range(4), range(4), range(4)):
            if (v0 + v1 - 2*w - (u-1)//2) % 4 == 0:
                this.add(perm(2, 4, (v0, v1), b, w, multiplier=u))
        assert len(this) == 32
        counts[str(u)] = len(this)
        group |= this
        if u == 1:
            geometric = this
    assert len(group) == 128
    assert len(geometric) == 32
    for left, right in product(group, repeat=2):
        assert compose(left, right) in group
    geom_orders = {n: sum(order(p) == n for p in geometric) for n in (1, 2, 4)}
    assert sum(geom_orders.values()) == 32
    center = {p for p in geometric if all(compose(p, q_) == compose(q_, p) for q_ in geometric)}
    assert len(center) == 8
    assert sp.totient(8) == 4
    return {"arithmetic_order": len(group), "geometric_order": len(geometric),
            "elements_per_constant_automorphism": counts,
            "geometric_element_orders": geom_orders,
            "geometric_center_order": len(center),
            "exact_constants": "Q(zeta_8)",
            "arithmetic_factor_orders": [32, 8],
            "arithmetic_intersection_degree": 32*8//128}


def main():
    recurrences = recurrence_checks()
    symbolic = symbolic_checks()
    groups = group_checks()
    example = arithmetic_example()
    result = {
        "status": "passed",
        "scope": "Exact finite normalization/group checks; infinite statements proved in the report.",
        "recurrence_checks": recurrences,
        "recurrence_identity_count": sum(len(row["indices"]) for row in recurrences),
        "symbolic_identity_count": symbolic,
        "joint_group_cases": groups,
        "joint_group_case_count": len(groups),
        "arithmetic_example": example,
    }
    (HERE / "carlitz_joint_verification.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("status", "recurrence_identity_count",
          "symbolic_identity_count", "joint_group_case_count", "arithmetic_example")}, indent=2))


if __name__ == "__main__":
    main()
