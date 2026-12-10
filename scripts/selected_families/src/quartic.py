"""The n=10 exception, rational identities in Q[T]/P."""
from flint import fmpq, fmpq_poly, fmpz_poly
q = fmpq
T = fmpq_poly([0,1])
P = fmpq_poly([320,-3120,-9435,-4544,4482,3888,729])
B = fmpq_poly([q(2665,396),-q(18985,1056),-q(17935,396),
               q(861,176),q(513,22),q(2025,352)])
v=-q(16,9)-T
h=-q(5,3)-T*v
d=v-T
u=q(8,3)-T*h
w=h*d-u
assert u(-q(8,9))!=0
assert u*w-q(1,9)*d**2==P*q(1,729) or -(u*w-q(1,9)*d**2)==P*q(1,729)
assert (B**2*d**3-((u+4*d)**2-4*T*T*d*d)*(v*v*d-4*w))%P==0
f=fmpz_poly([1,-24,-15,16,9])
from math import isqrt
for a in [f.discriminant(),f(2)*f(-2)]:
    assert a==33*isqrt(a//33)**2
print('Quartic identities verified.')
