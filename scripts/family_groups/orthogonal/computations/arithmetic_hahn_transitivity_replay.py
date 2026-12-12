"""Replay every finite Hahn transitivity input, Python standard library only."""
from __future__ import annotations
from math import comb,prod,gcd
from fractions import Fraction as Q
from pathlib import Path
import json,time,gzip
from arithmetic_polynomial_exact import prime,mul,irreducible,self_check
from arithmetic_hahn_replay import central

ROOT=Path(__file__).resolve().parents[1]
PRIMES=[p for p in range(2,1035) if prime(p)]

def verify_criterion(row):
    a,n=row['a'],row['n'];m,delta=divmod(n,2);s=(a-delta)//2
    u=central(a,delta,n)
    assert u and row['U']==u
    den=prod(n+delta+2*v for v in range(1,s+1))
    ratio=Q(comb(n,m)*u,comb(2*m,m)*den*2**delta)
    A,D=abs(ratio.numerator),ratio.denominator
    assert A==row['A'] and D==row['D']
    S=2*n+a+1;M=m+a;Z=1;residual=abs(u)
    for p in PRIMES:
        if p>M:break
        while residual%p==0:residual//=p
        power=p
        while power<=S:Z*=p;power*=p
    assert Z==row['Z']
    W=row['W'];assert isinstance(W,int) and W>=1
    # Certify rad(residual)|W without any integer factorization oracle.
    while residual>1:
        common=gcd(residual,W);assert common>1
        residual//=common
    lhs=(a+1)**(2*a+2)*4**n*A*A
    rhs=64*(2*a+1)**(2*a+1)*m*D*D*Z*Z*W*W
    assert lhs>rhs

def main():
    start=time.monotonic();self_check()
    data=json.load(gzip.open(ROOT/'computations/arithmetic_hahn_transitivity_certificates.json.gz', 'rt', encoding='utf-8'))
    assert data['cutoff']==1024 and data['shapes']==list(range(1,10))
    seen=set();factorizations=0;factors_count=0
    for row in data['criteria']:
        key=row['a'],row['n'];assert key not in seen;seen.add(key)
        verify_criterion(row)
    print('All',len(seen),'exact resultant inequalities verified.',flush=True)
    for index,row in enumerate(data['modular']):
        a,n=row['a'],row['n'];key=a,n
        assert key not in seen;seen.add(key)
        coeff=[comb(n+a,n-j)*comb(n+j+a,j) for j in range(n+1)]
        possible=(1<<(n//2+1))-2
        for w in row['witnesses']:
            p=w['p'];assert prime(p) and p>2*n+a
            inv=pow(coeff[-1],-1,p)
            f=[v*inv%p for v in coeff]
            assert f==w['monic']
            factors=w['factors'];assert len({tuple(g) for g in factors})==len(factors)
            product=[1];degrees=[];mask=1
            for g in factors:
                assert all(isinstance(v,int) and 0<=v<p for v in g)
                assert irreducible(g,p)
                product=mul(product,g,p)
                d=len(g)-1;degrees.append(d);mask|=mask<<d
            assert product==f and sorted(degrees)==w['degrees']
            possible&=mask;factorizations+=1;factors_count+=len(factors)
        assert possible==0
        if index%50==49:
            print('Modular pairs',index+1,'of',len(data['modular']),
                  'elapsed',round(time.monotonic()-start,1),flush=True)
    assert data['direct_hahn_quadratic']=={'a':6,'n':2}
    assert (6,2) not in seen;seen.add((6,2))
    assert 128**2-4*16*81==11200
    assert seen=={(a,n) for a in range(1,10) for n in range(2,1024)}
    # Rational checks in the uniform irreducibility tail at m=512.
    assert all(150**2*(a+1)**(2*a+2)>(2*a+1)**(2*a+1) for a in range(1,10))
    assert 23**2>515
    assert 13824000*512**4*23*3**46<8**46
    assert Q(512*2,7)>Q(55*11,10)+46
    import math
    assert sum(Q(11,10)**j/math.factorial(j) for j in range(8))>3
    report=dict(status='passed',covered_pairs=len(seen),
        criterion_pairs=len(data['criteria']),modular_pairs=len(data['modular']),
        direct_hahn_quadratics=1,modular_factorizations=factorizations,
        irreducible_factors=factors_count,
        maximum_modular_degree=max(r['n'] for r in data['modular']),
        elapsed_seconds=round(time.monotonic()-start,2),dependencies='Python standard library only')
    (ROOT/'computations/arithmetic_hahn_transitivity_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)

if __name__=='__main__':main()
