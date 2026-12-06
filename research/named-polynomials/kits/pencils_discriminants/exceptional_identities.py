"""Exact checks for the exceptional signed Laguerre groups at (4,0) and (3,1)."""
from flint import fmpq_mpoly_ctx

R = fmpq_mpoly_ctx.get(["t", "u"], ordering="lex")
t, u = R.gens()
P = 2*t**3 - 18*t**2 + 45*t - 33
U = u**2 - 6
def reduce_polynomial(polynomial):
    """Reduce in Q[t,u]/(P(t),u²−6), using the monic leading directions."""
    return (polynomial % P) % U

t_prime = (9-t + u*(-9+7*t-t**2))/2
B = (3-t)/2 + u*(2-3*t/2+t**2/6)
assert reduce_polynomial(2*t_prime**3-18*t_prime**2+45*t_prime-33) == 0
assert reduce_polynomial(8*(t_prime-1)*B**2 - (8*t+4*u)) == 0
for sign in (-1,1):
    endpoint=sign*u/2
    assert reduce_polynomial(2*endpoint**3-18*endpoint**2+45*endpoint-33) != 0
# The cubic pair-sum resolvent of z^4+bz^3+cz²+dz+e, with Z=8t.
b,c,d,e=-16,72,-96,24
Z=8*t
resolvent=Z**3-c*Z**2+(b*d-4*e)*Z + 4*c*e-b*b*e-d*d
assert resolvent == 256*P
# A rational sextic identity and the square discriminant of its cubic.
z=t
f=lambda y:y**3-12*y**2+36*y-24
assert f(6*z**2)==24*(3*z**3-3*z-1)*(3*z**3-3*z+1)
assert -4*3*(-3)**3-27*3**2==81
print("Matching identity checks passed for (4,0) and (3,1).")
