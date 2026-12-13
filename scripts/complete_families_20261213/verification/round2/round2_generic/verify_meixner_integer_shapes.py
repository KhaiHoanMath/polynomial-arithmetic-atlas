#!/usr/bin/env python3
import json
from pathlib import Path
import sympy as s
Y,p,Z=s.symbols('Y p Z')
out=Path(__file__).resolve().parent

def Q(n,a):
 return s.expand(sum(s.binomial(n,j)*s.prod(Y-h for h in range(j))*s.rf(a+j,n-j)*p**(n-j) for j in range(n+1)))

certs=[]
for n,ell in [(6,2),(6,3),(10,2)]:
 a=5;m=n//ell
 q=s.Poly(Q(n,a).subs(Y,Z+s.Rational(n-1,2)-(a+n-1)*p).expand(),Z)
 root=Z**m
 for j in range(1,m+1):
  root+=s.Poly(q.as_expr()-root**ell,Z).coeff_monomial(Z**(n-j))/ell*Z**(m-j)
 coeffs=[s.Poly(c,p).primitive()[1].as_expr() for c in s.Poly(s.expand(q.as_expr()-root**ell),Z).all_coeffs() if c]
 f,g=coeffs[:2]
 u,v,h=s.gcdex(f,g,p)
 assert h==1 and s.expand(u*f+v*g)==1
 certs.append({'a':a,'n':n,'power':ell,'forced_monic_root':str(root),'first_obstruction':str(f),'second_obstruction':str(g),'bezout_first':str(u),'bezout_second':str(v),'bezout_identity':'U*F+V*G=1'})
 print(f'a={a}, n={n}, power={ell}: exact Bezout certificate verified',flush=True)

exceptions=[]
for a in range(1,7):
 for n in range(5,2001):
  if s.gcd(n,6)==1:continue
  if not any((a+n-1)%ell for ell in s.primerange(n//2+1,n)):
   exceptions.append((a,n))
assert exceptions==[(5,6),(5,10)]
print('Prime-selection sanity check through degree 2000: exactly the two proved finite exceptions',flush=True)

reductions=0
for ell in [2,3,5,7]:
 for h in range(1,ell):
  n=ell+h
  for a in range(1,7):
   f=Q(n,a)-(Y**ell-Y)*Q(h,a)
   assert s.Poly(f,Y,p,modulus=ell).is_zero
   leading=s.expand(sum(s.binomial(n,j)*s.rf(a+j,n-j)*Y**j for j in range(n+1)))
   tail=s.expand(sum(s.binomial(h,j)*s.rf(a+j,h-j)*Y**j for j in range(h+1)))
   assert s.Poly(leading-Y**ell*tail,Y,modulus=ell).is_zero
   reductions+=2
print(f'{reductions} exact reduction-identity checks passed',flush=True)
(out/'meixner_integer_shapes_certificates.json').write_text(json.dumps({'finite_power_certificates':certs,'prime_sanity_bound':2000,'exception_pairs':exceptions,'reduction_checks':reductions},indent=2)+'\n')
print('All integer-shape verification assertions passed.',flush=True)
