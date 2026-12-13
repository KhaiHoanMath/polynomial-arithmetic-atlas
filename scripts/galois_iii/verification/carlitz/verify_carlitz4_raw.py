#!/usr/bin/env python3
"""Independent image checks against the Atlas's existing native-power theorem."""
import itertools,json,math
from pathlib import Path
from sympy import totient
from carlitz4_group import carlitz4,carlitz4_raw,_linear_congruences_solvable

def native_old(a,b,arith):
    out=set()
    cs=[1] if not arith else [c for c in range(1,2*a+1) if math.gcd(c,2*a)==1]
    for c in cs:
      taus=[0]
      if arith and a%2==0:
        taus=[0 if c%3==1 else 1] if (2*a)%3==0 else [0,1]
      for tau in taus:
       for eps in range(2):
        for u in range(a):
         for v in range(a):
          if a%2==0 and (u+b*v-eps-tau)%2:continue
          out.add((c%a,eps,u,(-u-4*b*v)%a,((c-1)//2-2*b*v)%a))
    return len(out)

residual_checks=0
for a in range(1,61):
 for b in range(1,61):
  r=carlitz4(a,0,0,b)
  e=a//math.gcd(a,4*b)
  gg=2*a*e
  extra=a%2==0 and b*e%2==0
  if extra:gg//=2
  cd=int(totient(a))*(2 if extra and a%3 else 1)
  assert (r['geometric_order'],r['arithmetic_order'])==(gg,gg*cd),(a,b,r,gg,cd)
  residual_checks+=1
raw_checks=0
for a in range(1,17):
 for b in range(1,9):
  r=carlitz4_raw(a,0,0,b)
  gg=native_old(a,b,False);aa=native_old(a,b,True)
  assert (r['geometric_order'],r['arithmetic_order'])==(gg,aa),(a,b,r,gg,aa)
  raw_checks+=1
# The at-most-three-congruence CRT predicate is checked against brute force.
crt_checks=0
for mods in itertools.product(range(1,5),repeat=3):
 for aa in itertools.product(range(-1,3),repeat=3):
  bb=tuple((sum(mods)+i)%m for i,m in enumerate(mods))
  equations=list(zip(aa,bb,mods));nn=math.lcm(*mods)
  brute=any(all((a*v-b)%m==0 for a,b,m in equations) for v in range(nn))
  assert _linear_congruences_solvable(equations)==brute,equations
  crt_checks+=1
examples={str(x):carlitz4_raw(*x) for x in [(10,0,-6,1),(8,0,0,1),(2,0,0,1),(2,0,2,1),(-2,0,2,1)]}
result={'native_residual_order_checks':residual_checks,'native_raw_permutation_image_checks':raw_checks,
 'linear_CRT_checks':crt_checks,'all_checks_passed':True,'examples':examples}
Path(__file__).with_name('carlitz4_raw_verification.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='examples'},indent=2))
