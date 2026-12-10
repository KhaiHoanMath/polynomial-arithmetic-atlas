#!/usr/bin/env python3
"""Finite independent checks for the central Carlitz reduction and signed graph.

Computes the central weighted residual directly from every coefficient of the
integer Carlitz recurrence. The partial fraction derivation is not used.
These checks supplement the proof, which has no upper bound on the index.
Requires Python 3.9 or newer, standard library only.
Run from the repository root: python scripts/check_carlitz_middle.py
"""
from collections import Counter, deque
from itertools import combinations
from math import comb, factorial, isqrt
import json


def require(ok, *context):
    if not ok:
        raise AssertionError(context)


def order(x, p):
    require(x != 0, "valuation of zero")
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def mul_window(poly, length):
    """Exact multiplication by 1+q+...+q^(length-1)."""
    acc, out = 0, []
    for i in range(len(poly) + length - 1):
        if i < len(poly):
            acc += poly[i]
        if i >= length:
            acc -= poly[i-length]
        out.append(acc)
    return out


def coefficient_rows(bound):
    row = [[1]]
    for n in range(2, bound + 1):
        new = []
        for i in range(n):
            a = mul_window(row[i], i + 1) if i < n - 1 else []
            b = [0] * i + mul_window(row[i-1], n - i) if i else []
            c = [0] * max(len(a), len(b))
            for v in (a, b):
                for k, x in enumerate(v):
                    c[k] += x
            new.append(c)
        row = new
        if n >= 5 and n % 2:
            yield n, row


def central_check(n, row, counts):
    m = (n - 1) // 2
    P, p, a = max((p**order(m+1,p), p, order(m+1,p))
                  for p in range(2, m+2) if prime(p) and (m+1)%p == 0)
    B = comb(2*m, m)
    vB = order(B, p)
    require(vB <= a*P, "Legendre bound", n)
    require(a*(2*((m*m+1)//2)) > vB, "extra term", n)
    beta = n * pow((m+1)//P, -1, p) % p
    require(beta != 0, "beta unit", n)
    res = {}
    unit_inverse = pow(B//(p**vB), -1, p)
    require(sum(map(sum,row))==factorial(n),"mass",n)
    for k, poly in enumerate(row):
        for e, c in enumerate(poly):
            if c == 0:
                continue
            counts["nonzero_terms"] += 1
            w = m*m - n*k + 2*e
            require(w >= 0, "negative weight", n, k, e)
            v = order(c, p)
            total = v + a*w - vB
            require(total >= 0, "nonintegral coefficient", n, k, e)
            if total == 0:
                res[k, w] = (c // (p**v)) * unit_inverse % p
    require(res == {(m,0):1, (m-1,1):beta, (m+1,1):beta},
            "central reduction",n,p,res)
    counts["central_initial_forms"] += 1
    if p == 2:
        counts["dyadic_initial_forms"] += 1
    if n >= 7:
        p2 = max(i for i in range(2, n) if prime(i))
        r = n-p2
        require(1 <= r < m, "prime range", n)
        require((m*m+1)//2 > m-r, "gap", n)
        require((2*m)%p2 != 0, "first coefficient unit", n)
        active = {i:order(n-i,p2)-order(i,p2)
                  for i in range(1,n) if (n-i)*i%p2==0}
        require(active == {r:1,p2:-1}, "product valuation", n)
        require(m-r+1 > m/2 or prime(m), "pair orbit", n)
        counts["pair_ranges"] += 1


def signed_check(m, counts):
    """Compare a tree of ordinary swaps with one additional crossed swap."""
    for i,j in combinations(range(m),2):
        generators = []
        for k,l,twist in [(v,v+1,0) for v in range(m-1)]+[(i,j,1)]:
            g = list(range(2*m))
            for bit in (0,1):
                g[2*k+bit] = 2*l + (bit ^ twist)
                g[2*l+bit] = 2*k + (bit ^ twist)
            generators.append(g)
        identity = tuple(range(2*m))
        seen, queue = {identity}, deque([identity])
        while queue:
            element = queue.popleft()
            for g in generators:
                nxt = tuple(g[x] for x in element)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        require(len(seen)==2**(m-1)*factorial(m),"signed graph",m,i,j)
        counts["signed_graph_orders"] += 1


def main():
    counts = Counter()
    for n,row in coefficient_rows(101):
        central_check(n,row,counts)
    for m in range(2,7):
        signed_check(m,counts)
    print(json.dumps({"odd_indices":[5,101],"signed_degrees":[2,6],**counts},
                     indent=2, sort_keys=True))


if __name__=="__main__":
    main()
