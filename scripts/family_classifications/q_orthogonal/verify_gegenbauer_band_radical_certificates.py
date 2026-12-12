"""Independent standard-library verification of all low-degree Gegenbauer witnesses."""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial,gcd,lcm
import json
from verify_half_band_radical_certificates import prime,pfactors,trim,multiply,irreducible,pgcd
H=Path(__file__).resolve().parent
def rf(a,n):
 z=Q(1)
 for k in range(n):z*=a+k
 return z
def coeff(r,n):
 m=n//2;a=Q(2*r+1,2)
 return list(reversed([(-1)**k*Q(factorial(n),4**k*factorial(k)*factorial(n-2*k))*rf(a,n-k)/rf(a,n) for k in range(m+1)]))
def val(a,q):
 a=Q(a);num,den=a.numerator,a.denominator;v=0
 while num%q==0:num//=q;v+=1
 while den%q==0:den//=q;v-=1
 return v
def hull(c,q):
 h=[]
 for j,a in enumerate(c):
  yy=val(a,q)
  while len(h)>1 and (h[-1][1]-h[-2][1])*(j-h[-1][0])>=(yy-h[-1][1])*(h[-1][0]-h[-2][0]):h.pop()
  h.append((j,yy))
 return h
J=json.loads((H/'gegenbauer_band_radical_certificates.json').read_text())
seen=set()
for z in J['quadratics']:
 r,n=z['r'],z['n'];assert (r,n) not in seen;seen.add((r,n))
 c=coeff(r,n);assert [str(a) for a in c]==z['coefficients_ascending']
 gg=0
 for row in z['mixed_newton']:
  q=row['q'];assert prime(q)
  hh=hull(c,q);assert [list(t) for t in hh]==row['hull'] and len(hh)==3
  diff=abs((hh[1][1]-hh[0][1])-(hh[2][1]-hh[1][1]));assert diff==row['difference']
  gg=gcd(gg,diff)
 assert gg==z['difference_gcd'] and gg>0 and gg&(gg-1)==0
assert seen=={(r,n) for r in range(1,14) for n in [4,5]}
seen=set();factors=0;witnesses=0
for z in J['cubics']:
 r,n=z['r'],z['n'];assert (r,n) not in seen;seen.add((r,n))
 c=coeff(r,n);assert [str(a) for a in c]==z['coefficients_ascending']
 row=z['mixed_newton'];q=row['q'];assert prime(q)
 hh=hull(c,q);assert [list(t) for t in hh]==row['hull'] and len(hh)>2
 slopes=[Q(y2-y1,x2-x1) for (x1,y1),(x2,y2) in zip(hh,hh[1:])]
 assert [str(a) for a in slopes]==row['slopes']
 diff=abs(slopes[0]-slopes[-1]);assert str(diff)==row['difference']
 assert all(p<=3 for p in pfactors(diff.numerator))
 pp=set()
 for w in z['frobenius_witnesses']:
  p,q=w['p'],w['q'];assert prime(p) and p in (2,3) and p not in pp;pp.add(p)
  assert prime(q) and q>2 and (q-1)%p==0 and all(a.denominator%q for a in c)
  cc=[a.numerator*pow(a.denominator,-1,q)%q for a in c];assert cc[0]
  D=lcm(*(g['degree'] for g in w['factors']));assert D==w['frobenius_power']
  prod=[1];symbols=[]
  for g in w['factors']:
   ff=g['factor_ascending'];dd=g['degree'];assert len(ff)-1==dd and ff[-1]==1 and ff[0] and irreducible(ff,q)
   prod=multiply(prod,ff,q)
   norm=(-1)**dd*ff[0]%q;symbol=pow(norm,(q-1)//p*(D//dd),q)
   assert norm==g['root_norm'] and symbol==g['symbol'] and pow(symbol,p,q)==1
   symbols.append(symbol);factors+=1
  assert prod==cc and len(set(symbols))>1
  deriv=trim([i*prod[i]%q for i in range(1,len(prod))]);assert pgcd(prod,deriv,q)==[1]
  witnesses+=1
 assert pp=={2,3}
assert seen=={(7,7),(8,6),(11,7),(12,6)}
R={'status':'passed','quadratic_seeds':26,'mixed_cubic_seeds':4,'prime_witnesses':witnesses,
   'factor_records':factors,'maximum_frobenius_prime':max(w['q'] for z in J['cubics'] for w in z['frobenius_witnesses']),
   'uses_factorization_or_galois_routine':False}
(H/'gegenbauer_band_radical_verification.json').write_text(json.dumps(R,indent=2)+'\n')
print(json.dumps(R,indent=2))
