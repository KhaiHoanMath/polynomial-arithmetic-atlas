"""Exact finite identities used in the weighted-divisor quintic proof."""
import json
import sympy as s

x, a, b = s.symbols("x a b")
P = x**5-a*x**4-b*x**3+a*b
H = (256*a**6 + 1600*a**4*b + 27*a**2*b**3
     + 2250*a**2*b**2 - 3125*a**2*b + 108*b**4)
delta = -a**2*b**3*H
assert s.expand(s.discriminant(P, x)-delta) == 0
assert s.expand(delta.subs(b, 2)
                + 16*a**2*(128*a**6+1600*a**4+1483*a**2+864)) == 0
assert s.expand(delta.subs(b, -2)
                - 16*a**2*(128*a**6-1600*a**4+7517*a**2+864)) == 0

records = []
for bv, prime, roots in [
    (-2, 3617, [504, 770, 1221, 2324, 2418]),
    (2, 8089, [1175, 2224, 5437, 7559, 7875]),
]:
    # Trial division is sufficient and removes dependence on a primality oracle.
    assert prime > 1 and all(prime % d for d in range(2, s.integer_nthroot(prime, 2)[0]+1))
    assert len(set(roots)) == 5
    coeffs = s.Poly(s.prod(x-r for r in roots)-P.subs({a: 3, b: bv}), x).all_coeffs()
    assert all(int(c) % prime == 0 for c in coeffs)
    signs = [1 if pow(r, (prime-1)//2, prime) == 1 else -1 for r in roots]
    assert set(signs) == {-1, 1}
    assert prime % 4 == 1
    assert int(delta.subs({a: 3, b: bv})) % prime != 0
    records.append({"a": 3, "b": bv, "prime": prime, "roots": roots,
                    "quadratic_characters": signs})

# The 2-adic H claim uses a=2c, c odd, b odd.
c = s.symbols("c")
H2 = s.Poly(s.expand(H.subs(a, 2*c)/4), c, b)
assert all(v.q == 1 for v in H2.coeffs())
for cv in [1, 3]:
    for bv in [1, 3]:
        assert int(H2.as_expr().subs({c: cv, b: bv})) % 2 == 1
# For a=3c, 3 does not divide cb; H/9 is -3125*c^2*b mod 3.
H3 = s.Poly(s.expand(H.subs(a, 3*c)/9), c, b)
assert all(v.q == 1 for v in H3.coeffs())
assert all(int(v) % 3 == 0 for v in s.Poly(H3.as_expr()+3125*c**2*b, c, b).coeffs())

print(json.dumps({"discriminant_identity": "verified", "split_prime_certificates": records,
                  "small_prime_valuation_identities": "verified"}, indent=2))
