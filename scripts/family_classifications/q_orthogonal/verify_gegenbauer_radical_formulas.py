"""Exact finite coefficient diagnostics for the complete Gegenbauer chapter."""
import os
os.environ['SYMPY_GROUND_TYPES']='python'
import sympy as s
import json
from pathlib import Path

X,Y=s.symbols('X Y')
records=[]
for r in [2,3]:
    for n in range(2,18):
        m=n//2; eps=n%2; lam=s.Rational(2*r+1,2)
        C=s.Poly(s.gegenbauer(n,lam,X)/X**eps,X)
        F=s.Poly.from_dict({(k//2,):v for (k,),v in C.terms()},Y).monic()
        norm=s.factorial(n)/(4**m*s.factorial(m)*s.rf(lam+m+eps,m))
        B=s.binomial(2*m+r+eps-s.Rational(1,2),m)
        disc=B**(-2*m+2)
        for j in range(1,m+1):
            disc*=s.Rational(j)**(j-2*m+2)*(j+r)**(j-1)
            disc*=(j+eps-s.Rational(1,2))**(j-1)
            disc*=(m+j+r+eps-s.Rational(1,2))**(m-j)
        assert s.cancel(norm-(-1)**m*F.TC())==0
        assert s.cancel(disc-F.discriminant())==0
        records.append({'r':r,'n':n,'norm':str(norm),'discriminant':str(s.factor(disc))})
values11=[(a**3+a*a-2*a-5)%11 for a in range(11)]
assert all(values11)
out=Path(__file__).with_name('gegenbauer_radical_diagnostics.json')
out.write_text(json.dumps({'status':'passed','coefficient_norm_discriminant_checks':records,
                          'conductor91_mod11_values':values11},indent=2)+'\n')
print('PASS: 32 exact folded norm/discriminant identities, cubic prime11 irreducibility')
