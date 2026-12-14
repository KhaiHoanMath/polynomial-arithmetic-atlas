#!/usr/bin/env python3
"""Reproduce every finite case of the effective unit-shift supplement."""
import hashlib,json,pathlib
import sympy as S
from compute_unit_shift import compute
HERE=pathlib.Path(__file__).resolve().parent
cases=[(2,1,1,2),(3,2,2,4),(3,3,3,12),(5,4,4,8),
       (9,4,2,8),(2,3,1,4),(4,4,2,8),(243,5,1,8)]
rows=[]
for N,d,e,Kdegree in cases:
    r=compute(N,d)
    assert r['e']==e and r['constant_degree']==Kdegree
    rows.append(r)
b=11*S.sqrt(-2);lam=(1-2*S.sqrt(-2))/3
assert S.simplify(S.expand(lam**5-(b-1)/(b+1)))==0
assert all(a['nu']==0 for a in rows[-1]['constant_automorphisms'])
out={'status':'pass','cases':rows,'N243_fifth_power_identity':True}
for name in ['krawtchouk_unit_shift_effective.tex','compute_unit_shift.py',pathlib.Path(__file__).name]:
    out[name+'_sha256']=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
(HERE/'verify_unit_shift_effective.json').write_text(json.dumps(out,indent=2))
print('PASS:',len(rows),'factorizations, constant actions, permutation groups, and the exact N243 identity')
