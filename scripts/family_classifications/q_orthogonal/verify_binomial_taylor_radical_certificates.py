"""Independent exact replay of all976 Taylor radical packets and26 exceptions."""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd,lcm
import json
from verify_half_band_radical_certificates import prime,pfactors,trim,multiply,irreducible,pgcd
H=Path(__file__).resolve().parent
SHAPES={(a,b) for b in (3,4,5) for a in range(1-b,b) if a and gcd(a,b)==1}
def coeff(a,b,n):
 c=[Q(1)]
 for k in range(n):c.append(c[-1]*Q(a+b*k,b*(k+1)))
 return [x/c[-1] for x in c]
def val(x,q):
 assert x
 v=0
 while x%q==0:x//=q;v+=1
 return v
J=json.loads((H/'binomial_taylor_radical_certificates.json').read_text())
assert not J['mixed'] and not J['unresolved']
seen={};packet_count=0
for z in J['packets']:
 a,b,n=z['a'],z['b'],z['n']
 assert (a,b) in SHAPES and 4<=n<=64 and (a,b,n) not in seen
 gg=0;places=set()
 for t in z['packets']:
  q,j,k=t['q'],t['j'],t['packet_value']
  assert prime(q) and q>n and 0<j<n and val(a+b*j,q)==1 and q not in places
  places.add(q);assert k==j//gcd(j,n)==lcm(j,n-j)//(n-j)
  gg=gcd(gg,k);packet_count+=1
 assert gg==z['packet_gcd'] and gg>0
 seen[a,b,n]=set(pfactors(gg))
assert set(seen)=={(a,b,n) for a,b in SHAPES for n in range(4,65)}
needed={(a,b,n,p) for (a,b,n),pp in seen.items() for p in pp}
assert needed==set(map(tuple,J['frobenius_needed'])) and len(needed)==26
checked=set();factor_count=0
for z in J['frobenius_certificates']:
 a,b,n,p,q=z['a'],z['b'],z['n'],z['p'],z['q']
 key=a,b,n,p;assert key in needed and key not in checked;checked.add(key)
 assert prime(p) and prime(q) and q>2 and (q-1)%p==0
 c=coeff(a,b,n);assert all(x.denominator%q for x in c)
 cc=[x.numerator*pow(x.denominator,-1,q)%q for x in c];assert cc[0]
 D=lcm(*(r['degree'] for r in z['factors']));assert D==z['frobenius_power']
 prod=[1];symbols=[]
 for row in z['factors']:
  f=row['factor_ascending'];dd=row['degree'];assert len(f)-1==dd and f[-1]==1 and f[0] and irreducible(f,q)
  prod=multiply(prod,f,q);norm=(-1)**dd*f[0]%q
  assert norm==row['root_norm']
  sym=pow(norm,(q-1)//p*(D//dd),q);assert sym==row['symbol'] and pow(sym,p,q)==1
  symbols.append(sym);factor_count+=1
 assert prod==cc and len(set(symbols))>1
 deriv=trim([i*prod[i]%q for i in range(1,len(prod))]);assert pgcd(prod,deriv,q)==[1]
assert checked==needed
R={'status':'passed','shapes':len(SHAPES),'degrees':'4..64','seed_pairs':len(seen),
   'proper_tame_packets':packet_count,'all_prime_packet_pairs':sum(not pp for pp in seen.values()),
   'prime_frobenius_witnesses':len(checked),'factor_records':factor_count,
   'maximum_frobenius_prime':max(z['q'] for z in J['frobenius_certificates']),
   'uses_factorization_or_galois_routine':False}
(H/'binomial_taylor_radical_verification.json').write_text(json.dumps(R,indent=2)+'\n')
print(json.dumps(R,indent=2))
