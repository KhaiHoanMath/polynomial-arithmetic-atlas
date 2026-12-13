#!/usr/bin/env python3
"""Finite, exact audits of delicate lemmas and specializations.

These checks do not replace the all-size proofs in the accompanying notes.
No numerical root approximations or inferred generic Galois groups are used.
"""
import itertools as it
import json
from collections import Counter, defaultdict
from pathlib import Path

stats = Counter()

def submasks(mask):
    s = mask
    while True:
        yield s
        if not s:
            return
        s = (s - 1) & mask

def bits(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]

def components(ground, links):
    remaining = set(bits(ground))
    ans = []
    while remaining:
        seen = {next(iter(remaining))}
        while True:
            old = len(seen)
            for edge in links:
                if seen.intersection(edge):
                    seen.update(edge)
            if len(seen) == old:
                break
        seen.intersection_update(remaining)
        remaining.difference_update(seen)
        ans.append(sum(1 << x for x in seen))
    return ans

def ideals(n, rel, ground=None):
    ground = (1 << n) - 1 if ground is None else ground
    return {s for s in submasks(ground)
            if all(not(s >> j & 1) or (s >> i & 1)
                   for i, j in rel if ground >> i & 1 and ground >> j & 1)}

def check_posets():
    for n in range(1, 7):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        closures = set()
        for mask in range(1 << len(pairs)):
            succ = [0] * n
            for p, (i, j) in enumerate(pairs):
                if mask >> p & 1:
                    succ[i] |= 1 << j
            for i in range(n - 1, -1, -1):
                for j in range(i + 1, n):
                    if succ[i] >> j & 1:
                        succ[i] |= succ[j]
            closures.add(tuple(succ))
        stats[f'posets_n{n}'] = len(closures)
        for succ in closures:
            rel = {(i, j) for i, j in pairs if succ[i] >> j & 1}
            full = (1 << n) - 1
            cs = components(full, rel)
            ip = ideals(n, rel)
            predicted = {0}
            for c in cs:
                predicted = {x | y for x in predicted for y in ideals(n, rel, c)}
            assert ip == predicted
            stats['poset_component_factorizations'] += 1
            extremal_noncut = []
            for v in range(n):
                bit = 1 << v
                rest = full ^ bit
                iv = ideals(n, rel, rest)
                minimal = not any(j == v for i, j in rel)
                maximal = not any(i == v for i, j in rel)
                if minimal:
                    assert {s ^ bit for s in ip if s & bit} == iv
                    up = bit | succ[v]
                    assert {s for s in ip if not s & bit} == ideals(n, rel, full ^ up)
                    stats['poset_minimal_recurrences'] += 1
                if maximal:
                    assert {s for s in ip if not s & bit} == iv
                    stats['poset_maximal_recurrences'] += 1
                if minimal or maximal:
                    restricted_links = [(i, j) for i, j in rel if i != v and j != v]
                    if len(components(rest, restricted_links)) <= 1:
                        extremal_noncut.append(v)
            if n > 1 and len(cs) == 1:
                assert extremal_noncut
                stats['connected_poset_extremal_noncut_checks'] += 1

def cycles(perm):
    remaining = set(range(len(perm)))
    ans = []
    while remaining:
        v = min(remaining)
        c = [v]
        remaining.remove(v)
        w = perm[v]
        while w != v:
            c.append(w)
            remaining.remove(w)
            w = perm[w]
        ans.append(c)
    return ans

def ctype(perm):
    return tuple(sorted((len(c) for c in cycles(perm)), reverse=True))

def check_immanants():
    for n in range(2, 8):
        perms = list(it.permutations(range(n)))
        classes = defaultdict(list)
        for p in perms:
            classes[ctype(p)].append(p)
        for lam, cl in classes.items():
            sig = cl[0]
            moved = {i for i in range(n) if sig[i] != i}
            if not moved:
                continue
            m = len(moved)
            # A nonidentity conjugacy orbit admits no row/column factor cut
            # for n>=3. This checks the exact obstruction used in the proof.
            if n >= 3:
                for umask in range(1, (1 << n) - 1):
                    u = bits(umask)
                    w = frozenset(sig[i] for i in u)
                    assert any(frozenset(p[i] for i in u) != w for p in cl)
                    stats['central_support_factor_cut_checks'] += 1
            # The minimal-cycle specialization IM1.
            arcs1 = {(i, sig[i]) for i in moved}
            allowed1 = [p for p in perms if all(p[i] == i or (i, p[i]) in arcs1 for i in range(n))]
            assert all(p == sig or sum(i != p[i] for i in range(n)) < m for p in allowed1)
            stats['immanant_IM1_cycle_sections'] += 1
            # The Lagrange section IM2: all supported permutations of at least
            # the minimum support are exactly the prescribed replacements.
            v = min(moved)
            core = moved - {v}
            wset = set(range(n)) - core
            pred = next(i for i in moved if sig[i] == v)
            nxt = sig[v]
            arcs2 = {(i, sig[i]) for i in core if sig[i] != v}
            arcs2.update((pred, j) for j in wset)
            arcs2.update((j, nxt) for j in wset)
            expected = set()
            for j in wset:
                p = list(range(n))
                for i in core:
                    p[i] = sig[i] if sig[i] != v else j
                p[j] = nxt
                expected.add(tuple(p))
            actual = {p for p in perms
                      if all(p[i] == i or (i, p[i]) in arcs2 for i in range(n))
                      and sum(p[i] != i for i in range(n)) >= m}
            assert actual == expected
            for p in actual:
                assert ctype(p) == lam
                fixed = {i for i in range(n) if p[i] == i}
                chosen = p[pred]
                assert fixed == wset - {chosen}
            stats['immanant_IM2_Lagrange_sections'] += 1
        # Stembridge path-cover formula: check exact minimum moved support
        # for every monomial-immanant partition through n=7.
        minimum = {}
        for mu, cl in classes.items():
            p = cl[0]
            cyc = cycles(p)
            moved = n - sum(len(c) == 1 for c in cyc)
            for chosen in range(1 << n):
                if any(all(chosen >> i & 1 for i in c) for c in cyc):
                    continue  # a full directed cycle is not a path
                edges = [(i, p[i]) for i in range(n) if chosen >> i & 1]
                lens = tuple(sorted((c.bit_count() for c in components((1 << n)-1, edges)), reverse=True))
                minimum[lens] = min(moved, minimum.get(lens, n+1))
        for lam in classes:
            expected = 0 if lam == (1,)*n else n - lam.count(1)
            assert minimum[lam] == expected
            stats['monomial_immanant_minimum_support_checks'] += 1

