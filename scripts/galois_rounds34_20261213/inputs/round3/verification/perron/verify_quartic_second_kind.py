"""Exact diagnostics for every power of the exceptional Chebyshev quartic."""
from pathlib import Path
from itertools import permutations, product
from math import gcd
import json
import sympy as s
from flint import fmpz_poly

def fundamental(d):
    t=1 if d>0 else -1
    for p,e in s.factorint(abs(d)).items():
        if e%2:t*=int(p)
    return t if t%4==1 else 4*t

def parity(p):
    return (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))

def main():
    x=s.symbols('Y'); f=s.Poly(x**4-2*x**3-3*x*x+4*x+1,x)
    assert s.expand((x*x-x-2)**2-3-f.as_expr())==0
    assert s.discriminant(f.as_expr(),x)==144*33
    group,_=s.polys.numberfields.galois_group(f)
    assert group.order()==8
    assert [fundamental(d) for d in [3,33,11]]==[12,33,44]
    assert [abs(fundamental(d)) for d in [-2,-6,-22,-66]]==[8,24,88,264]
    assert 49>48 and 3+2*s.sqrt(2)<6
    beta=s.sqrt(-2)*(1+s.sqrt(3))/2
    other=s.sqrt(-2)*(1-s.sqrt(3))/2
    assert s.simplify(beta**2+2+s.sqrt(3))==0
    assert s.simplify(beta*other-1)==0
    irr=[]
    for eps in [1,-1]:
        for m in range(1,25):
            a=[0]*(4*m+1)
            a[0],a[m],a[2*m],a[3*m],a[4*m]=1,4*eps,-3,-2*eps,1
            fac=fmpz_poly(a).factor()[1]
            assert len(fac)==1 and fac[0][0].degree()==4*m and fac[0][1]==1
            irr.append({'epsilon':eps,'m':m,'degree':4*m})
    D8=[]
    for p in permutations(range(4)):
        b1={p[0],p[1]}
        if b1 in [{0,1},{2,3}]:D8.append((p,1 if b1=={0,1} else -1,parity(p)))
    assert len(D8)==8
    examples=[]
    for m in range(1,265):
        units=[u for u in range(1,m+1) if gcd(u,m)==1]
        b=1+sum(m%d==0 for d in [12,33,44]); assert b in [1,2,4]
        pairs=[]
        for p,eta,sgn in D8:
            for u in units:
                if m%12==0 and eta!=s.kronecker_symbol(12,u):continue
                if m%33==0 and sgn!=s.kronecker_symbol(33,u):continue
                if m%44==0 and eta*sgn!=s.kronecker_symbol(44,u):continue
                pairs.append((p,u))
        assert len(pairs)==8*int(s.totient(m))//b
        order=8*m**3*int(s.totient(m))//(b*(2 if m%8==0 else 1))
        if m<=8:
            actions=set()
            for p,u in pairs:
                for vv in product(range(m),repeat=3):
                    v=(*vv,(-sum(vv))%m)
                    if m%8==0 and (-1)**(v[0]+v[1])!=s.kronecker_symbol(-8,u):continue
                    actions.add(tuple(p[i]*m+(u*j+v[i])%m for i in range(4) for j in range(m)))
            assert len(actions)==order and {p[0] for p in actions}==set(range(4*m))
        if m in [1,2,3,4,8,12,24,33,44,132,264]:
            examples.append({'m':m,'intersection_degree':b,'order':order})
    result={'status':'passed','seed_group_order':8,'irreducibility_checks':irr,
            'arithmetic_pair_counts':264,'faithful_actions_checked':8,
            'arithmetic_examples':examples,'note':'Finite diagnostics only. The unbounded proof is in quartic_second_kind_all_powers.tex.'}
    Path(__file__).with_name('quartic_second_kind_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'passed','irreducibility_checks':len(irr),'arithmetic_pair_counts':264,'faithful_actions_checked':8,'examples':examples},indent=2))

if __name__=='__main__':main()
