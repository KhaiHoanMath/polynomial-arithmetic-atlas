"""Exact coefficient-three example and coefficient-four counterexample."""
from pathlib import Path
import json
import sympy as s
from flint import fmpz_poly

x,y=s.symbols('X Y')
H=s.Matrix([[0,1,0],[1,0,1],[0,1,0]])
v=s.Matrix([0,0,1])
f3=y**3-3*y*y-2*y+3
assert s.expand((y*s.eye(3)-H-3*v*v.T).det()-f3)==0
assert s.discriminant(f3,y)==473
assert s.polys.numberfields.galois_group(s.Poly(f3,y))[0].order()==6
assert s.polys.numberfields.galois_group(s.Poly(f3.subs(y,x*x),x))[0].order()==48
cases=[]
for eps in [1,-1]:
    for m in range(1,21):
        a=[0]*(3*m+1)
        a[0],a[m],a[2*m],a[3*m]=3*eps,-2,-3*eps,1
        fac=fmpz_poly(a).factor()[1]
        assert len(fac)==1 and fac[0][0].degree()==3*m and fac[0][1]==1
        cases.append(dict(epsilon=eps,m=m,degree=3*m))

g=x**3-x*x-4*x+3
f4=y**3-4*y*y-73*y+27
H4=s.Matrix([[0,s.sqrt(27)/2,0],[s.sqrt(27)/2,0,s.sqrt(265)/2],[0,s.sqrt(265)/2,0]])
assert s.expand((y*s.eye(3)-H4-4*v*v.T).det()-f4)==0
assert s.resultant(g,y-x**3,x)==f4
q=x**6+x**5+5*x**4+2*x**3+19*x*x+12*x+9
assert s.expand(g*q-f4.subs(y,x**3))==0
assert s.discriminant(g,x)==257
assert s.discriminant(f4,y)==257*83**2
assert s.Poly(g,x,modulus=2).is_irreducible
assert s.polys.numberfields.galois_group(s.Poly(f4,y))[0].order()==6
result=dict(status='passed',B3_exact_irreducibility_checks=cases,
            B3_seed_group_order=6,B3_m2_group_order=48,
            B3_discriminant=473,B4_seed_group_order=6,
            B4_seed_discriminant=257*83**2,
            B4_exact_cube_factorization_verified=True)
Path(__file__).with_name('rankone_boundary_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print('All checks passed: 40 coefficient-three irreducible substitutions and the exact coefficient-four counterexample.')
