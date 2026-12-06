"""Exact certificates for the Gutkin/Asilomar reciprocal polynomials."""

import argparse, json, math, time
from pathlib import Path
from flint import nmod_poly
from atlas4_gutkin import traces
from atlas4_meixcert import primes_up_to, ddf
from atlas4_yvcert import sum_mask, elementary_profile, johnson


def is_sq(t):
    t = int(t)
    return t >= 0 and math.isqrt(t) ** 2 == t


def data(R, p):
    f = nmod_poly([int(a % p) for a in R], p)
    if (
        f.degree() != R.degree()
        or not f(2)
        or not f(-2)
        or f.gcd(f.derivative()).degree()
    ):
        return None
    c, fac = f.factor()
    return [h for h, e in fac]


def nonscalar(hs, p):
    L = math.lcm(*[h.degree() for h in hs])
    bits = {
        (L // h.degree()) * int(pow(int(h(2) * h(-2)), (p - 1) // 2, p) == p - 1) % 2
        for h in hs
    }
    return len(bits) > 1


def labels(R):
    D = int(R.discriminant())
    N = int(R(2) * R(-2))
    d = R.degree()
    base = "A" if is_sq(D) else "S"
    kernel = "E" if is_sq(N) or base == "S" and is_sq(D * N) else "V"
    twist = base == "S" and is_sq(D * N) and not is_sq(N)
    return base, kernel, twist


def search(nmax, lim, dst):
    primes = primes_up_to(lim)
    pset = set(primes)
    rows = []
    for n, R in traces(nmax):
        d = R.degree()
        base, kernel, twist = labels(R)
        row = dict(
            n=n,
            d=d,
            base=base,
            kernel=kernel,
            twist=twist,
            trans=[],
            large=0,
            odd=0,
            profiles=[0, 0, 0],
            v=0,
        )
        if d == 1:
            row["done"] = True
            rows.append(row)
            continue
        if n == 10:
            row.update(done=True, kernel="diagonal", profiles=[19, 17, 13], odd=13)
            rows.append(row)
            continue
        jordan = any(d // 2 < q <= d - 3 for q in primes if q <= d)
        mask = (1 << (d + 1)) - 1
        done = False
        for p in primes:
            if p <= n + 1:
                continue
            hs = data(R, p)
            if hs is None:
                continue
            ds = sorted(h.degree() for h in hs)
            if not row["v"] and nonscalar(hs, p):
                row["factors"] = [[int(a) for a in h] for h in hs]
                row["v"] = p
            if base == "S" and not row["odd"] and (d - len(ds)) % 2:
                row["odd"] = p
            if jordan:
                new = mask & sum_mask(ds)
                if new != mask:
                    row["trans"].append(p)
                    mask = new
                if not row["large"] and johnson(ds, d, pset):
                    row["large"] = p
                bd = mask == (1 | 1 << d) and bool(row["large"])
            else:
                for j, b in enumerate(elementary_profile(ds, d)):
                    if b and not row["profiles"][j]:
                        row["profiles"][j] = p
                bd = row["profiles"][0] > 0 and (d == 2 or all(row["profiles"]))
            done = bool(bd and (base == "A" or row["odd"]) and row["v"])
            if done:
                break
        row["done"] = done
        rows.append(row)
        dst.write_text(json.dumps(rows, separators=(",", ":")) + "\n")
        if n % 10 == 0 or not done:
            print(
                n,
                done,
                time.strftime("%H:%M:%S"),
                (
                    (row["v"], row["large"], row["odd"], row["profiles"])
                    if not done
                    else ""
                ),
                flush=True,
            )


def check_exception():
    from fractions import Fraction as F
    import sympy as s

    t = s.symbols("t")
    P = (
        729 * t**6
        + 3888 * t**5
        + 4482 * t**4
        - 4544 * t**3
        - 9435 * t**2
        - 3120 * t
        + 320
    )
    r1, r2, r3, r4 = F(-16, 9), F(-15, 9), F(24, 9), F(1, 9)
    v = r1 - t
    u = (r3 - t * (r2 - t * v)) / (v - t)
    w = r2 - t * v - u

    def red(e):
        a, b = s.cancel(e).as_numer_denom()
        return s.rem(a * s.invert(b, P, t), P, t)

    assert red(u * w - r4) == 0
    B = (
        F(2025, 352) * t**5
        + F(513, 22) * t**4
        + F(861, 176) * t**3
        - F(17935, 396) * t**2
        - F(18985, 1056) * t
        + F(2665, 396)
    )
    assert red(B**2 - ((u + 4) ** 2 - 4 * t * t) * (v * v - 4 * w)) == 0


def verify(dst):
    rows = json.loads(dst.read_text())
    by = {r["n"]: r for r in rows}
    used = [
        j
        for r in rows
        for j in [r["v"], r["large"], r["odd"], *r["profiles"], *r["trans"]]
    ]
    primes = set(primes_up_to(max(max(used), max(r["d"] for r in rows))))
    for n, R in traces(max(by)):
        r = by[n]
        d = R.degree()
        assert r["d"] == d and r["done"]
        assert labels(R) == (r["base"], ("E" if n == 10 else r["kernel"]), r["twist"])
        if d == 1:
            continue

        def dd(p):
            assert p in primes
            F = nmod_poly([int(v % p) for v in R], p)
            assert F.degree() == d and F(2) and F(-2)
            return ddf(F, p)

        if n == 10:
            assert r["kernel"] == "diagonal" and r["twist"] and r["base"] == "S"
            for j, p in enumerate(r["profiles"]):
                assert elementary_profile(dd(p), d)[j]
            check_exception()
            continue
        v = r["v"]
        dd(v)
        factors = [nmod_poly(cs, v) for cs in r["factors"]]
        product = nmod_poly([int(R[d]) % v], v)
        for h in factors:
            assert int(h[h.degree()]) == 1 and ddf(h, v) == [h.degree()]
            product *= h
        assert product == nmod_poly([int(a % v) for a in R], v)
        assert nonscalar(factors, v)
        if r["base"] == "S":
            assert (d - len(dd(r["odd"]))) % 2
        if r["large"]:
            mask = (1 << (d + 1)) - 1
            for p in r["trans"]:
                mask &= sum_mask(dd(p))
            assert mask == (1 | 1 << d) and johnson(dd(r["large"]), d, primes)
        else:
            for j, p in enumerate(r["profiles"]):
                if j and d == 2:
                    continue
                assert elementary_profile(dd(p), d)[j]
    print("Verified Gutkin signed groups for every 4 <= n <=", max(by))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    parser.add_argument("--max", type=int, default=200)
    parser.add_argument("--limit", type=int, default=30000)
    parser.add_argument("--verify", action="store_true")
    a = parser.parse_args()
    if a.verify:
        verify(a.path)
    else:
        search(a.max, a.limit, a.path)
