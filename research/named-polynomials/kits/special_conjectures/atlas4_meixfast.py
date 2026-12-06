"""Higher-degree Habsieger--Meixner residual certificates by Jordan's theorem."""

import argparse, json, time
from pathlib import Path
from atlas4_meixcert import primes_up_to, residuals, probe, ddf
from atlas4_yvcert import sum_mask, johnson


def search(nmax, dest, b_list):
    primes = primes_up_to(max(20000, 10 * nmax))
    pset = set(primes)
    rows = []
    for beta in b_list:
        for n, f in residuals(beta, nmax):
            if n < 10:
                continue
            d = f.degree()
            if not any(d // 2 < p <= d - 3 for p in primes if p <= d):
                continue
            mask = (1 << (d + 1)) - 1
            trans = []
            large = odd = 0
            for p in primes:
                if p <= n + 1:
                    continue
                ds = probe(f, p)
                if not ds:
                    continue
                new = mask & sum_mask(ds)
                if new != mask:
                    trans.append(p)
                    mask = new
                if not large and johnson(ds, d, pset):
                    large = p
                if not odd and (d - len(ds)) % 2:
                    odd = p
                if mask == (1 | 1 << d) and large and odd:
                    break
            assert mask == (1 | 1 << d) and large and odd, (n, beta)
            rows.append(dict(n=n, beta=beta, d=d, trans=trans, large=large, odd=odd))
            if n % 10 == 0:
                print(beta, n, time.strftime("%H:%M:%S"), flush=True)
            if len(rows) % 10 == 0:
                dest.write_text(json.dumps(rows, separators=(",", ":")) + "\n")
    dest.write_text(json.dumps(rows, separators=(",", ":")) + "\n")


def verify(src):
    rows = json.loads(src.read_text())
    by = {(r["beta"], r["n"]): r for r in rows}
    used = {p for r in rows for p in [r["large"], r["odd"], *r["trans"], r["d"]]}
    primes = set(primes_up_to(max(used)))
    for beta in sorted({r["beta"] for r in rows}):
        for n, f in residuals(beta, max(r["n"] for r in rows if r["beta"] == beta)):
            if (beta, n) not in by:
                continue
            r = by[(beta, n)]
            d = f.degree()
            assert d == r["d"]
            mask = (1 << (d + 1)) - 1
            for p in r["trans"]:
                assert p in primes
                mask &= sum_mask(ddf(f, p))
            assert mask == (1 | 1 << d)
            p = r["large"]
            assert p in primes and johnson(ddf(f, p), d, primes)
            p = r["odd"]
            assert p in primes and (d - len(ddf(f, p))) % 2
    print(
        "Verified",
        len(rows),
        "additional Meixner group certificates through n =",
        max(r["n"] for r in rows),
    )


if __name__ == "__main__":
    par = argparse.ArgumentParser()
    par.add_argument("path", type=Path)
    par.add_argument("--max", type=int, default=700)
    par.add_argument("--betas", type=int, nargs="+", default=[1, 2])
    par.add_argument("--verify", action="store_true")
    a = par.parse_args()
    if a.verify:
        verify(a.path)
    else:
        search(a.max, a.path, a.betas)
