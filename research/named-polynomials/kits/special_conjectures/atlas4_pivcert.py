"""Finite signed and quartic-root Galois certificates for two Painleve IV Wronskian families."""

import argparse, json, math
from pathlib import Path
from flint import nmod_poly
from atlas4_piv import objects
from atlas4_meixcert import primes_up_to, ddf
from atlas4_fastmod import exact_degrees
from atlas4_yvcert import sum_mask, elementary_profile, johnson


def sq(t):
    return t >= 0 and math.isqrt(t) ** 2 == t


def labels(R, e):
    d = R.degree()
    D = int(R.discriminant())
    N = (-1) ** d * int(R[0])
    A = "A" if sq(D) else "S"
    if d == 0:
        return "1", "1", 0, 0
    for flip in [0, 1] if e == 4 else [0]:
        for sign in [0, 1] if A == "S" else [0]:
            if sq(N * (-1) ** flip * D**sign):
                return (
                    A,
                    "even" if e == 2 or sign or not sq(abs(N)) else "parity",
                    sign,
                    flip,
                )
    return A, "all", 0, 0


def fdata(R, p):
    f = nmod_poly([int(a % p) for a in R], p)
    if not f[0] or f.gcd(f.derivative()).degree():
        return None
    return [h for h, k in f.factor()[1]]


