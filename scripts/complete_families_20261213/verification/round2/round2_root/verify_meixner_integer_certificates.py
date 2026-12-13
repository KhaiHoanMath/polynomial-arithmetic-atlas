"""Independent exact replay: three-term recurrence and rational interpolation.

The certificate producer uses the hypergeometric sum and symbolic gcdex.
This checker reconstructs the centered polynomial at n+1 rational values
using the monic three-term recurrence, and verifies the stored Bezout
identity by elementary coefficient convolution. No resultants or gcds.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
p = sp.Symbol('p')

def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a): c[i] += x
    for i, x in enumerate(b): c[i] += x
    return c

def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] += x*y
    return c

def power(a, e):
    v = [F(1)]
    for _ in range(e): v = mul(v, a)
    return v

def coeffs(expr):
    pol = sp.Poly(sp.sympify(expr), p)
    return [F(pol.nth(i)) for i in range(pol.degree()+1)]

def ev(a, x):
    v = F(0)
    for c in reversed(a): v = v*x+c
    return v

def centered(n, a, t):
    shift = F(n-1, 2) - (a+n-1)*t
    prev, cur = [F(1)], [shift+a*t, F(1)]
    for j in range(1, n):
        nxt = mul([shift-j+(a+2*j)*t, F(1)], cur)
        nxt = add(nxt, [-j*(a+j-1)*t*(t-1)*v for v in prev])
        prev, cur = cur, nxt
    return cur

results = []
data = json.loads((ROOT/'round2_generic/meixner_integer_shapes_certificates.json').read_text())
for cert in data['finite_power_certificates']:
    n, a, e = cert['n'], cert['a'], cert['power']
    m = n//e
    samples = []
    for t in range(n+1):
        q = centered(n, a, F(t))
        root = [F(0)]*m+[F(1)]
        for j in range(1, m+1):
            pe = power(root, e)
            root[m-j] += (q[n-j]-pe[n-j])/e
        rem = add(q, [-v for v in power(root, e)])
        samples.append(rem)
    places = [i for i in range(n, -1, -1) if any(s[i] for s in samples)][:2]
    assert len(places) == 2
    for i, field in zip(places, ['first_obstruction', 'second_obstruction']):
        f = coeffs(cert[field])
        vals = [ev(f, t) for t in range(n+1)]
        k = next(k for k, v in enumerate(vals) if v)
        scale = samples[k][i]/vals[k]
        assert scale and all(samples[t][i] == scale*vals[t] for t in range(n+1))
        assert len(f)-1 <= n-i
    f, g = [coeffs(cert[s]) for s in ['first_obstruction', 'second_obstruction']]
    u, v = [coeffs(cert[s]) for s in ['bezout_first', 'bezout_second']]
    identity = add(mul(u, f), mul(v, g))
    assert identity[0] == 1 and all(c == 0 for c in identity[1:])
    results.append({'a':a,'n':n,'power':e,'rational_values':n+1,
                    'recurrence_reconstruction':True,'degree_bound':n,
                    'obstruction_spectral_degrees':places,'Bezout_identity':True})
out = Path(__file__).with_name('meixner_integer_certificates_replay.json')
out.write_text(json.dumps(results, indent=2)+'\n')
print(json.dumps(results, indent=2))
