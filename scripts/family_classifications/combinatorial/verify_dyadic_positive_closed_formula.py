#!/usr/bin/env python3
"""Compare the closed positive-level group with the independent relation method."""
import itertools,json,math
from pathlib import Path
import sympy as sp
from verify_dyadic_group_algorithm import construct,sfpart


def fundamental(a):
    s=sfpart(a)
    return s if s%4==1 else 4*s

def closed(c,d):
    D=1+4*c
    assert c>0 and math.isqrt(D)**2!=D
    if c==1:g,e,A=d,1,1
    else:
        height=math.gcd(*(int(v)for v in sp.factorint(c).values()))
        g=math.gcd(d,height);e=d//g
        A=math.prod(int(p)**(int(v)//g)for p,v in sp.factorint(c).items())
    D0=fundamental(D);M=2*d
    DA=fundamental(A) if e%2==0 else None
    eps=2 if e%2==0 and M%DA==0 else 1
    J=2 if d%D0==0 else 1
    kap=2 if e%2==0 and (eps==1 or (-1)**(e//2)==sp.kronecker_symbol(DA,1+d)) else 1
    perms=set()
    for u in range(M):
        if math.gcd(u,M)!=1:continue
        for t in range(e):
            if eps==2 and (-1)**t!=sp.kronecker_symbol(DA,u):continue
            for delta in [0,1]:
                if J==2 and (-1)**delta!=sp.kronecker_symbol(D0,u):continue
                for s0 in range(d):
                    s1=(g*t+(u-1)//2-s0)%d
                    perms.add(tuple(((i+delta)%2)*d+(u*j+[s0,s1][i])%d for i in range(2)for j in range(d)))
    order=2*d*e*int(sp.totient(M))//(eps*J*kap)
    assert len(perms)==order
    return perms,dict(c=c,d=d,g=g,e=e,A=A,D0=D0,DA=DA,epsilon=eps,J=J,kappa=kap,group_order=order)

def relation_perms(row):
    d=row['d'];vs=row['lattice_basis'];out=set()
    for rec in row['arithmetic_cosets']:
        u,delta=rec['u'],rec['swap'];qs=rec['congruences']
        for phases in itertools.product(range(d),repeat=2):
            if any((sum(x*y for x,y in zip(v,phases))-q)%d for v,q in zip(vs,qs)):continue
            out.add(tuple(((i+delta)%2)*d+(u*j+phases[i])%d for i in range(2)for j in range(d)))
    assert len(out)==row['group_order']
    return out

def compare(row):
    d=row['d'];a,record=closed(row['c'],d);b=relation_perms(row)
    assert len(a)==len(b)
    assert all(v[0]==v[1]for v in row['relations'])
    found=None
    for t in itertools.product(range(d),repeat=2):
        h=tuple(i*d+(j+t[i])%d for i in range(2)for j in range(d))
        hi=tuple(i*d+(j-t[i])%d for i in range(2)for j in range(d))
        conj={tuple(h[p[hi[j]]] for j in range(2*d))for p in a}
        if conj==b:found=t;break
    assert found is not None,(row['c'],d)
    record['phase_relabeling']=found
    return record

base=json.loads(Path(__file__).with_name('dyadic_group_verification.json').read_text())['cases']
expected = {(c,d) for c in (-16,-7,-4,-2,-1,1,2,3,6) for d in range(1,7)}
expected.update([(-7,7),(-7,21),(-16,8),(1,10),(2,8),(6,8)])
assert len(base) == len(expected) and {(r['c'],r['d']) for r in base} == expected, (
    'Run verify_dyadic_group_algorithm.py without --quick first.')
rows=[r for r in base if r['c']>0 and math.isqrt(1+4*r['c'])**2!=1+4*r['c']]
for c,d in [(4,4),(8,4),(9,6),(16,8),(25,8)]:rows.append(construct(c,d))
records=[compare(r)for r in rows]
assert len(records) == 18
Path(__file__).with_name('dyadic_positive_closed_verification.json').write_text(json.dumps({'passed':True,'cases':records},indent=2)+'\n')
print('PASS',len(records),'cases: exact permutation groups conjugate by explicit phase relabelings.')
for r in records[-5:]:print(json.dumps(r))
