"""Exact finite identities used by the perfect-cover supplement."""
from pathlib import Path
import json
import sympy as S

t=S.symbols('t')
U=t*t+13*t+49
V=t*t+5*t+1
W=t**4+14*t**3+63*t*t+70*t-7
A=U*V**3
assert S.expand(A-1728*t-W*W)==0
assert S.expand(t*S.diff(A,t)-A-7*V*V*W)==0
assert [S.discriminant(f,t) for f in (U,V,W)]==[-27,21,-2**8*3**6*7**3]
assert S.resultant(U,V,t)==448
assert all(S.gcd(f,g)==1 for f,g in [(U,V),(U,W),(V,W),(t,A)])
assert sum(e-1 for fiber in ((3,3,1,1),(2,2,2,2),(7,1)) for e in fiber)==14
# The abelianization presentation has no nontrivial residue solution.
for a in range(3):
    for b in range(2):
        for c in range(7):
            if (14*a+21*b+6*c)%42==0:
                assert a==b==c==0
result=dict(status='passed',degree=8,branch_values=[0,1,'infinity'],
    partitions=[[3,3,1,1],[2,2,2,2],[7,1]],
    inertia_orders=[3,2,7],abelianization_order=1,
    normal_closure_euler_coefficient='1/42')
Path(__file__).with_name('perfect_parameter_cover_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
