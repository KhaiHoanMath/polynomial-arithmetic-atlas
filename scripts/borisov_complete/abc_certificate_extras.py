#!/usr/bin/env python3
"""Additional checks on the Borisov abc irreducibility companion.

Run python -B -S abc_certificate_extras.py PATH_TO_COMPANION.
For optional comparison with python-flint, omit -S and add --arb.
This checks packet sets, counts, partitions and arithmetic samples.
Run the companion's check.py separately for its actual leaf proofs.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
import gzip
from math import gcd, isqrt
from pathlib import Path
from random import Random
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def geometric(n, w):
    """Sum of 2**(w*j) for 0 <= j <= n."""
    return ((1 << (w*(n+1))) - 1) // ((1 << w) - 1)


def packets(finite):
    limit = 14000
    smallest = list(range(limit+1))
    for p in range(2, isqrt(limit)+1):
        if smallest[p] == p:
            for n in range(p*p, limit+1, p):
                smallest[n] = min(smallest[n], p)
    total = 0
    for T in range(2, limit+1):
        k = T
        primes = Counter()
        while k > 1:
            p = smallest[k]
            primes[p] += 1
            k //= p
        assert primes == finite.fac(T)
        for p, r in primes.items():
            m = T // (p**r)
            # Ignore the optional p-2 for now. At each level the translates
            # either cover a full progression of step p or are disjoint.
            if m >= p-1:
                z = geometric(T//p-1, p)
            else:
                z = geometric(m-1, p)
                for i in range(1, r):
                    z *= geometric(m, p**i*(p-1))
            assert (z | (z << (p-2))) == finite.units(T, p), (T, p)
            total += 1
    assert total == 34546
    pairs = sum(gcd(b, c) == 1 for b in range(2, 7000)
                for c in range(b+1, limit+1-b)) + len(range(3, 1000))
    assert pairs == 29777769
    print("Packet sets", total, "coprime pairs", pairs)


def partition(path):
    with gzip.open(path, "rt", encoding="ascii") as source:
        events = [list(map(int, row.split())) for row in source]
    counts = Counter(event[0] for event in events)
    assert counts == {0: 256942, 1: 45050, 2: 25702, 3: 29856}
    bits = max(event[-1] for event in events)
    assert bits == 36
    scale = 1 << bits
    stream = iter(events)

    def visit(box, depth=0):
        record = next(stream)
        if record == [0]:
            return depth, 1
        i, k, r = record
        assert 1 <= i <= 3 and 0 <= r <= bits
        i -= 1
        cut = k << (bits-r)
        lo, hi = box[i]
        assert lo < cut < hi
        upper, lower = box.copy(), box.copy()
        upper[i], lower[i] = (cut, hi), (lo, cut)
        u, v = visit(upper, depth+1)
        w, t = visit(lower, depth+1)
        return max(u, w), v+t

    results = [(155654, 214061, 21), (340, 14783, 20), (340, 28098, 20)]
    for region in range(3):
        ts = [Q(11,16),1,Q(3,2),2,3,4,6,8,12,16,24,32,48,64,96,128,
              192,256,384,512,768]
        ns = [Q(19,2),13,14,16,20,24,32,48,64,96,128,192,256,384,512,768,1000]
        reps = sum(gcd(i, j) == 1 for i in range(2, 36) for j in range(2, 36))
        if region:
            ts = sorted(ts + [10])
            ns = [Q(19,2),13,14,16,18,20,24,30,40,50,64,80,100,128,160,200,
                  256,320,400,512,640,800,1000]
            reps = 1
        roots = leaves = depth = 0
        for _ in range(reps):
            for n, N in reversed(list(zip(ns, ns[1:]))):
                cuts = [t for t in ts if t < N] + [N]
                for t, T in reversed(list(zip(cuts, cuts[1:]))):
                    d, k = visit([(int(n*scale), int(N*scale)),
                                  (int(t*scale), int(T*scale)), (0, scale//2)])
                    depth = max(depth, d)
                    roots += 1
                    leaves += k
        assert (roots, leaves, depth) == results[region]
        print("Region", region, "roots", roots, "leaves", leaves, "depth", depth)
    assert next(stream, None) is None


def samples(pack, use_arb):
    rng = Random(1487)

    def endpoints(i):
        return i.lo * Q(2)**i.e, i.hi * Q(2)**i.e

    def contains(j, x, y):
        u, v = endpoints(j)
        assert u <= x <= y <= v, (j, x, y)

    values = {Q(0), Q(1), Q(-1), Q(1000), Q(-1000), Q(2048), Q(-2048)}
    for k in (-1650, -1444, -375, -193, -192, -129, -128, -61, -60, -59, -4, -2, 1, 4, 9):
        for delta in (-1, 0, 1):
            t = Q(2)**k * (1 + delta*Q(2)**-100)
            values.update((t, -t))
    for _ in range(3000):
        t = Q(rng.randrange(1, 1 << 120)) * Q(2)**rng.randrange(-1650, -109)
        values.update((t, -t))

    if use_arb:
        from flint import arb, ctx
        ctx.prec = 4608

        def ball(q):
            return arb(q.numerator) / q.denominator

        for x in values:
            z = pack(x.numerator, x.numerator, 1-x.denominator.bit_length())
            assert endpoints(z) == (x, x)
            v = ball(x)
            for method in ("exp", "expm1", "sinh", "log"):
                if method == "log" and x <= 0:
                    continue
                lo, hi = endpoints(getattr(z, method)())
                res = getattr(v, method)()
                assert ball(lo) <= res <= ball(hi), (x, method, res, lo, hi)
        print("Dyadic inputs compared with 4608-bit Arb", len(values))

    def generate(positive):
        a = 1 if positive else -(1 << 180)
        i, j = sorted(rng.randint(a, 1 << 180) for _ in range(2))
        e = rng.randint(-1650, 30)
        return pack(i, j, e), i*Q(2)**e, j*Q(2)**e

    for _ in range(10000):
        x, l, h = generate(False)
        y, L, H = generate(True)
        contains(x+y, l+L, h+H)
        contains(x-y, l-H, h-L)
        contains(x*y, min(l*L, l*H), max(h*L, h*H))
        contains(x/y, min(l/L, l/H), max(h/L, h/H))
        contains(x.min(y), min(l, L), min(h, H))
        contains(x.max(y), max(l, L), max(h, H))
    print("Signed interval pairs checked by rational arithmetic", 10000)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("companion", type=Path)
    parser.add_argument("--arb", action="store_true")
    args = parser.parse_args()
    root = args.companion.resolve()
    sys.path[:0] = [str(root/"verification"), str(root/"dyadic")]
    import finite
    import dyadic
    assert Path(finite.__file__).resolve() == root/"verification"/"finite.py"
    assert Path(dyadic.__file__).resolve() == root/"dyadic"/"dyadic.py"
    packets(finite)
    partition(root/"replay"/"splits.txt.gz")
    samples(dyadic.pack, args.arb)
    print("PASS")
