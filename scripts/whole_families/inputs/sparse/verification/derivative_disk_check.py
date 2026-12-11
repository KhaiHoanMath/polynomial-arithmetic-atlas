import json, math
from functools import reduce
from pathlib import Path
import sympy as S

def coefficients(m):
 a=[0]*m
 for d in S.divisors(m):a[m//d-1]=int(S.mobius(d))*(m//d)
 return a

def schur(a):
 steps=[]
 while len(a)>1:
  n=len(a)-1; lo=a[0]; hi=a[-1]
  steps.append({'degree':n,'constant':str(lo),'leading':str(hi),'max_bits':max(abs(z).bit_length()for z in a)})
  if abs(lo)>=abs(hi):return False,steps
  b=[hi*a[i]-lo*a[n-i] for i in range(1,n+1)]
  c=reduce(math.gcd,b)
  a=[z//c for z in b]
 return True,steps

if __name__=='__main__':
 x=S.symbols('x');out=[]
 for m in [6,30,42,70,105,210]:
  a=coefficients(m); ok,steps=schur(a)
  row={'m':m,'strict_disk':ok,'steps':len(steps),'last':steps[-1]}
  if not ok:
   f=S.Poly.from_list(a[::-1],x); fr=S.Poly.from_list(a,x)
   row['reciprocal_gcd_degree']=S.gcd(f,fr).degree()
  out.append(row)
  print(m,ok,len(steps),steps[-1]['degree'],steps[-1]['max_bits'],row.get('reciprocal_gcd_degree'),flush=True)
 Path(__file__).with_name('derivative_disk_check.json').write_text(json.dumps(out,indent=2))
