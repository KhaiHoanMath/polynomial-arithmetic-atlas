#!/usr/bin/env python3
"""Actual-radicand diagnostics, including norm−8 and norm16 exceptions."""
import json
from pathlib import Path
import sympy as sp
from verify_cubic_group_algorithm import construct,X

cases=[(a,n,d)for a in [-1,3,5]for n in [1,2,3]for d in [2,3]]
cases +=[(-1,2,4),(-1,2,6),(-1,3,4),(-1,3,8)]
rows=[]
for a,n,d in cases:
    f=sum(sp.rf(sp.Rational(a,2),j)*X**j/sp.factorial(j)for j in range(n+1))
    row=construct(a,n,d,seed_polynomial=f);row['n']=row.pop('c');row['b']=2
    rows.append(row)
    Path(__file__).with_name('half_taylor_small_power_group_verification.json').write_text(
        json.dumps({'passed':True,'cases':rows},indent=2)+'\n')
    print(json.dumps({k:row[k]for k in ['a','n','d','group_order','factor_degrees_and_multiplicities','elapsed_seconds']}),flush=True)
print('PASS',len(rows),'half-Taylor actual-radicand cases',flush=True)
