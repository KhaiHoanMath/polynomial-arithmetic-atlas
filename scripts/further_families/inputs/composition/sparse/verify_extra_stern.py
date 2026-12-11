"""Exact diagnostics for the extra Stern-family proofs (not a proof by sampling).

Run from any directory with Python 3 and SymPy. Results are written beside this
script. The mathematical proofs cover all parameters; these finite checks catch
identity, parameter-range, and boundary-case transcription errors.
"""

from functools import lru_cache
from pathlib import Path
import json
import sympy as sp

x, p, b, c = sp.symbols("x p b c")
counts = {}


def eq(left, right):
    assert sp.expand(left - right) == 0, (left, right)


def quotient(f, g):
    q, r = sp.div(f, g, x)
    assert r == 0
    return sp.expand(q)


def irreducible(f):
    q = sp.Poly(f, x, domain=sp.QQ)
    assert q.degree() > 0 and q.is_irreducible, f


@lru_cache(None)
def stern(n):
    if n < 2:
        return sp.Integer(n)
    if n % 2 == 0:
        return sp.expand(x * stern(n // 2))
    return sp.expand(stern(n // 2) + stern(n // 2 + 1))


@lru_cache(None)
def ds(n):
    if n < 2:
        return sp.Integer(n)
    if n % 2 == 0:
        return ds(n // 2).subs(x, x**2)
    return sp.expand(x * ds(n // 2).subs(x, x**2)
                     + ds(n // 2 + 1).subs(x, x**2))


def prime_a(n, pp, bb):
    return pp*x**n + (pp+bb)*sum(x**j for j in range(2, n)) + (pp+1)*x + 1


def prime_b(n, pp, bb):
    return pp*x**n + (pp+bb)*sum(x**j for j in range(2, n)) + (bb+1)*x + 1


def quadratic(m, pp, cc):
    return quotient(x**m*(pp*x**2+pp*x+2)
                    - (cc*x**3+pp*x**2+(pp+1-cc)*x+1), x-1)


def modulus_square(f):
    return sp.expand(f * f.subs(x, 1/x))


# The three general unit-circle identities are checked symbolically.
eq(modulus_square(p*x+b)
   - modulus_square((b-1)*x**2+p*x+1),
   -(b-1)*(x-1/x)**2)
eq(modulus_square(p*x+b)
   - modulus_square((p-1)*x**2+b*x+1),
   -(p-1)*(x-1/x)**2)
y = x + 1/x
D = c*c - (p-1)*c + p
eq(modulus_square(p*x*x+p*x+2)
   - modulus_square(c*x**3+p*x*x+(p+1-c)*x+1),
   (2-y)*(c*(y+2)**2-D*(y+2)+1))
counts["symbolic_unit_circle_identities"] = 3

count = 0
for k in range(5, 23):
    eq(stern(2**k-11), prime_a(k-3, 3, 2))
    eq(stern(2**k-13), prime_b(k-3, 3, 2))
    count += 2
for k in range(7, 23):
    eq(stern(2**k-45), quadratic(k-5, 5, 2))
    eq(stern(2**k-51), quadratic(k-5, 5, 3))
    count += 2
eq(stern(19), 3*x*x+3*x+1)
eq(stern(13), 2*x*x+2*x+1)
eq(stern(5), 2*x+1)
eq(stern(3), x+1)
eq(stern(1), 1)
counts["ordinary_stern_identities"] = count + 5

count = 0
for pp in (2, 3, 5, 7, 11):
    for bb in range(1, pp):
        for n in range(2, 17):
            f = prime_b(n, pp, bb)
            r = quotient(f, (x+1)**(n % 2))
            irreducible(r)
            assert sp.gcd(r, x+1) == 1
            count += 1
            if bb >= 2:
                f = prime_a(n, pp, bb)
                r = quotient(f, (x+1)**(1-n % 2))
                irreducible(r)
                assert sp.gcd(r, x+1) == 1
                count += 1
counts["linear_seed_prime_leading_cases"] = count

count = 0
for pp in (3, 5, 7, 11, 13):
    for cc in range(1, pp-1):
        for m in range(2, 17):
            f = quadratic(m, pp, cc)
            cyclo = (x*x+x+1)**int(cc == 1 and m % 3 == 0)
            r = quotient(f, cyclo)
            irreducible(r)
            assert sp.gcd(r, cyclo) == 1
            count += 1
counts["quadratic_seed_prime_leading_cases"] = count

seeds = {
    11: 1+x+x**3+x**4+x**5,
    13: 1+x+x**2+x**5+x**6,
    17: 1+x+x**2+x**4+x**8,
    31: 1+x+x**3+x**7+x**15,
}
for n, f in seeds.items():
    eq(ds(n), f)
eq(seeds[17], sp.cyclotomic_poly(5, x)*(x**4-x**3+1))
U = x**12-x**9+x**8-x**7+x**6-x**5-x**3+x**2+x-1
V = -x**12+x**11-x**10+x**8+x**7+x**6+x**3+x**2+x-1
f = seeds[31]
fstar = sp.expand(x**15*f.subs(x, 1/x))
assert sp.Poly(U*f+V*fstar-x-1, x, modulus=3).is_zero
counts["ds_exact_seed_and_bezout_identities"] = 6

lower_seeds = {
    1: sp.Integer(1),
    3: x+1,
    5: x*x+x+1,
    7: 1+x+x**3,
    9: 1+x+x*x+x**4,
    15: 1+x+x**3+x**7,
}
for n, f in lower_seeds.items():
    eq(ds(n), f)
for n in (7, 9, 15):
    f = lower_seeds[n]
    fstar = sp.expand(x**sp.degree(f, x)*f.subs(x, 1/x))
    assert sp.gcd(f, fstar) == 1
counts["ds_lower_term_seed_checks"] = 9

# Exact algebra in the five-point distance reconstruction.
aa, bb, cc, nn = sp.symbols("aa bb cc nn")
anchors = (0, aa, bb, cc, nn)
distances = [anchors[j]-anchors[i]
             for i in range(5) for j in range(i+1, 5)]
eq(sum(distances), 4*nn+2*(cc-aa))
remaining = (bb, bb-aa, cc-bb, nn-bb)
eq(sum(d**2 for d in remaining),
   4*bb**2-2*(aa+cc+nn)*bb+aa**2+cc**2+nn**2)
eq(sum(d**3 for d in remaining),
   3*(cc+nn-aa)*bb**2+3*(aa**2-cc**2-nn**2)*bb-aa**3+cc**3+nn**3)
eq((cc+nn-aa)*(aa+cc+nn)-2*(cc**2+nn**2-aa**2),
   aa**2-(nn-cc)**2)
counts["five_point_distance_identities"] = 4

# The numerical value s(n) suffices to diagnose the five-term index list.
@lru_cache(None)
def s(n):
    if n < 2:
        return n
    return s(n//2) if n % 2 == 0 else s(n//2)+s(n//2+1)

for n in range(1, 10001):
    odd = n
    while odd % 2 == 0:
        odd //= 2
    assert (s(n) == 5) == (odd in seeds)
    assert (s(n) <= 5) == (odd in (seeds.keys() | lower_seeds.keys()))
counts["ds_index_classification_checks"] = 10000
counts["ds_at_most_five_index_checks"] = 10000

count = 0
for f in (seeds[11], seeds[13], x**4-x**3+1, seeds[31],
          lower_seeds[7], lower_seeds[9], lower_seeds[15]):
    for u in range(1, 13):
        irreducible(f.subs(x, x**u))
        count += 1
counts["ds_strong_irreducibility_cases"] = count

count = 0
for m in range(2, 9):
    for cc in (1, 2, 3):
        f = quadratic(m, 5, cc)
        r = quotient(f, (x*x+x+1)**int(cc == 1 and m % 3 == 0))
        for u in range(2, 6):
            irreducible(r.subs(x, x**u))
            count += 1
counts["quadratic_seed_power_cases"] = count

result = {"status": "all exact diagnostics passed", "counts": counts,
          "sympy_version": sp.__version__,
          "scope": "Finite diagnostics; the accompanying proofs are uniform."}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
