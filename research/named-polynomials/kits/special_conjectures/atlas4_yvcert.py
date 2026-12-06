"""Certify arithmetic splitting-field groups of the Yablonskii--Vorob'ev polynomials.
Local exact computation with Python 3 and python-flint. Search produces a JSON certificate.
Verification uses distinct-degree gcd tests and independently checks all stored cube witnesses.
"""

import argparse, json, math, time
from pathlib import Path
from flint import fmpz_poly, nmod_poly
from atlas4_meixcert import ddf, primes_up_to
from atlas4_yv_probe import polys


def polynomial(f, p):
    return nmod_poly([int(a % p) for a in f], p)


def cycle_data(f, p):
    F = polynomial(f, p)
    if not F[0] or F.gcd(F.derivative()).degree():
        return None
    H = [g for g, e in F.factor()[1]]
    return H, sorted(g.degree() for g in H)


def sum_mask(ds):
    mask = 1
    for j in ds:
        mask |= mask << j
    return mask


def symbol_values(hs, p):
    assert p % 3 == 1
    omega = next(value for j in range(2, p) if (value := pow(j, (p - 1) // 3, p)) != 1)
    vals = {1: 0, omega: 1, omega**2 % p: 2}
    L = math.lcm(*(h.degree() for h in hs))
    vector = []
    for h in hs:
        j = h.degree()
        norm = (-1) ** j * int(h[0]) % p
        v = vals[pow(norm, (p - 1) // 3, p)] * (L // j) % 3
        vector.extend([v] * j)
    return len(set(vector)) > 1, sum(vector) % 3 != 0


def elementary_profile(ds, d):
    return (
        ds == [d],
        ds == [1, d - 1],
        ds.count(2) == 1 and all(i == 2 or i % 2 for i in ds),
    )


def johnson(ds, d, primes):
    return any(x in primes and d // 2 < x <= d - 3 for x in ds)


def complete(R, n, limit):
    d = R.degree()
    primes = primes_up_to(limit)
    # For small degrees without a suitable Jordan prime use explicit cycles; use it also d=5.
    jordan = any(d // 2 < q <= d - 3 for q in primes if q <= d)
    mask = (1 << (d + 1)) - 1
    trans = []
    large = odd = vec = sumvec = 0
    profiles = [0, 0, 0]
    cube = {}
    for p in primes:
        if p <= 2 * n + 1:
            continue
        dd = cycle_data(R, p)
        if dd is None:
            continue
        hs, ds = dd
        if jordan:
            new = mask & sum_mask(ds)
            if new != mask:
                mask = new
                trans.append(p)
            if not large and johnson(ds, d, set(primes[:d])):
                large = p
        else:
            for j, ok in enumerate(elementary_profile(ds, d)):
                if ok and not profiles[j]:
                    profiles[j] = p
        if p % 3 == 1:
            if not odd and (d - len(ds)) % 2:
                odd = p
            if not vec or not sumvec:
                diff, nonsing = symbol_values(hs, p)
                if diff and not vec or nonsing and not sumvec:
                    cube[str(p)] = [[int(x) for x in h] for h in hs]
                    if diff and not vec:
                        vec = p
                    if nonsing and not sumvec:
                        sumvec = p
        if jordan:
            proved = mask == (1 | 1 << d) and bool(large)
        else:
            proved = profiles[0] > 0 and (d == 2 or all(profiles))
        if proved and odd and vec and sumvec:
            break
    found = (proved and odd and vec and sumvec) > 0
    return dict(
        n=n,
        d=d,
        complete=found,
        trans=trans,
        large=large,
        odd=odd,
        profiles=profiles,
        vec=vec,
        sumvec=sumvec,
        cube=cube,
    )


def search(n0, n1, limit, path):
    rows = []
    for n, B, R in polys(n1):
        if n < max(3, n0):
            continue
        t = time.time()
        row = complete(R, n, limit)
        rows.append(row)
        path.write_text(json.dumps(rows, separators=(",", ":")) + "\n")
        print(
            n,
            R.degree(),
            "proved",
            row["complete"],
            "time",
            round(time.time() - t, 2),
            flush=True,
        )


def verify(path):
    rows = json.loads(path.read_text())
    by_n = {r["n"]: r for r in rows}
    used = set()
    for r in rows:
        used.update([r["large"], r["odd"], r["vec"], r["sumvec"]])
        used.update(r["trans"])
        used.update(r["profiles"])
        used.update(map(int, r["cube"]))
    primes = set(primes_up_to(max(max(used), max(r["d"] for r in rows))))
    for n, Q, R in polys(max(by_n)):
        if n not in by_n:
            continue
        r = by_n[n]
        d = R.degree()
        assert r["complete"] and r["d"] == d
        cube_factors = r["cube"]
        for sp, cs in cube_factors.items():
            p = int(sp)
            assert p in primes and p % 3 == 1
            hs = [nmod_poly(c, p) for c in cs]
            F = polynomial(R, p)
            assert F[0] and F.gcd(F.derivative()).degree() == 0
            prod = nmod_poly([1], p)
            for h in hs:
                assert int(h[h.degree()]) == 1
                assert ddf(h, p) == [h.degree()]
                prod *= h
            assert prod == F
            v, s = symbol_values(hs, p)
            if p == r["vec"]:
                assert v
            if p == r["sumvec"]:
                assert s
        assert str(r["vec"]) in cube_factors and str(r["sumvec"]) in cube_factors
        if r["large"]:
            mask = (1 << (d + 1)) - 1
            for p in r["trans"]:
                assert p in primes
                mask &= sum_mask(ddf(R, p))
            assert mask == (1 | 1 << d)
            p = r["large"]
            assert p in primes
            assert johnson(ddf(R, p), d, primes)
        else:
            for i, p in enumerate(r["profiles"]):
                if d == 2 and i > 0:
                    continue
                assert p in primes and elementary_profile(ddf(R, p), d)[i]
        p = r["odd"]
        assert p in primes and p % 3 == 1 and (d - len(ddf(R, p))) % 2
    print(
        "Independently checked",
        len(rows),
        "Yablonskii--Vorob'ev groups through n =",
        max(by_n),
    )


if __name__ == "__main__":
    par = argparse.ArgumentParser()
    par.add_argument("path", type=Path)
    par.add_argument("--from-index", type=int, default=3)
    par.add_argument("--max", type=int, default=30)
    par.add_argument("--limit", type=int, default=20000)
    par.add_argument("--verify", action="store_true")
    a = par.parse_args()
    if a.verify:
        verify(a.path)
    else:
        search(a.from_index, a.max, a.limit, a.path)
