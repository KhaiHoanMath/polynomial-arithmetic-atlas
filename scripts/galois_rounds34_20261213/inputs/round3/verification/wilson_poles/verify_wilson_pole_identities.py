#!/usr/bin/env python3
"""Exact checks for the uniform Wilson pole theorem; not a finite-degree proof."""
from pathlib import Path
import json
import sympy as s

Y, b, T, d, x = s.symbols('Y b T d x')

def finite_sum(n, a, c, bb, dd):
    tt = n+a+bb+c+dd-1
    return sum(s.rf(-n,r)*s.rf(tt,r)/s.factorial(r)
               *s.rf(a+bb+r,n-r)*s.rf(a+c+r,n-r)*s.rf(a+dd+r,n-r)
               *s.prod(Y+(a+i)**2 for i in range(r))
               for r in range(n+1))

shapes = [(s.Rational(-1,3),s.Rational(2,3)),
          (s.Rational(1,8),s.Rational(1,8)),
          (s.Integer(0),s.Integer(1)),
          (s.Integer(1),s.Integer(3))]
records=[]
checks=0
for n in range(1,7):
    for a,c in shapes:
        sigma=a+c
        # Work directly on each degree-loss line, avoiding large general expansions.
        for j in range(n):
            dd=-j-n-a-b-c+1
            reduced=s.Poly(s.expand(finite_sum(n,a,c,b,dd)),Y,b)
            assert reduced.degree(Y)==j
            assert reduced.degree(b)==2*n
            assert s.Poly(reduced.as_expr(),b).LC()==(-1)**n*s.rf(sigma,n)
            lc=s.Poly(reduced.as_expr(),Y).LC()
            expected=s.rf(-n,j)*s.rf(-j,j)/s.factorial(j)*s.rf(a+b+j,n-j)*s.rf(sigma+j,n-j)*s.rf(1-n-c-b,n-j)
            assert s.expand(lc-expected)==0
            b0=1-a-j
            scalar=s.simplify(expected.subs(b,b0))
            assert scalar!=0
            grid=s.prod(Y+(a+i)**2 for i in range(j))
            assert s.expand(reduced.as_expr().subs(b,b0)-scalar*grid)==0
            if j:
                assert s.discriminant(grid,Y)!=0
            checks+=6
        # The dual infinity reduction and exact d-degree.
        original=s.Poly(s.expand(finite_sum(n,a,c,b,d)),Y,d,b)
        assert original.degree(d)==n
        top=s.Poly(original.as_expr(),Y).LC()
        assert s.expand(top-(-1)**n*s.rf(n+a+b+c+d-1,n))==0
        checks+=2
        records.append({'n':n,'a':str(a),'c':str(c),'degree_loss_lines':n,
                        'dual_infinity_degree':n,'status':'passed'})
    print(f'n={n}: all four shape pairs passed',flush=True)

t,z,X,aa,cc,bb,dd=s.symbols('t z X aa cc bb dd')
Y1=((aa+cc)*bb*dd+aa*cc*(bb+dd))/(aa+bb+cc+dd)
assert s.factor((Y1+aa**2)*(Y1+cc**2)-(aa+cc)**2*(bb+aa)*(bb+cc)*(dd+aa)*(dd+cc)/(aa+bb+cc+dd)**2)==0
f=(t*t-4*t+1)/(4*t)
g=(z*z-4*z+1)/(4*z)
N=(t*t+1)*(z*z+1)+4*t*z
D=(t+z)*(t*z+1)
assert s.factor(f+s.Rational(1,2)-(t-1)**2/(4*t))==0
assert s.factor(f+s.Rational(3,2)-(t+1)**2/(4*t))==0
assert s.factor(2+f+g-D/(4*t*z))==0
level=Y1.subs({aa:s.Rational(1,2),cc:s.Rational(3,2),bb:f,dd:g})
assert s.factor(2*level+s.Rational(5,2)-N/D)==0
assert s.expand(N-2*D-(t-1)**2*(z-1)**2)==0
assert s.expand(N+2*D-(t+1)**2*(z+1)**2)==0
assert s.factor(s.discriminant(X**3-3*X-s.Rational(5,2)-2*Y,X)+108*(Y+s.Rational(1,4))*(Y+s.Rational(9,4)))==0
assert s.factor(s.discriminant(X**3-3*X-N/D,X)+27*((t*t-1)*(z*z-1)/D)**2)==0
assert s.expand(N.subs(z,-t)-(t*t-1)**2)==0
checks+=10
print('Odd-Morse counterexample: 10 exact identities passed',flush=True)

result={'status':'passed','method':'exact rational polynomial arithmetic',
        'scope':'normalization checks only; theorem is proved uniformly in the manuscript',
        'checks':checks,'records':records}
Path(__file__).with_name('wilson_pole_identity_certificates.json').write_text(json.dumps(result,indent=2)+'\n')
print(f'PASS: {checks} exact identities/degree tests',flush=True)
