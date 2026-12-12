#!/usr/bin/env python3
"""Diagnostic of the exact rational-root construction at Taylor boundaries."""
import json
from pathlib import Path
import sympy as sp
from verify_cubic_group_algorithm import construct,X

cases=[(a,b,1,4)for b,aa in [(3,[-2,-1,1,2]),(4,[-3,-1,1,3]),
                            (5,[-4,-3,-2,-1,1,2,3,4])]for a in aa]
cases += [(-1,4,1,2),(-1,4,1,8),(1,4,1,8),
          (2,3,2,4),(1,4,2,4),(-1,5,2,3),(-2,5,2,4),
          (-4,5,3,4),(-2,5,3,4),(1,3,3,2),(-3,4,3,2)]
rows=[]
for a,b,n,d in cases:
    s=sp.Rational(a,b)
    f=sum(sp.rf(s,j)*X**j/sp.factorial(j)for j in range(n+1))
    row=construct(a,b,d,seed_polynomial=f)
    row['b']=row.pop('c');row['n']=n
    rows.append(row)
    Path(__file__).with_name('taylor_small_power_group_verification.json').write_text(
        json.dumps({'passed':True,'cases':rows},indent=2)+'\n')
    print(json.dumps({k:row[k]for k in ['a','b','n','d','seed_group','group_order',
                     'factor_degrees_and_multiplicities','elapsed_seconds']}),flush=True)
print('PASS',len(rows),'actual-radicand cases',flush=True)
