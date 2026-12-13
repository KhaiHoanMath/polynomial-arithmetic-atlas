#!/usr/bin/env python3
"""Exact identities and small-prime Bezout squarefreeness certificates."""
from math import factorial, gcd
from pathlib import Path
import hashlib
import json
import sympy as S

HERE = Path(__file__).resolve().parent
Y, p = S.symbols("Y p")

def q(n):
    return S.expand(sum(S.Integer(factorial(n)) * (-p)**(n-k) * S.ff(Y, k) / factorial(k)
                        for k in range(n+1)))

def multiply_mod(a, b, modulus):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] = (out[i+j] + x*y) % modulus
    return out

def verify_bezout_coefficients(delta, u, v, modulus):
    derivative = [(i * delta[i]) % modulus for i in range(1, len(delta))]
    a = multiply_mod(u, delta, modulus)
    b = multiply_mod(v, derivative, modulus)
    a += [0] * max(0, len(b)-len(a))
    b += [0] * max(0, len(a)-len(b))
    residual = [(x+y) % modulus for x, y in zip(a, b)]
    assert residual[0] == 1 and not any(residual[1:])

def main():
    difference_count = grid_count = differential_count = 0
    cache = {}
    for n in range(1, 21):
        Q = cache[n] = q(n)
        L = n*(1-p) - (1-2*p)*Y
        identity = p*(n-Y)*Q.subs(Y, Y+1) + (1-p)*Y*Q.subs(Y, Y-1) + L*Q
        assert S.Poly(S.expand(identity), Y, p).is_zero
        difference_count += 1
        ode = p*(1-p)*S.diff(Q, p, 2) + (1+Y-n+(n-2)*p)*S.diff(Q, p) + n*Q
        assert S.Poly(S.expand(ode), Y, p).is_zero
        differential_count += 1
        for j in range(n+1):
            expected = (-1)**n * factorial(n) * p**(n-j) * (p-1)**j
            assert S.Poly(S.expand(Q.subs(Y, j)-expected), p).is_zero
            grid_count += 1
    certificates = []
    for n in range(2, 11):
        raw = S.Poly(S.discriminant(cache[n], Y), p, domain=S.ZZ)
        content, delta = raw.primitive()
        if delta.LC() < 0:
            content, delta = -content, -delta
        assert delta.degree() == n*(n-1)
        prime = 101
        while True:
            reduced = delta.set_modulus(prime)
            if reduced.degree() == delta.degree():
                u, v, g = S.gcdex(reduced, reduced.diff())
                if g.degree() == 0:
                    inverse = pow(int(g.LC()) % prime, -1, prime)
                    u, v = u.mul_ground(inverse), v.mul_ground(inverse)
                    break
            prime = int(S.nextprime(prime))
        dcoeff = [int(c) for c in reversed(delta.all_coeffs())]
        ucoeff = [int(c) % prime for c in reversed(u.all_coeffs())]
        vcoeff = [int(c) % prime for c in reversed(v.all_coeffs())]
        assert dcoeff[-1] % prime != 0
        verify_bezout_coefficients(dcoeff, ucoeff, vcoeff, prime)
        assert S.Poly(sum(S.Integer(c)*p**i for i, c in enumerate(dcoeff)), p) == delta
        certificates.append({
            "n": n, "degree": delta.degree(), "prime": prime,
            "raw_discriminant_content": str(content),
            "coefficient_order": "increasing powers of p",
            "primitive_discriminant_integer_coefficients": [str(c) for c in dcoeff],
            "bezout_U_mod_prime": ucoeff, "bezout_V_mod_prime": vcoeff,
            "identity": "U*Delta+V*dDelta/dp = 1 modulo prime",
            "leading_coefficient_nonzero_mod_prime": True,
            "pure_integer_convolution_check": "PASS",
        })
    intersection_count = genuinely_noncoprime_count = 0
    for n in range(2, 81):
        for j in range(1, n):
            common = gcd(n, j)
            if gcd(common, 6) != 1:
                continue
            for m in range(1, 61):
                h0 = gcd(m, common)
                d, a, b = m//h0, (n-j)//h0, j//h0
                assert gcd(d, a, b) == 1
                for r in range(1, 25):
                    J_direct = gcd(m, j, r*(n-j))
                    J_transformed = gcd(m, n, r*(n-j))
                    assert J_direct == h0*gcd(d, b, r)
                    assert J_transformed == h0*gcd(d, a+b, r)
                    assert J_direct % h0 == J_transformed % h0 == 0
                    assert r*(n-j) % J_direct == j % J_direct == 0
                    assert r*(n-j) % J_transformed == n % J_transformed == 0
                    intersection_count += 2
                    if common > 1:
                        genuinely_noncoprime_count += 2
    payload = {
        "result": "PASS", "difference_equation_identities": difference_count,
        "parameter_differential_equation_identities": differential_count,
        "grid_norm_identities": grid_count,
        "intersection_index_identities": intersection_count,
        "noncoprime_grid_intersection_identities": genuinely_noncoprime_count,
        "squarefree_discriminant_certificates": certificates,
        "certificate_interpretation": (
            "Every primitive integer discriminant retains its degree modulo the certified prime. "
            "The exact Bezout identity proves its reduction squarefree, hence proves the "
            "characteristic-zero discriminant squarefree. These are finite algebraic certificates."
        ),
    }
    target = HERE / "verify_krawtchouk_mason_extension.json"
    target.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({
        "result": "PASS", "difference_equation_identities": difference_count,
        "parameter_differential_equation_identities": differential_count,
        "grid_norm_identities": grid_count,
        "intersection_index_identities": intersection_count,
        "noncoprime_grid_intersection_identities": genuinely_noncoprime_count,
        "squarefree_discriminant_table": [
            {"n": c["n"], "degree": c["degree"], "prime": c["prime"],
             "degree_U": len(c["bezout_U_mod_prime"])-1,
             "degree_V": len(c["bezout_V_mod_prime"])-1} for c in certificates],
        "certificate_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
    }, indent=2))

if __name__ == "__main__":
    main()
