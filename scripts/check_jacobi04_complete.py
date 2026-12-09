#!/usr/bin/env python3
"""Exact finite bridge for P_n^(4,0) and azimuth-four Zernike residuals.

The cubic quotient has cyclic group C3; its degree-six composition has group
C2^3 semidirect C3. All other quotient degrees have S_n. The accompanying
proof establishes all infinite ranges; this file verifies the finite inputs.
"""
from fractions import Fraction
from math import comb
from pathlib import Path
import json

from check_lobatto_complete import prime, check_factorization


def coefficients(n):
    return [(-1)**j*comb(n,j)*comb(n+j+4,j) for j in range(n+1)]


def obstruction(n):
    assert (n*n+5*n-2)%2==0
    return (n*n+5*n-2)//2


def resultant_criterion(n):
    m,delta=divmod(n,2)
    if m<1:
        return False
    z=1
    for p in range(2,m+5):
        if prime(p):
            power=p
            while power*p<=2*n+5:
                power*=p
            z*=power
    w=obstruction(n)
    a=4*n if delta else 2*w
    d=(m+1)*(m+2)
    e=1 if delta else w
    return 9765625*4**n*a*a>24794911296*m*d*d*e*e*z*z


def valuation(n,p):
    assert n>0 and prime(p)
    ans=0
    while n%p==0:
        ans+=1
        n//=p
    return ans


def disc_valuation(n,p):
    return -n*(n-1)*(p==2)+sum(
        (2*h-2*n+1)*valuation(h,p)+(h-1)*valuation(h+4,p)
        +(n-h)*valuation(n+h+4,p) for h in range(1,n+1))


def norm_valuation(n,p):
    return (2*sum(valuation(i,p) for i in range(1,n+5))
            -sum(valuation(i,p) for i in range(1,5))
            -sum(valuation(i,p) for i in range(1,2*n+5)))


def check_irreducibility(data):
    counts={'linear':0,'prime':0,'inequality':0}
    residual=[]
    for n in range(1,400):
        if n==1:
            counts['linear']+=1
        elif (prime(n) and n>=5) or prime(n+4):
            counts['prime']+=1
        elif resultant_criterion(n):
            counts['inequality']+=1
        else:
            residual.append(n)
    assert counts==data['partition_counts']=={
        'linear':1,'prime':131,'inequality':182}
    assert residual==data['exceptions']
    assert [r['n'] for r in data['irreducibility']]==residual
    assert len(residual)==85
    reductions=factors=0
    for record in data['irreducibility']:
        n=record['n']
        possible=set(range(1,n//2+1))
        for row in record['rows']:
            ds=check_factorization(coefficients(n),row)
            sums={0}
            for d in ds:
                sums|={a+d for a in sums}
            possible&=sums
            assert sorted(possible)==row['remaining']
            reductions+=1
            factors+=len(ds)
        assert not possible,(n,possible)
    print(f'Jacobi (4,0) irreducibility: 1 linear, 131 Eisenstein, '
          f'182 exact inequalities; {len(residual)} remaining degrees, '
          f'{reductions} reductions and {factors} factors verified.',flush=True)


def check_groups(data):
    small=[]
    wild=[]
    for n in range(2,171):
        ps=[p for p in range(3,n-2) if prime(p) and 3*p>2*(n+4)
            and obstruction(n)%p]
        if ps:
            p=ps[0]
            assert disc_valuation(n,p)==p
            assert norm_valuation(n,p)==0
            wild.append((n,p))
        else:
            small.append(n)
    assert [r['n'] for r in data['groups']]==small
    count=0
    for record in data['groups']:
        n=record['n']
        if n==3:
            # Discriminant of -120T^3+108T^2-24T+1.
            d,c,b,a=coefficients(3)
            disc=b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d
            assert disc==record['square_discriminant']==254016
            assert record['square_root']**2==disc
            continue
        ds=check_factorization(coefficients(n),record['transposition'])
        assert ds.count(2)==1 and all(d==2 or d%2 for d in ds)
        count+=1
        if n>=4:
            assert check_factorization(coefficients(n),record['long'])==[1,n-1]
            count+=1
    print(f'Jacobi (4,0) groups: {count} modular witnesses, '
          f'{len(wild)} explicit good wild-prime cases, and the C3 cubic verified.',flush=True)


def check_zernike_and_constants(data):
    records=data['norm_discriminant_witnesses']
    assert [r['n'] for r in records]==list(range(2,171))
    for row in records:
        n,p=row['n'],row['p']
        nv=norm_valuation(n,p)
        dv=disc_valuation(n,p)
        assert nv==row['norm_valuation'] and dv==row['discriminant_valuation']
        assert (nv-dv)%2
    sextic=[35,0,-168,0,252,0,-120]
    assert check_factorization(sextic,data['zernike_degree_six'])==[1,1,1,1,2]
    witnesses=[]
    for n in range(5,20,2):
        ps=[p for p in range(n+6,2*n+5) if prime(p)]
        assert ps,n
        p=ps[0]
        ell=2*n+5-p
        assert 0<ell<n and ell%2==0 and 2*ell%p
        witnesses.append((n,p,ell))
    # Rational endpoint m=200 of the monotone resultant comparison.
    assert Fraction(3125,19683)>Fraction(3,20)
    assert 202<15**2
    assert Fraction(8,3)**19>96000000
    assert Fraction(400,7)>Fraction(564,10)
    # Two disjoint Nagura intervals: x<p1<6x/5<p2<36x/25.
    n=171
    x=Fraction(2*(n+4),3)
    assert x>25 and Fraction(36,25)*x<=n-3
    # Product lower bound minus W(n) has positive coefficients.
    assert Fraction(8,15)*(n+4)**2-obstruction(n)==Fraction(n*n+53*n+286,30)>0
    # Odd n>=21 uses Nagura at n+5 for a proper even sign vector.
    assert 21+5>25 and Fraction(6*(21+5),5)<2*21+5
    print(f'Zernike azimuth four: {len(records)} norm/discriminant comparisons, '
          f'{len(witnesses)} odd-degree prime intervals and the degree-six '
          'single-flip witness verified; rational infinite bounds verified.',flush=True)


if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/'content/named-updates/2026-12-09-completions/jacobi04-certificates.json').read_text())
    assert data['bounds']=={'last_degree':399,'infinite_half_degree':200,
                           'infinite_group_degree':171}
    check_irreducibility(data)
    check_groups(data)
    check_zernike_and_constants(data)
