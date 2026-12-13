#!/usr/bin/env python3
"""Exact reproducibility checks for the primitive-direction Carlitz-3 theorem.

The unbounded assertion is proved in carlitz3_primitive_directions.md.
These checks verify its algebraic identities and a finite independent grid.
No floating-point inference is used.
"""
from collections import Counter
from itertools import permutations
from math import gcd
import argparse
import json
import sympy as s

u, t, X, Q, T, q = s.symbols("u t X Q T q")
psi = -(2*u+1)/(u+2)


def build_carlitz3():
    ans = 0
    for p in permutations(range(1, 4)):
        des = [i for i in range(1, 3) if p[i-1] > p[i]]
        ans += T**len(des) * q**sum(des)
    return s.expand(ans)


def poly_mod_pow(base, exponent, modulus):
    ans = s.Poly(1, u, domain=s.QQ)
    base = s.rem(base, modulus)
    if exponent < 0:
        base = s.invert(base, modulus)
        exponent = -exponent
    while exponent:
        if exponent & 1:
            ans = s.rem(ans * base, modulus)
        base = s.rem(base * base, modulus)
        exponent >>= 1
    return ans


def critical_value_collision(a, c):
    """Exact test for f(u)=+/-1 at either additional critical point."""
    modulus = s.Poly(2*c*u*u+(5*c-3*a)*u+2*c, u, domain=s.QQ)
    psi_mod = s.rem(s.Poly(-2*u-1, u, domain=s.QQ) *
                    s.invert(s.Poly(u+2, u, domain=s.QQ), modulus), modulus)
    value = s.rem(poly_mod_pow(s.Poly(u, u, domain=s.QQ), -c, modulus) *
                  poly_mod_pow(psi_mod, a, modulus), modulus)
    bad = []
    for sign in (1, -1):
        if s.gcd(modulus, value-s.Poly(sign, u, domain=s.QQ)).degree() > 0:
            bad.append(sign)
    return bad


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bound", type=int, default=25)
    parser.add_argument("--output", default="carlitz3_verification.json")
    args = parser.parse_args()
    identities = {}
    identities["permutation_definition"] = (
        build_carlitz3() == 1+2*q*T+2*q*q*T+q**3*T*T)
    identities["mobius_involution"] = s.cancel(psi.subs(u, psi)-u) == 0
    identities["reciprocal_identity"] = s.cancel(psi.subs(u, 1/u)-1/psi) == 0
    aa, cc = s.symbols("aa cc")
    log_derivative = -cc/u+3*aa/((2*u+1)*(u+2))
    numerator = s.cancel(log_derivative*u*(2*u+1)*(u+2))
    identities["critical_equation"] = s.expand(
        numerator+(2*cc*u*u+(5*cc-3*aa)*u+2*cc)) == 0
    identities["critical_discriminant"] = s.expand(s.discriminant(
        2*cc*u*u+(5*cc-3*aa)*u+2*cc, u)-3*(aa-3*cc)*(3*aa-cc)) == 0
    phi = (2*u+1)/(u+2)
    ratio = (2*u+5+2/u)/3
    identities["log_inequality_derivative"] = s.cancel(
        ratio*s.diff(phi,u)/phi-1/u) == 0
    P31 = t*u*(u+2)**3+(2*u+1)**3
    P13 = t*u**3*(u+2)+(2*u+1)
    identities["tetrahedral_discriminant_31"] = s.factor(s.discriminant(P31,u)) == -3*(324*t*(t+1))**2
    identities["tetrahedral_discriminant_13"] = s.factor(s.discriminant(P13,u)) == -3*(12*t*(t+1))**2
    exceptional = {(3,1), (1,3), (-3,-1), (-1,-3)}
    checked = 0
    found = []
    for a in range(-args.bound, args.bound+1):
        for c in range(-args.bound, args.bound+1):
            if a == 0 or c == 0 or gcd(a,c) != 1:
                continue
            bad = critical_value_collision(a,c)
            assert bool(bad) == ((a,c) in exceptional), (a,c,bad)
            if bad:
                assert bad == [-1]
                found.append([a,c,bad])
            checked += 1
    # Arbitrary parameter columns do not change the spectral degree.
    degree_checks = 0
    for a in range(-4,5):
        for c in range(-4,5):
            if gcd(a,c) != 1:
                continue
            for b in range(-2,3):
                for d in range(-2,3):
                    if a*d-b*c == 0:
                        continue
                    coeff = Counter()
                    coeff[0] += 1
                    coeff[a] += 2*Q**b
                    coeff[c] += 2*Q**d
                    coeff[a+c] += Q**(b+d)
                    nonzero = [k for k,v in coeff.items() if s.expand(v) != 0]
                    assert max(nonzero)-min(nonzero) == abs(a)+abs(c)
                    degree_checks += 1
    assert all(identities.values()), identities
    result = {
        "exact_identities": identities,
        "primitive_nonzero_direction_box": [-args.bound,args.bound],
        "critical_value_pairs_checked": checked,
        "exceptional_directions_found": found,
        "parameter_column_degree_checks": degree_checks,
        "scope": "Finite exact verification; the unbounded proof is in the companion note."
    }
    with open(args.output,"w") as fh:
        json.dump(result,fh,indent=2)
        fh.write("\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
