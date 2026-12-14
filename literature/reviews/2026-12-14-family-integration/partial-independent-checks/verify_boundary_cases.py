"""Independent exact boundary checks for the December 14 proof review.

These checks support, but do not replace, the all-degree written arguments.
They do not import the supplied verification scripts.
"""
import json
from math import gcd
from pathlib import Path
import sympy as s

x, y, p, t, z = s.symbols('x y p t z')
sqrt2 = s.sqrt(2)
D0 = sqrt2*z*z - 2*z + sqrt2
p0 = z / D0
y1, y2 = sqrt2*z*z/D0, sqrt2/D0
quadratic = y*y - (1+2*p)*y + 2*p*p
assert s.cancel(quadratic.subs({y:y1, p:p0}), extension=sqrt2) == 0
assert s.cancel(quadratic.subs({y:y2, p:p0}), extension=sqrt2) == 0
assert s.simplify(s.discriminant(D0, z)) == -4
assert D0.subs(z, 0) != 0

# The quadratic pullback's relation module has exactly the asserted order.
checked = 0
for d in range(1, 25):
    for b in range(1, 18):
        actual = {(u, v) for u in range(d) for v in range(d)
                  if (u-v) % d == 0 and (b*(u+v)) % d == 0}
        J = gcd(d, 2*b)
        expected = {((k*d//J) % d, (k*d//J) % d) for k in range(J)}
        assert actual == expected
        checked += 1

# Direct n=1 arithmetic factorization, with reducible constant polynomials.
factor_checks = []
for d, b, c in [(12, 8, s.Integer(4)), (6, 3, s.Integer(-1)),
                (3, 3, s.Integer(2)), (4, 6, s.Integer(4))]:
    g = gcd(d, b)
    dp, bp = d//g, b//g
    factors = s.factor_list(z**g-c, z)[1]
    lifted = [s.expand(t**(bp*s.degree(f,z))*f.subs(z, x**dp/t**bp))
              for f, multiplicity in factors for _ in range(multiplicity)]
    assert s.expand(s.prod(lifted) - (x**d-c*t**b)) == 0
    assert all(s.Poly(f, x, domain=s.QQ.frac_field(t)).is_irreducible for f in lifted)
    factor_checks.append({'d':d, 'b':b, 'c':str(c),
                          'arithmetic_factors':[str(f) for f in lifted],
                          'geometric_factor_count':g,
                          'common_geometric_group_order':dp})

# Check the exact connection used in the new Jacobi literature comparison.
def jacobi_from_sum(n, a, b, X):
    return s.expand(sum(s.prod(a+j for j in range(k+1,n+1))/s.factorial(n-k)
                        * s.prod(n+a+b+j for j in range(1,k+1))/s.factorial(k)
                        * ((X-1)/2)**k for k in range(n+1)))

for n in range(1, 9):
    J = sum(s.rf(y+1,k)*x**k/s.factorial(k) for k in range(n+1))
    assert s.expand((-1)**n*jacobi_from_sum(n, -n-1, y+1, 1-2*x)-J) == 0

result = {'quadratic_seed_parametrization':'exact',
          'quadratic_relation_modules_checked':checked,
          'degree_one_arithmetic_factorizations':factor_checks,
          'jacobi_literature_identity_degrees':[1,8]}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
