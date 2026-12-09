#!/usr/bin/env python3
"""Exact finite bridge for P_n^(5,0) and all azimuth-five Zernike residuals."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json

from check_lobatto_complete import prime, check_factorization


def coefficients(n):
    return [(-1)**j*comb(n,j)*comb(n+j+5,j) for j in range(n+1)]


def obstructions(n):
    assert (n*n+11*n-2)%2==0 and (n*n+n-32)%2==0
    return (n*n+11*n-2)//2,(n*n+n-32)//2


def central_data(n):
    m,delta=divmod(n,2)
    w0,w1=obstructions(n)
    a=n*abs(w1) if delta else 2*w0
    d=(m+1)*(m+2)*((m+3) if delta else 1)
    e=abs(w1) if delta else w0
    return a,d,e


def central_absolute_value(n):
    m=n//2
    a,d,e=central_data(n)
    return Fraction(comb(2*m,m)*a,4**m*d)


def resultant_criterion(n):
    m=n//2
    if m<1:
        return False
    z=1
    for p in range(2,m+6):
        if prime(p):
            power=p
            while power*p<=2*n+6:
                power*=p
            z*=power
    a,d,e=central_data(n)
    return 6**12*4**n*a*a>64*11**11*m*d*d*e*e*z*z


def valuation(n,p):
    assert n>0 and prime(p)
    result=0
    while n%p==0:
        result+=1
        n//=p
    return result


def fraction_valuation(x,p):
    return valuation(x.numerator,p)-valuation(x.denominator,p)


def disc_valuation(n,p):
    return -n*(n-1)*(p==2)+sum(
        (2*h-2*n+1)*valuation(h,p)+(h-1)*valuation(h+5,p)
        +(n-h)*valuation(n+h+5,p) for h in range(1,n+1))


def check_irreducibility(data):
    counts={'linear':0,'prime':0,'inequality':0}
    residual=[]
    for n in range(1,420):
        if n==1:
            counts['linear']+=1
        elif (prime(n) and n>=7) or prime(n+5):
            counts['prime']+=1
        elif resultant_criterion(n):
            counts['inequality']+=1
        else:
            residual.append(n)
    assert counts==data['partition_counts']=={
        'linear':1,'prime':157,'inequality':166}
    assert residual==data['exceptions']
    assert [r['n'] for r in data['irreducibility']]==residual
    assert len(residual)==95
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
    print(f'Jacobi (5,0) irreducibility: 1 linear, 157 Eisenstein, '
          f'166 exact inequalities; {len(residual)} remaining degrees, '
          f'{reductions} reductions and {factors} factors verified.',flush=True)


def check_groups(data):
    small=[]
    wild=[]
    for n in range(2,256):
        w0,w1=obstructions(n)
        ps=[p for p in range(3,n-2) if prime(p) and 2*p>n+5 and w0*w1%p]
        if ps:
            p=ps[0]
            dv=disc_valuation(n,p)
            assert dv==p+max(2*n+5-3*p,0) and dv%2
            assert fraction_valuation(central_absolute_value(n),p)==1
            assert fraction_valuation(central_absolute_value(n-p),p)==0
            assert valuation(comb(2*n+5,n),p) in [0,1]
            wild.append((n,p))
        else:
            small.append(n)
    assert [r['n'] for r in data['groups']]==small
    count=0
    for record in data['groups']:
        n=record['n']
        ds=check_factorization(coefficients(n),record['transposition'])
        assert ds.count(2)==1 and all(d==2 or d%2 for d in ds)
        count+=1
        if n>=4:
            assert check_factorization(coefficients(n),record['long'])==[1,n-1]
            count+=1
    print(f'Jacobi (5,0) groups: {count} modular witnesses and '
          f'{len(wild)} good wild-prime degrees, with both central valuations '
          'and the wider-interval discriminant formula verified.',flush=True)


def check_constants_and_zernike(data):
    assert check_factorization([21,0,-56,0,36],data['zernike_quartic'])==[1,1,2]
    witnesses=[]
    for n in range(3,19):
        ps=[p for p in range(n+7,2*n+6) if prime(p)]
        assert ps,n
        p=ps[0]
        ell=2*n+6-p
        assert 0<ell<n and ell%2 and 2*ell%p
        witnesses.append((n,p,ell))
    # Central numerator W1 has discriminant 129, hence no integer zero.
    assert 11**2<129<12**2
    # Energy constant and the m=210 rational endpoint.
    assert Fraction(6**12,11**11)>Fraction(1,144)
    assert 212<15**2
    assert Fraction(8,3)**21>762048000
    assert Fraction(420,7)>Fraction(595,10)
    # RR square-root error, logarithm endpoint and monotonicity derivative.
    assert 2*Fraction(2072,1000)<5
    assert Fraction(8,3)**6>256
    assert Fraction(256-11,2)-5*16-5*6==Fraction(25,2)>0
    assert Fraction(1,2)-Fraction(5,2*16)-Fraction(5,256)==Fraction(83,256)>0
    # RR relative error at common upper endpoint b=n-3; n>=256 suffices.
    assert 2*Fraction(213,1000000)<Fraction(1,1000)
    assert (Fraction(499,1000)-Fraction(1,3))*256>Fraction(11,2)
    assert Fraction(256,3)>5*6 and Fraction(1,3)>Fraction(5,256)
    # Coefficient identity: (n+5)^5-8(n^2+11n-2)(n^2+n-32).
    product=[0]*5
    for i,a in enumerate([-2,11,1]):
        for j,b in enumerate([-32,1,1]):
            product[i+j]+=a*b
    expanded=[comb(5,j)*5**(5-j)-(8*product[j] if j<5 else 0) for j in range(6)]
    assert expanded==[2613,5957,1434,154,17,1]
    assert all(c>0 for c in expanded)
    # Nagura covers the sign interval from n=19, at x=25.
    assert 19+6==25 and Fraction(6*(19+6),5)<2*19+6
    print(f'Zernike azimuth five: {len(witnesses)} small tame-prime intervals '
          'and the quartic single-flip factorization verified; rational cutoff '
          'and five-prime avoidance constants verified.',flush=True)


if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/'content/named-updates/2026-12-09-completions/jacobi05-certificates.json').read_text())
    assert data['bounds']=={'last_degree':419,'infinite_half_degree':210,
                           'infinite_group_degree':256}
    check_irreducibility(data)
    check_groups(data)
    check_constants_and_zernike(data)
