#!/usr/bin/env python3
"""Independent reconstruction/verification of the supplied exact certificates."""
from pathlib import Path
import json
import sympy as s
a,p,Y,u=s.symbols('a p Y u')
OUT=Path(__file__).resolve().parent
SRC=OUT.parent/'complex_meixner'
rows=[]
for n in (4,5):
 data=json.loads((SRC/f'degree_{n}_certificate.json').read_text())
 Q=s.expand(sum(s.binomial(n,j)*s.ff(Y,j)*s.rf(a+j,n-j)*p**(n-j) for j in range(n+1)))
 du=sum(s.sympify(c,locals={'a':a})*u**j for j,c in enumerate(data['discriminant_u_coefficients_ascending']))
 assert s.expand(s.discriminant(Q,Y)-du.subs(u,p*(p-1)))==0
 poly=lambda key:s.Poly.from_list([s.Integer(c) for c in data[key]],a).as_expr()
 P=poly('primitive_P_coefficients_descending');R=poly('primitive_R_coefficients_descending')
 A=poly('bezout_A_coefficients_descending');B=poly('bezout_B_coefficients_descending');M=s.Integer(data['bezout_nonzero_integer'])
 assert M!=0 and s.expand(A*P+B*R-M)==0
 chain=s.subresultants(du,s.diff(du,u),u)
 S1=next(f for f in chain if s.degree(f,u)==1)
 content=s.sympify(data['subresultant_one_content'],locals={'a':a})
 assert s.expand(S1-content*(P*u+R))==0
 expected={4:(a+1)**2*(a+2)**6*(a+3)**17,5:a*(a+1)**3*(a+2)**8*(a+3)**20*(a+4)**39}[n]
 assert s.cancel(content/expected).is_Integer and s.cancel(content/expected)!=0
 rows.append({'n':n,'full_discriminant_identity':True,'subresultant_identity':True,'integer_Bezout_identity':True,'content_support_in_inadmissible_shapes':True})
result={'status':'PASS','checks':rows}
(OUT/'audit_meixner_certificates.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
