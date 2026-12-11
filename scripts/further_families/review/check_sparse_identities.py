#!/usr/bin/env python3
"""Independent finite diagnostics for the 2026-12-11 further-family audit.

These checks reconstruct objects directly. They are diagnostics, not substitutes
for the infinite proofs or the separate supplied Wronskian certificate replay.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb, isqrt
from time import perf_counter
import json

if not __debug__:
    raise RuntimeError("Independent mathematical diagnostics require assertions; do not use -O.")

from flint import fmpz_poly
import sympy as sp

started = perf_counter()
results = {}
x, h, r, z, q, t, u, v = sp.symbols("x h r z q t u v")


def irreducible_integer(coefficients):
    f = fmpz_poly(coefficients)
    scalar, factors = f.factor()
    return len(factors) == 1 and factors[0][1] == 1 and factors[0][0].degree() == f.degree()


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


# The exceptional negative dyadic levels occur sparsely; include three such
# levels and their neighbours in addition to the complete small rectangle.
levels = set(range(-80, 81))
for s in range(1, 7):
    exceptional = -4*s*s*(s+1)*(s+1)
    levels.update([exceptional-1, exceptional, exceptional+1])
dyadic_count = 0
for c in sorted(levels):
    for d in range(1, 13):
        coefficients = [-c] + [0]*(2*d)
        coefficients[d] = -1
        coefficients[2*d] = 1
        if c == 0:
            predicted = False
        elif c > 0:
            predicted = not square(1+4*c)
        elif c == -1:
            core = d
            for p in [2, 3]:
                while core % p == 0:
                    core //= p
            predicted = core == 1
        else:
            a = -c
            half_root = isqrt(a)//2 if square(a) and isqrt(a) % 2 == 0 else -1
            exceptional = half_root >= 0 and square(1+4*half_root)
            predicted = d % 2 == 1 or not exceptional
        actual = irreducible_integer(coefficients)
        assert actual == predicted, ("dyadic", c, d, actual, predicted)
        dyadic_count += 1
results["dyadic_necklace"] = {"exact_factorizations": dyadic_count,
    "d_range": [1, 12], "levels": sorted(levels), "passed": True}


# Independently reconstruct trace polynomials for y^3-y-U and test residues.
traces = [sp.Integer(3), sp.Integer(0), sp.Integer(2)]
for j in range(3, 32):
    traces.append(sp.expand(traces[j-2] + u*traces[j-3]))
trace_rows = []
for ell in [3,5,7,11,13,17,19,23,29,31]:
    cpoly = sp.Poly(traces[ell]/ell, u, domain=sp.ZZ)
    zeros = [a for a in range(ell) if int(cpoly.eval(a)) % ell == 0]
    assert zeros == ([0,6,25] if ell == 31 else [0]), (ell, zeros)
    trace_rows.append({"prime": ell, "zero_residues": zeros})
results["cubic_trace_residues"] = trace_rows


# Reeve splitting is checked against the discriminant over a rectangle, and
# all divisor-generated exceptional heights are checked even beyond it.
reeve_count = 0
reeve_exceptions = {}
for dimension in range(2, 41):
    A = dimension**2*(dimension**2-1)
    heights = {1}
    for a in range(1, isqrt(A)+1):
        if A % a == 0:
            heights.add(2*dimension**2 + a + A//a)
    for height in set(range(1, 2001)) | heights:
        disc = (2*dimension-height)**2 - 4*height*dimension*(dimension-1)
        assert square(disc) == (height in heights), ("Reeve", dimension, height)
        reeve_count += 1
    if dimension <= 5:
        reeve_exceptions[str(dimension)] = sorted(heights)
assert reeve_exceptions["3"] == [1,35,36,40,45,56,91]
results["reeve"] = {"discriminant_checks": reeve_count,
    "dimensions": [2,40], "small_exception_sets": reeve_exceptions, "passed": True}


# The Paley statement includes square orders and the isolated 125 exception.
# Build q from prime powers, so no arbitrary integer is silently called a graph.
orders = set()
for p in list(sp.primerange(2, 501)):
    a = p
    while a <= 5000:
        if a >= 5 and a % 4 == 1:
            orders.add(a)
        a *= p
paley_rows = []
for order in sorted(orders):
    a = (order-3)//2
    coefficients = [a*a, a, (3*order-11)//4, 1, 1]
    scalar, factors = fmpz_poly(coefficients).factor()
    degrees = sorted(int(f.degree()) for f,multiplicity in factors for _ in range(multiplicity))
    assert degrees == ([2,2] if square(order) else [4]), ("Paley factors",order,degrees)
    Nnumerator = 49*order*order-354*order+625
    assert not square(Nnumerator), ("Paley norm",order)
    if not square(order):
        ratio = sp.Rational(Nnumerator,16*order)
        cyclic = square(int(ratio.p)) and square(int(ratio.q))
        assert cyclic == (order in [5,125]), ("Paley cyclic",order,ratio)
    paley_rows.append({"q": order, "factor_degrees": degrees})
results["paley"] = {"orders_checked":len(paley_rows),"orders":paley_rows,"passed":True}


# Riley: independently implement the two Chebyshev initial conditions and
# verify signs, negative indices, torus units, fibres, diagonal quotients.
@lru_cache(None)
def f(j):
    if j < 0:
        return -f(-j)
    if j == 0:
        return sp.Integer(0)
    if j == 1:
        return sp.Integer(1)
    return sp.expand(r*f(j-1)-f(j-2))


def g(j):
    return sp.expand(f(j)-f(j-1))


def phi(j):
    return f(j//2) if j % 2 == 0 else g((j+1)//2)


def C(k,n):
    tau = sp.expand(phi(-k)*(phi(k+1)-phi(k-1))*(h-r-2)+2)
    bracket = sp.expand(phi(-k)*phi(k-1)*(h-r-2)-1)
    return sp.expand(f(n).subs(r,tau)*bracket+f(n-1).subs(r,tau))


riley_count = 0
for k in range(-6,7):
    for n in range(-3,4):
        p = C(k,n)
        assert p == C(-k,-n), ("Riley simultaneous sign",k,n)
        if k*n == 0:
            assert p == -1
        else:
            assert sp.Poly(p,r).degree() == (abs(2*k*n-1)-1)//2
            fibre = sp.expand(p.subs(h,0))
            expected = (-1)**(k*n)*(f(k*n)+f(k*n-1))
            # Use exact Integer(-1), including negative exponent values.
            expected = sp.Integer(-1)**(k*n)*(f(k*n)+f(k*n-1))
            assert sp.expand(fibre-expected) == 0, ("Riley fibre",k,n)
            assert sp.gcd(fibre, sp.diff(fibre,r)) in [sp.Integer(1),sp.Integer(-1)]
            assert fibre.subs(r,2) != 0
        if abs(k) == 1:
            assert sp.expand(p + g(k*n).subs(r,h-r)) == 0, ("Riley torus",k,n)
        if k == 2*n and n:
            A = sp.expand(1+f(n)**2*(h-r-2))
            B, remainder = sp.div(p,A,h,r)
            assert remainder == 0
            assert sp.Poly(A,r).degree() == 2*abs(n)-1
            assert sp.Poly(B,r).degree() == 2*abs(n)*(abs(n)-1)
        riley_count += 1
results["riley"] = {"parameter_pairs":riley_count,"k_range":[-6,6],
    "n_range":[-3,3],"identities":"mirror; degrees; zero-trace squarefree fibre; torus; diagonal divisibility","passed":True}


# Construct Carlitz polynomials by the defining permutation statistic, not
# by the manuscript's Newton-series formulas or a recurrence implementation.
carlitz = {}
for n in range(2,8):
    counts = Counter()
    for perm in permutations(range(n)):
        descents = [j+1 for j in range(n-1) if perm[j] > perm[j+1]]
        counts[len(descents),sum(descents)] += 1
    polynomial = sum(value*t**des*q**maj for (des,maj),value in counts.items())
    for k in range(n):
        e = k*(k+1)//2
        assert counts[k,e] == comb(n-1,k)
        assert counts[k,e+1] == (n+1)*comb(n-1,k)-comb(n+1,k+1)
    if n % 2 == 0:
        residual,remainder = sp.div(polynomial,1+q**(n//2)*t,t)
        assert remainder == 0
    else:
        residual = polynomial
    carlitz[n] = sp.expand(residual)
assert carlitz[4] == sp.expand((q*q*t-1)**2+3*q*(q+1)**2*t)
delta = sp.sqrt(-3)
exception_checks = 0
for a in [2,4,6,8]:
    for b in [2,4,6,8]:
        plus = q**(2*b)*x**a-1+delta*q**(b//2)*(q**b+1)*x**(a//2)
        minus = q**(2*b)*x**a-1-delta*q**(b//2)*(q**b+1)*x**(a//2)
        assert sp.expand(plus*minus-carlitz[4].subs({t:x**a,q:q**b},simultaneous=True)) == 0
        exception_checks += 1
for a,b,predicted in [(1,1,1),(2,1,1),(1,2,1),(2,2,2),(4,2,2),(2,4,2),(3,2,1)]:
    p = carlitz[4].subs({t:x**a,q:q**b},simultaneous=True)
    scalar,factors = sp.factor_list(p,x,q,extension=delta)
    assert len(factors) == predicted and all(m == 1 for _,m in factors),(a,b,factors)
results["carlitz"] = {"permutation_definition_indices":[2,7],
    "exceptional_product_identities":exception_checks,
    "geometric_factorization_boundary_cases":7,"passed":True}


# The rank-two Jack lift identities and smooth local point, including n=2,3.
jack_checks = 0
for n in range(2,17):
    m,eps = divmod(n,2)
    Q = sum((-1)**(m-l)*sp.rf(z+m+eps,l)*4**l*v**l /
        (sp.factorial(m-l)*sp.factorial(2*l+eps)) for l in range(m+1))
    Q = sp.expand(Q)
    assert Q.subs({z:sp.Rational(-1,2),v:1}) == 0
    assert sp.diff(Q,z).subs({z:sp.Rational(-1,2),v:1}) != 0
    assert sp.diff(Q,v).subs({z:sp.Rational(-1,2),v:1}) != 0
    S = sp.expand(sum(sp.rf(z,i)*sp.rf(z,n-i)*x**i /
        (sp.factorial(i)*sp.factorial(n-i)) for i in range(n+1)))
    identity = sp.rf(z,m+eps)*x**m*(x+1)**eps*Q.subs(v,(x+1)**2/(4*x))
    assert sp.cancel(S-identity) == 0
    assert S.subs({z:1-n,x:0}) == 0
    assert sp.diff(S,x).subs({z:1-n,x:0}) != 0
    assert sp.diff(S,z).subs({z:1-n,x:0}) != 0
    jack_checks += 1
results["rank_two_jack"] = {"indices_checked":jack_checks,"range":[2,16],"passed":True}

results["elapsed_seconds"] = round(perf_counter()-started,3)
results["status"] = "All independent diagnostics passed"
print(json.dumps({k:v for k,v in results.items() if k not in ["paley","cubic_trace_residues"]},indent=2))
