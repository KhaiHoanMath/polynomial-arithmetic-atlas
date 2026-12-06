"""Signed-root extension from the Gutkin trace polynomial to C_n^(2)."""

from pathlib import Path
import json, math, argparse
from flint import nmod_poly, fmpz_poly
from atlas4_gutkin import traces
from atlas4_gutcert import data, is_sq
from atlas4_meixcert import primes_up_to
from atlas4_fastmod import irreduc


def trace_discriminant_class(n):
    # Stieltjes' Jacobi discriminant at alpha=3/2, beta=(n mod 2)-1/2.
    degree, delta = divmod(n - 2, 2)
    D = 1
    for k in range(1, degree + 1):
        D *= k if k % 2 else (2 * k + 3) * (2 * k + 2 * delta - 1)
        if (degree - k) % 2:
            D *= degree + k + 1 + delta
    return D


def tags(R, n):
    d = R.degree()
    N = (-1) ** d * int(R(-2)) * int(R[d])
    D = trace_discriminant_class(n)
    if n <= 100:
        assert is_sq(D * int(R.discriminant()))
    if is_sq(N):
        return "even"
    if is_sq(D * N):
        return "twisted"
    return "all"


def bits(hs, p):
    L = math.lcm(*(h.degree() for h in hs))
    return {
        (L // h.degree())
        * int(pow((-1) ** h.degree() * int(h(-2)), (p - 1) // 2, p) == p - 1)
        % 2
        for h in hs
    }


def search(mx, limit, path):
    ps = primes_up_to(limit)
    rows = []
    for n, R in traces(mx):
        d = R.degree()
        r = dict(n=n, d=d, kernel=tags(R, n), p=0, gap=False)
        if d == 1:
            rows.append(r)
            continue
        for p in ps:
            if p <= n + 1:
                continue
            hs = data(R, p)
            if not hs or len(bits(hs, p)) <= 1:
                continue
            r["p"] = p
            r["factors"] = [[int(c) for c in h] for h in hs]
            break
        if not r["p"]:
            r["gap"] = True
            print("GAP", n, d, r["kernel"], flush=True)
        rows.append(r)
        if n % 50 == 0:
            print(n, flush=True)
            path.write_text(json.dumps(rows, separators=(",", ":")) + "\n")
    path.write_text(json.dumps(rows, separators=(",", ":")) + "\n")


def gegen_traces(mx):
    # If Z=2X and Y=Z^2-2, write C_j^(2)(Z/2)=Z^(j mod 2) R_{j+2}(Y).
    Y2 = fmpz_poly([2, 1])
    previous, current = fmpz_poly([1]), fmpz_poly([2])
    for j in range(2, mx - 1):
        scale = Y2 if j % 2 == 0 else 1
        following, remainder = divmod((j + 1) * scale * current - (j + 2) * previous, j)
        assert not remainder
        previous, current = current, following
        yield j + 2, current


def verify(path, first=4, last=None):
    rows = json.loads(path.read_text())
    by = {r["n"]: r for r in rows}
    assert len(by) == len(rows) and set(by) == set(range(4, max(by) + 1))
    last = max(by) if last is None else last
    assert 4 <= first <= last <= max(by)
    primes = set(primes_up_to(max(r["p"] for r in rows)))
    for n, R in gegen_traces(last):
        if n < first:
            continue
        r = by[n]
        d = R.degree()
        assert r["d"] == d and r["kernel"] == tags(R, n)
        if d == 1:
            assert r["kernel"] == "all" and not is_sq(-int(R(-2)) * int(R[d]))
            continue
        assert not r["gap"]
        p = r["p"]
        assert p in primes
        F = nmod_poly([int(a % p) for a in R], p)
        assert F.degree() == d and F(-2) and not F.gcd(F.derivative()).degree()
        hs = [nmod_poly(cs, p) for cs in r["factors"]]
        prod = nmod_poly([int(R[d]) % p], p)
        for h in hs:
            assert int(h[h.degree()]) == 1 and irreduc(h, p)
            prod *= h
        assert prod == F and len(bits(hs, p)) == 2
    print("Verified signed kernel for C_k^(2),", first - 2, "<= k <=", last - 2)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("path", type=Path)
    p.add_argument("--max", type=int, default=1000)
    p.add_argument("--limit", type=int, default=10000)
    p.add_argument("--verify", action="store_true")
    p.add_argument("--first", type=int, default=4)
    p.add_argument("--last", type=int, default=None)
    a = p.parse_args()
    if a.verify:
        verify(a.path, a.first, a.last)
    else:
        search(a.max, a.limit, a.path)
