"""Independent scalar proof checker, no nonstandard dependencies or bitsets.

For b>1 include all coprime 2<=b<c, a=b+c<=14000. For b=1,
include 3<=a<1000. Integer-only filters and no result-file inputs.
"""
from math import gcd, lcm, prod
from bisect import bisect_left
from collections import Counter
import json

LIMIT = 14000
F = [{} for i in range(LIMIT+1)]
for p in range(2,LIMIT+1):
    if F[p]:
        continue
    m = p
    while m <= LIMIT:
        for n in range(m, LIMIT+1, m):
            F[n][p] = F[n].get(p,0)+1
        m *= p
D = [[] for i in range(LIMIT+1)]
for i in range(2,LIMIT):
    for n in range(2*i, LIMIT+1, i):
        D[n].append(i)


def degrees(a):
    # At each p|a, d=0 or -2 mod p. Generate first at the largest p.
    bound = (a-2)//2
    p = max(F[a])
    out = []
    for r in {0,(-2)%p}:
        for d in range(r or p, bound+1, p):
            if all(d*(d+2)%q == 0 for q in F[a]):
                out.append(d)
    return sorted(out)


def assignments():
    # Write c = h*t. Every nonunit allocation s_p is t*j_p.
    # Their spread is <= b-2, their maximum is <= (b+c-2)/2.
    for c in range(2,999):
        yield 1, c, 1, 1, (c-1)//2, ()
    for b in range(2, (LIMIT-1)//2+1):
        # d<c forces v_p(u) <= v_p(b)-1 at every p|b.
        top = b//prod(F[b])
        if top == 1:
            continue
        for u in D[top]+[top]:
            h = lcm(*(r//gcd(r,F[u].get(p,0)) for p,r in F[b].items()))
            if gcd(h,b) != 1:
                continue
            J = [(p, h*F[u].get(p,0)//r) for p,r in F[b].items()]
            lo = min(j for p,j in J)
            hi = max(j for p,j in J)
            stop = (LIMIT-b)//h
            if hi > lo:
                stop = min(stop,(b-2)//(hi-lo))
            if 2*hi > h:
                stop = min(stop,(b-2)//(2*hi-h))
            for t in range(b//h+1, stop+1):
                if gcd(t,b) != 1:
                    continue
                yield b,h*t,u,t*hi,b-2+t*lo,tuple((p,t*j) for p,j in J)


def allowed_c(b,c,u,v,d):
    other = 1
    for p,r in F[c].items():
        s,m = divmod(b*F[v].get(p,0),r)
        if m:
            return False
        k = d-s
        if k < 0 or k > c-2 or k*(k+2)%p:
            return False
        if not s:
            other *= p**r
    sign = -1 if d%2 else 1
    return pow(v,c,other) == pow(sign*u,c,other)


def check():
    seen = Counter(annuli=0)
    failed = []
    a_deg = [degrees(a) if a>=3 else [] for a in range(LIMIT+1)]
    for b,c,u,lower,upper,offsets in assignments():
        seen['leading_assignments'] += 1
        a = b+c
        alist = a_deg[a]
        pos = bisect_left(alist,lower)
        while pos < len(alist) and alist[pos] <= upper:
            d = alist[pos]
            pos += 1
            if any((d-s)*(d+2-s)%p for p,s in offsets):
                continue
            seen['degrees_after_a_b'] += 1
            e = a-2-d
            sign_d = (-1)**d
            mod_b = prod(p**r for p,r in F[b].items() if u%p)
            for v in D[c]:
                if pow(v,a,a) != pow(sign_d*u,a,a):
                    continue
                if pow(u,b,mod_b) != pow(sign_d*v,b,mod_b):
                    continue
                if not allowed_c(b,c,u,v,d):
                    continue
                seen['g_congruences_and_c_degree'] += 1
                U,V = b//u,c//v
                mod_c = prod(p**r for p,r in F[c].items() if V%p)
                if pow(V,c,mod_c) != pow((-1)**e*U,c,mod_c):
                    continue
                seen['h_congruence'] += 1
                if len(F[a]) == 1:
                    p = max(F[a])
                    if a>p and d>a//p-2:
                        continue
                seen['prime_power_a_cap'] += 1
                if v**c*b**d >= u**c*(b+2*c)**d:
                    continue
                if u**b*c**d >= v**b*(c+2*b)**d:
                    continue
                if V**c*b**e >= U**c*(b+2*c)**e:
                    continue
                if U**b*c**e >= V**b*(c+2*b)**e:
                    continue
                seen['annuli'] += 1
                failed.append((a,b,c,u,v,d))
    return dict(limit=LIMIT,counts=dict(seen),failures=failed)


if __name__ == '__main__':
    summary = check()
    print(json.dumps(summary,indent=2))
    if summary['failures']:
        raise SystemExit(1)
