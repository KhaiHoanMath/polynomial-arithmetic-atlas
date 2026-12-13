#!/usr/bin/env python3
"""Exact diagnostics for adjacent_classical_power_groups.tex.

The unbounded claims are proved in the accompanying note. These checks
independently verify normalizations, all differential identities in a
finite range including boundary parameter sums, parameter discriminants,
and the illustrative quartic resolvent and constant fields.
"""
import json
from pathlib import Path
from math import gcd
import sympy as S

x, t, z = S.symbols("x t z")
counts = {}


def monic(expr):
    return S.Poly(S.expand(expr), x).monic().as_expr()


def jacobi(n, a, b):
    # Use the finite binomial sum, independently of SymPy's Jacobi rewrite
    # rules at half-integer or singular recurrence parameter sums.
    return monic(sum(S.binomial(n+a, k) * S.binomial(n+b, n-k)
                     * (x-1)**(n-k) * (x+1)**k
                     for k in range(n+1)) / 2**n)


def laguerre(n, a):
    return S.expand((-1)**n * S.factorial(n)
                    * sum(S.binomial(n+a, n-k) * (-x)**k
                          / S.factorial(k) for k in range(n+1)))


def checkzero(expr):
    assert S.expand(expr) == 0, S.factor(expr)


jacobi_shapes = [(S.Rational(-1, 2), S.Rational(-1, 2)),
                 (S.Rational(-1, 2), S.Rational(1, 2)),
                 (S.Rational(1, 3), S.Rational(2, 5)),
                 (S.Rational(-3, 4), S.Rational(-1, 4)),
                 (S.Integer(0), S.Integer(0)),
                 (S.Integer(1), S.Integer(2))]
laguerre_shapes = [S.Rational(-3, 4), S.Rational(-1, 2),
                   S.Integer(0), S.Rational(1, 3), S.Integer(7)]

counts["jacobi_differential_identities"] = 0
counts["jacobi_endpoint_log_derivatives"] = 0
counts["laguerre_differential_identities"] = 0
counts["laguerre_endpoint_log_derivatives"] = 0
counts["hermite_differential_identities"] = 0
for n in range(2, 13):
    for a, b in jacobi_shapes:
        f, g = jacobi(n, a, b), jacobi(n-1, a, b)
        q, d = a+b, a-b
        c = 4*n*(n+q)*(n+a)*(n+b) / ((2*n+q)**2*(2*n+q-1))
        assert c > 0
        checkzero((1-x*x)*S.diff(f, x) - (-n*x+n*d/(2*n+q))*f-c*g)
        checkzero((1-x*x)*S.diff(g, x)
                  - ((n+q)*x+(n+q)*d/(2*n+q))*g+(2*n+q-1)*f)
        counts["jacobi_differential_identities"] += 2
        for end, rhs in [(1, (2*n+q)/(2*(a+1))),
                         (-1, -(2*n+q)/(2*(b+1)))]:
            checkzero(S.diff(f, x).subs(x, end)/f.subs(x, end)
                      - S.diff(g, x).subs(x, end)/g.subs(x, end)-rhs)
            counts["jacobi_endpoint_log_derivatives"] += 1
    for a in laguerre_shapes:
        f, g = laguerre(n, a), laguerre(n-1, a)
        checkzero(x*S.diff(f, x)-n*f-n*(n+a)*g)
        checkzero(x*S.diff(g, x)-(x-n-a)*g+f)
        counts["laguerre_differential_identities"] += 2
        checkzero(S.diff(f, x).subs(x, 0)/f.subs(x, 0)
                  - S.diff(g, x).subs(x, 0)/g.subs(x, 0)+1/(a+1))
        counts["laguerre_endpoint_log_derivatives"] += 1
    f, g = S.hermite_prob(n, x), S.hermite_prob(n-1, x)
    checkzero(S.diff(f, x)-n*g)
    checkzero(S.diff(g, x)-x*g+f)
    counts["hermite_differential_identities"] += 2

cheb = {"D": [S.Integer(2), x], "E": [S.Integer(1), x],
        "V": [S.Integer(1), x-1], "W": [S.Integer(1), x+1]}
for name, ps in cheb.items():
    for n in range(1, 30):
        ps.append(S.expand(x*ps[-1]-ps[-2]))
counts["chebyshev_zero_value_checks"] = 0
for name in ("D", "E"):
    for n in range(2, 31):
        scale = 2 if name == "D" else 1
        f, g = cheb[name][n], cheb[name][n-1]
        if n % 2 == 0:
            assert g.subs(x, 0) == 0
            assert f.subs(x, 0) == scale*(-1)**(n//2)
        else:
            assert f.subs(x, 0) == 0
            assert g.subs(x, 0) == scale*(-1)**((n-1)//2)
        counts["chebyshev_zero_value_checks"] += 2

counts["parameter_discriminants_squarefree"] = 0
for n in range(2, 10):
    families = [(name, ps[n], ps[n-1]) for name, ps in cheb.items()]
    families.append(("Hermite", S.hermite_prob(n, x), S.hermite_prob(n-1, x)))
    families += [("Laguerre", laguerre(n, a), laguerre(n-1, a))
                 for a in [S.Integer(0), S.Rational(-1, 2)]]
    families += [("Jacobi", jacobi(n, a, b), jacobi(n-1, a, b))
                 for a, b in [(S.Rational(-3, 4), S.Rational(-1, 4)),
                              (S.Integer(1), S.Integer(2))]]
    for name, f, g in families:
        assert S.gcd(f, g) == 1
        d = S.Poly(S.discriminant(f-t*g, x), t)
        assert d.degree() == 2*n-2, (name, n, d.degree())
        assert d.eval(0) != 0
        assert S.gcd(d, d.diff()).degree() == 0, (name, n)
        counts["parameter_discriminants_squarefree"] += 1

counts["quartic_discriminant_resolvent_checks"] = 0
for s in range(1, 9):
    f = x**4-t**s*x*x-1
    checkzero(S.discriminant(f, x)+16*(t**(2*s)+4)**2)
    # Standard cubic resolvent for x^4+b*x^2+d.
    b, d = -t**s, -1
    resolvent = z**3-b*z*z-4*d*z+4*b*d
    checkzero(resolvent-(z+t**s)*(z*z+4))
    counts["quartic_discriminant_resolvent_checks"] += 2

counts["explicit_sextic_and_laguerre_examples"] = 0
checkzero(cheb["E"][3].subs(x, x*x)-t*t*cheb["E"][2].subs(x, x*x)
          -(x**6-t*t*x**4-2*x*x+t*t))
checkzero(cheb["D"][3].subs(x, x*x)-t*t*cheb["D"][2].subs(x, x*x)
          -(x**6-t*t*x**4-3*x*x+2*t*t))
checkzero(laguerre(3, S.Integer(0))-t*laguerre(2, S.Integer(0))
          -(x**3-(9+t)*x*x+(18+4*t)*x-(6+2*t)))
counts["explicit_sextic_and_laguerre_examples"] = 3

result = {"status": "passed", "scope": "Finite exact diagnostics; no finite check is used to prove the unbounded theorem.",
          "checks": counts, "total_exact_checks": sum(counts.values()),
          "sympy_version": S.__version__}
Path(__file__).with_name("adjacent_classical_checks.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
