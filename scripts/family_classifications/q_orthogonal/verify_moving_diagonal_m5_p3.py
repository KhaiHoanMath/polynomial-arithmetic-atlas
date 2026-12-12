"""Exact standard-library replay of the sole odd-prime diagonal exception."""
from pathlib import Path
from fractions import Fraction as Q
import json
from verify_half_band_radical_certificates import multiply
H=Path(__file__).resolve().parent
J=json.loads((H/'moving_diagonal_m5_p3_certificate.json').read_text())
assert (J['m'],J['p'],J['q'],J['D'])==(5,3,13,1)
c=[Q(1)]
for k in range(11):c.append(c[-1]*Q(-11+2*k,2*(k+1)))
c=[v/c[-1] for v in c]
r=[Q(0)]*11;r[-1]=c[-1]
for k in range(10,0,-1):r[k-1]=c[k]+2*r[k]
assert c[0]==-2*r[0] and list(map(str,r))==J['monic_coefficients']
rr=[v.numerator*pow(v.denominator,-1,13)%13 for v in r]
product=[1];roots=[];phases=[]
for k,row in enumerate(J['factors'],1):
 assert row['factor']==[k,1] and row['degree']==1
 product=multiply(product,[k,1],13)
 x=-k%13;roots.append(x);phase=pow(x,4,13);phases.append(phase)
 assert row['phase']==phase
assert product==rr and len(set(roots))==10
blocks=[];anti=False
for i,row in enumerate(J['factors']):
 j=row['partner_index']
 assert 0<=j<10 and J['factors'][j]['partner_index']==i
 assert roots[j]==roots[i]*pow(roots[i]-1,-1,13)%13
 assert row['partner']==J['factors'][j]['factor']
 anti |= phases[i]!=phases[j]
 blocks.append(phases[i]*phases[j]%13)
assert blocks==J['block_phases'] and anti and len(set(blocks))>1
R={'status':'passed','m':5,'prime_exponent':3,'good_prime':13,
   'simple_linear_factors':10,'unequal_phases_in_a_pair':True,
   'nonconstant_pair_product_phases':True,
   'uses_factorization_or_galois_routine':False}
(H/'moving_diagonal_m5_p3_verification.json').write_text(json.dumps(R,indent=2)+'\n')
print(json.dumps(R,indent=2))
