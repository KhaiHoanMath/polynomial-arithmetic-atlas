#!/usr/bin/env python3
"""Exact diagnostics using actual rational Laguerre roots, without scaling X."""
import json
from pathlib import Path
import sympy as sp
from verify_cubic_group_algorithm import construct,X

cases=([(1,-2,d)for d in [1,2,4,8]]+[(1,-1,8),(1,45,4)]+
      [(2,-2,d)for d in [1,2,3,4]]+[(2,11,2),(2,-18,3)]+
      [(3,10,d)for d in [1,2,3,4]]+[(3,-2,2),(3,-1,3),(3,45,2)])
rows=[]
for n,u,d in cases:
    p=(-1)**n*sp.factorial(n)*sp.assoc_laguerre(n,u+sp.Rational(1,2),X)
    row=construct(n,u,d,seed_polynomial=p)
    row['n']=row.pop('a');row['u']=row.pop('c')
    rows.append(row)
    Path(__file__).with_name('laguerre_small_power_group_verification.json').write_text(json.dumps({'passed':True,'cases':rows},indent=2)+'\n')
    print(json.dumps({k:row[k]for k in ['n','u','d','group_order','factor_degrees_and_multiplicities','elapsed_seconds']}),flush=True)
print('PASS',len(rows),'actual-radicand cases',flush=True)