def check_alpha_companion():
    for n in range(1, 9):
        allowed = {(i, i) for i in range(n - 1)} | {(i, i+1) for i in range(n-1)} | {(n-1, j) for j in range(n)}
        actual = Counter()
        for p in it.permutations(range(n)):
            if all((i, p[i]) in allowed for i in range(n)):
                actual[(len(cycles(p)), p[n-1]+1)] += 1
        assert actual == Counter({(j, j): 1 for j in range(1, n+1)})
        stats['alpha_companion_generic_sections'] += 1
    # All loopless directed graphs on four vertices, and all zero/nonzero
    # patterns for the three nontrivial cycle lengths.
    n = 4
    arcs = [(i, j) for i in range(n) for j in range(n) if i != j]
    perms = list(it.permutations(range(n)))
    data = [(p, [{*c} for c in cycles(p) if len(c)>1], {(i,p[i]) for i in range(n) if i != p[i]}) for p in perms]
    for mask in range(1 << len(arcs)):
        available = {a for j, a in enumerate(arcs) if mask >> j & 1}
        for lengthmask in range(8):
            permitted = [p for p, cs, aa in data if aa <= available and all(lengthmask >> (len(c)-2) & 1 for c in cs)]
            active = []
            for p, cs, aa in data:
                if len(cs) == 1 and aa <= available and lengthmask >> (len(cs[0])-2) & 1:
                    active.extend(cs)
            comps = components(15, active)
            for p in permitted:
                assert all({p[i] for i in bits(c)} == set(bits(c)) for c in comps)
            projected = [{tuple(p[i] for i in bits(c)) for p in permitted} for c in comps]
            assert len(permitted) == __import__('math').prod(len(q) for q in projected)
            stats['sparse_cycle_weight_factorizations'] += 1

def matroid_components(ground, indep):
    circuits = [s for s in submasks(ground) if s not in indep and all((s ^ (1 << i)) in indep for i in bits(s))]
    return components(ground, [bits(c) for c in circuits])

def check_matroids():
    for n in range(6):
        ground = (1 << n) - 1
        count = 0
        for r in range(n+1):
            candidates = [s for s in submasks(ground) if s.bit_count() == r]
            for selector in range(1, 1 << len(candidates)):
                bases = {b for i, b in enumerate(candidates) if selector >> i & 1}
                if not all(any((a ^ (1 << e) ^ (1 << f)) in bases for f in bits(b & ~a))
                           for a in bases for b in bases for e in bits(a & ~b)):
                    continue
                count += 1
                indep = {s for b in bases for s in submasks(b)}
                dbases = {ground ^ b for b in bases}
                dindep = {s for b in dbases for s in submasks(b)}
                comps = matroid_components(ground, indep)
                product = {0}
                for c in comps:
                    product = {x | y for x in product for y in indep if y & ~c == 0}
                assert product == indep
                stats['matroid_independence_factorizations'] += 1
                spanning = {s for s in submasks(ground) if any(b & ~s == 0 for b in bases)}
                assert {ground ^ s for s in spanning} == dindep
                stats['matroid_spanning_duality_identities'] += 1
                for e in range(n):
                    bit = 1 << e
                    rest = ground ^ bit
                    dele = {s for s in indep if not s & bit}
                    loop = bit not in indep
                    con = dele if loop else {s ^ bit for s in indep if s & bit}
                    assert indep == dele | ({s | bit for s in con} if not loop else set())
                    stats['matroid_deletion_contraction_identities'] += 1
                    if n > 1 and len(comps) == 1:
                        assert len(matroid_components(rest, dele)) == 1 or len(matroid_components(rest, con)) == 1
                        stats['Tutte_connected_minor_checks'] += 1
                    d0 = {s for s in dindep if not s & bit}
                    d1 = {s ^ bit for s in dindep if s & bit}
                    assert (d0 == d1) == loop
                    stats['reliability_exact_loop_cancellation_checks'] += 1
        stats[f'matroids_n{n}'] = count

def main():
    check_posets()
    check_immanants()
    check_alpha_companion()
    check_matroids()
    report = {'status': 'PASS', 'scope': 'Exact finite audits; not substitutes for the all-size proofs.', 'counts': dict(sorted(stats.items()))}
    destination = Path(__file__).with_name('check_round2_combinatorics_output.json')
    destination.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
