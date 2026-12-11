#!/usr/bin/env python3
"""Independent exact audit of q-Meixner cubic residual-power identities."""
import json
from pathlib import Path
import sympy as s

u, v, q, r, k, B, Y, A, Z, T = s.symbols("u v q r k B Y A Z T")
checks = []

def zero(name, expr):
    value = s.factor(s.cancel(expr))
    assert value == 0, (name, value)
    checks.append(name)

trace_num = 3*(v+2) - (u-1)*(u-v)
norm_num = (u-1)*(u+2)*(u*u+u*v+v*v-3)
zero("general_residual_discriminant",
     trace_num**2 - 4*norm_num + 3*(u-2)*(u+2)*(u+v+1)**2)
zero("third_node_quadratic_discriminant",
     s.discriminant(u*u+u*v+v*v-3, u) - 3*(4-v*v))
zero("third_node_overlap_at_1",
     (u*u+u*v+v*v-3).subs(u,1) - (v+2)*(v-1))
zero("third_node_overlap_at_minus_2",
     (u*u+u*v+v*v-3).subs(u,-2) - (v-1)**2)
zero("v2_norm_numerator", norm_num.subs(v,2) - (u-1)*(u+2)*(u+1)**2)
zero("v2_trace_numerator", trace_num.subs(v,2) - (10+3*u-u*u))

Du = u**3 - 3*u - 4*q - 2
zero("v2_parameter_denominator_discriminant",
     s.discriminant(Du,u) + 432*q*(q+1))
for point, expected in [(1,-4*(q+1)),(-2,-4*(q+1)),(-1,-4*q),(2,-4*q)]:
    zero(f"v2_parameter_denominator_at_{point}", Du.subs(u,point)-expected)

ur = (r*r+2)/(r*r-1)
zr = 3*r/(r*r-1)
zero("norm_conic_parametrization", zr*zr-(ur-1)*(ur+2))
D = (4-r*r)*(2*r*r+1)**2 - 4*q*(r*r-1)**3
zero("denominator_under_conic_parametrization",
     Du.subs(u,ur) - D/(r*r-1)**3)
F = (10+3*ur-ur*ur+2*(ur+1)*zr)/Du.subs(u,ur)
zero("second_square_function_genus_four_form",
     F - 3*r*(r+2)*(r*r-1)*(2*r-1)**2/D)
discD = 101559956668416*q*q*(q+1)**4
zero("sextic_denominator_discriminant", s.discriminant(D,r)-discD)
for point, expected in [(0,4*(q+1)),(-2,-108*q),(1,27),(-1,27)]:
    zero(f"sextic_avoids_branch_zero_{point}", D.subs(r,point)-expected)
assert s.degree(D,r) == 6
assert s.degree(r*(r+2)*(r*r-1),r) == 4
checks.append("six_poles_four_zeros_even_order_at_infinity")

b = q*(q+1)/(1-B*q)
c = q**4/((1-B*q)*(1-B*q*q))
ss = 1/q
B0 = (3*q+1)/(q*q*(1-q))
zero("quadratic_degenerate_shape_locus", (b*b-4*c).subs(B,B0))
bb = s.factor(b.subs(B,B0))
cc = s.factor(c.subs(B,B0))
a0 = bb*(ss-1)/2
quadratic = A*A-bb*(Y-1)*A+cc*(Y-1)*(Y-ss)
zero("classical_quadratic_normalization",
     quadratic.subs({Y:1+(ss-1)*Z,A:a0*T}) - a0*a0*(T*T-2*Z*T+Z*(Z-1)))

out = {
    "status":"PASS",
    "exact_symbolic_checks":len(checks),
    "checks":checks,
    "sextic_discriminant":str(discD),
    "odd_divisor_points":10,
    "second_square_cover_genus":4,
    "scope":"Independent cubic residual and low-degree q-Meixner audit; not a numerical proof substitute."
}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
