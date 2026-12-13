#!/usr/bin/env python3
"""Exact all-complex-shift Meixner certificates (SymPy and python-flint)."""
import json
from pathlib import Path
import sympy as s
from flint import fmpq_mpoly_ctx
Y,p,a,B,Z=s.symbols('Y p a B Z')
OUT=Path(__file__).resolve().parent

def Q(n):
 return s.expand(sum(s.binomial(n,j)*s.prod(Y-h for h in range(j))*s.rf(a+j,n-j)*p**(n-j) for j in range(n+1)))

def positive(f):
 cs=s.Poly(f,a).all_coeffs()
 return all(c>=0 for c in cs) or all(c<=0 for c in cs)

def certificate(n):
 q=Q(n); D=s.discriminant(q,Y); rem=s.rem(D,q.subs(Y,B),p)
 ctx=fmpq_mpoly_ctx.get(['B','a'])
 normalized=[]; removed=[]; denominators=[]
 for c in s.Poly(rem,p).all_coeffs():
  num,den=s.together(c).as_numer_denom()
  assert not den.has(B)
  for f,e in s.factor_list(den)[1]:assert positive(f)
  clean=s.Integer(1); units=[]
  for f,e in s.factor_list(num)[1]:
   if f.has(B):clean*=f**e
   else:
    assert positive(f)
    units.append([str(f),e])
  normalized.append(s.expand(clean));removed.append(units);denominators.append(str(s.factor(den)))
 polys=[ctx.from_dict({ex:int(c) for ex,c in s.Poly(f,B,a).terms()}) for f in normalized]
 G=None; pairs=[]
 for j in range(1,len(polys)):
  R=polys[0].resultant(polys[j],0)
  assert not R.is_zero() and R.degrees()[0]==0
  G=R if G is None else G.gcd(R)
  pairs.append({'pair':[0,j],'resultant_degree':int(R.degrees()[1])})
 g=s.sympify(str(G).replace('^','**'),locals={'a':a})
 g=s.factor(s.Poly(g,a).monic().as_expr())
 for f,e in s.factor_list(g)[1]:assert positive(f)
 print(f'n={n}: resultant gcd = {g}',flush=True)
 return {'n':n,'discriminant_degree':int(s.degree(D,p)),'remainder_coefficients':[str(f) for f in normalized],'removed_parameter_units':removed,'denominators':denominators,'resultants':pairs,'resultant_gcd':str(g),'nonzero_for_every_a_positive':True}

def auxiliary():
 rows=[]
 for n in range(2,10):
  q=Q(n)
  assert s.expand(q-(-1)**n*q.subs({Y:-a-Y,p:1-p},simultaneous=True))==0
  assert s.expand(q.subs(Y,0)-s.rf(a,n)*p**n)==0
  assert s.expand(q.subs(Y,-a)-(-1)**n*s.rf(a,n)*(1-p)**n)==0
  lead=s.Poly(s.diff(q,Y).subs(Y,B),p).coeff_monomial(p**(n-1))
  assert s.expand(lead-n*s.rf(a+1,n-1))==0
  rows.append({'n':n,'reflection_norms_derivative_lead':True})
 low=[]
 for n in [3,4]:
  cen=s.Rational(n-1,2)-(a+n-1)*p
  C=s.Poly(s.expand(Q(n).subs(Y,Z+cen)),Z)
  v=s.factor(C.coeff_monomial(Z**(n-3)))
  assert s.expand(v-s.binomial(n,3)*(a+n-1)*p*(p-1)*(2*p-1))==0
  low.append({'n':n,'centered_odd_coefficient':str(v)})
 return {'identities':rows,'origin_low_degree':low}

if __name__=='__main__':
 data={'arithmetic':'exact rational polynomial operations only','low_degree_certificates':[certificate(n) for n in [2,3,4]],'auxiliary':auxiliary()}
 (OUT/'meixner_all_shifts_certificates.json').write_text(json.dumps(data,indent=2)+'\n')
 print('All exact assertions passed.',flush=True)