def local(hs, e, p):
    L = math.lcm(*(h.degree() for h in hs))
    omega = next(
        c for j in range(2, p) if pow((c := pow(j, (p - 1) // e, p)), e // 2, p) != 1
    )
    cs = {pow(omega, j, p): j for j in range(e)}
    v = []
    for h in hs:
        m = h.degree()
        N = (-1) ** m * int(h[0]) % p
        val = cs[pow(N, (p - 1) // e, p)] * (L // m) % e
        v.extend([val] * m)
    return len(set(i % 2 for i in v)) > 1, sum(v) % e


def search(mx, dest, lim):
    rows = []
    primes = primes_up_to(lim)
    pset = set(primes)
    for fam in ["Hermite", "Okamoto"]:
        for m, n, r, e, f in objects(fam, mx):
            d = f.degree()
            row = dict(fam=fam, m=m, n=n, zero=r, e=e, d=d)
            if d == 0:
                row["complete"] = True
                rows.append(row)
                continue
            base, ker, sg, chi = labels(f, e)
            row.update(
                base=base,
                ker=ker,
                sg=sg,
                chi=chi,
                trans=[],
                profiles=[0, 0, 0],
                large=0,
                odd=0,
                nonscalar=0,
                norm=0,
                factors={},
            )
            if d == 1:
                row["complete"] = True
                rows.append(row)
                continue
            jordan = any(d // 2 < q <= d - 3 for q in primes if q <= d)
            mask = (1 << (d + 1)) - 1
            done = False
            for p in primes:
                if p <= max(3, 3 * (m + n)):
                    continue
                hs = fdata(f, p)
                if hs is None:
                    continue
                ds = sorted(h.degree() for h in hs)
                if not row["odd"] and (d - len(ds)) % 2:
                    row["odd"] = p
                if jordan:
                    new = mask & sum_mask(ds)
                    if new != mask:
                        row["trans"].append(p)
                        mask = new
                    if not row["large"] and johnson(ds, d, pset):
                        row["large"] = p
                    full = mask == (1 | 1 << d) and bool(row["large"])
                else:
                    for j, b in enumerate(elementary_profile(ds, d)):
                        if b and not row["profiles"][j]:
                            row["profiles"][j] = p
                    full = row["profiles"][0] > 0 and (d == 2 or all(row["profiles"]))
                if (e == 2 or p % 4 == 1) and (
                    not row["nonscalar"] or e == 4 and not row["norm"]
                ):
                    v, s = local(hs, e, p)
                    if (
                        v
                        and not row["nonscalar"]
                        or e == 4
                        and not row["norm"]
                        and (s % 2 if ker == "all" else s == 2)
                    ):
                        row["factors"][str(p)] = [[int(a) for a in h] for h in hs]
                        if v and not row["nonscalar"]:
                            row["nonscalar"] = p
                        if (
                            e == 4
                            and (s % 2 if ker == "all" else s == 2)
                            and not row["norm"]
                        ):
                            row["norm"] = p
                done = bool(
                    full
                    and (base == "A" or row["odd"])
                    and row["nonscalar"]
                    and (e == 2 or row["norm"])
                )
                if done:
                    break
            if fam == "Okamoto" and (m, n) in ((0, 3), (3, 3)):
                row["exception"] = "PGL2F5"
                done = bool(row["nonscalar"] and row["odd"])
            row["complete"] = done
            if not done:
                print(
                    "GAP",
                    fam,
                    m,
                    n,
                    r,
                    e,
                    d,
                    base,
                    ker,
                    row["nonscalar"],
                    row["norm"],
                    row["profiles"],
                    row["large"],
                    flush=True,
                )
            rows.append(row)
        print("complete phase", fam, flush=True)
        dest.write_text(json.dumps(rows, separators=(",", ":")) + "\n")


def verify(src):
    rows = json.loads(src.read_text())
    by = {(s["fam"], s["m"], s["n"]): s for s in rows}
    primes = primes_up_to(
        max(
            5,
            *[
                i
                for r in rows
                for i in [
                    r["d"],
                    r.get("odd", 0),
                    r.get("large", 0),
                    r.get("nonscalar", 0),
                    r.get("norm", 0),
                    *r.get("profiles", []),
                    *r.get("trans", []),
                ]
            ],
        )
    )
    pset = set(primes)
    for fam in ["Hermite", "Okamoto"]:
        mx = max(r["m"] for r in rows if r["fam"] == fam)
        for m, n, zero, e, f in objects(fam, mx):
            r = by[(fam, m, n)]
            d = f.degree()
            assert r["complete"] and (r["zero"], r["e"], r["d"]) == (zero, e, d)
            if d == 0:
                continue
            assert tuple(r[k] for k in ["base", "ker", "sg", "chi"]) == labels(f, e)
            if d == 1:
                N = -int(f[0])
                assert not sq(N)
                if e == 4:
                    assert N in (20, -12) and not sq(-N)
                continue

            def dd(p):
                assert p in pset
                return exact_degrees(f, p)

            if r["base"] == "S":
                assert (d - len(dd(r["odd"]))) % 2 == 1
            if r.get("exception") == "PGL2F5":
                import sympy as sp
                from sympy.polys.numberfields.galoisgroups import (
                    get_resolvent_by_lookup,
                )

                x = sp.symbols("x")
                F = sp.Poly.from_list(list(reversed([int(a) for a in f])), x)
                res = sp.Poly.from_list(get_resolvent_by_lookup(F, 1), x)
                factors = sp.factor_list(res)[1]
                assert sorted((h.degree(), e) for h, e in factors) == [(1, 1), (5, 1)]
                assert (
                    sp.polys.numberfields.galois_group(F, by_name=True)[0].name
                    == "PGL2F5"
                )
            elif r["large"]:
                mask = (1 << (d + 1)) - 1
                for p in r["trans"]:
                    mask &= sum_mask(dd(p))
                assert mask == (1 | 1 << d) and johnson(dd(r["large"]), d, pset)
            else:
                for j, p in enumerate(r["profiles"]):
                    if d == 2 and j:
                        continue
                    assert elementary_profile(dd(p), d)[j]
            for k in ["nonscalar"] + (["norm"] if e == 4 else []):
                p = r[k]
                assert p in pset and (e == 2 or p % 4 == 1)
                F = nmod_poly([int(a % p) for a in f], p)
                assert F[0] and not F.gcd(F.derivative()).degree()
                H = [nmod_poly(h, p) for h in r["factors"][str(p)]]
                prod = nmod_poly([1], p)
                for h in H:
                    assert int(h[h.degree()]) == 1 and ddf(h, p) == [h.degree()]
                    prod *= h
                assert prod == F
                v, s = local(H, e, p)
                if k == "nonscalar":
                    assert v
                else:
                    assert s % 2 if r["ker"] == "all" else s == 2
    print("Verified", len(rows), "Painleve IV polynomial group certificates.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("path", type=Path)
    p.add_argument("--max", type=int, default=12)
    p.add_argument("--limit", type=int, default=20000)
    p.add_argument("--verify", action="store_true")
    a = p.parse_args()
    if a.verify:
        verify(a.path)
    else:
        search(a.max, a.path, a.limit)
