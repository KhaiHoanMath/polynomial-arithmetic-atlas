#!/usr/bin/env python3
"""Exact finite bridge for P_n^(7,0) and all azimuth-seven Zernike residuals."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json

from check_lobatto_complete import prime, check_factorization


def coefficients(n):
    return [(-1)**j*comb(n,j)*comb(n+j+7,j) for j in range(n+1)]


def obstructions(n):
    return n**3-2*n*n-117*n+6, n**3+26*n*n+107*n-302


def check_central_polynomial_identity():
    """Clear the denominators in (J79.8) and compare integer coefficients."""
    def multiply(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        while len(c)>1 and c[-1]==0:c.pop()
        return c
    for delta,coefficients_u in enumerate(([6,-117,-2,1],[-302,107,26,1])):
        total=[0]*(4+delta)
        for j in range(4):
            term=[1,2] if delta else [1]
            for i in range(j):term=multiply(term,[-i,1])
            for i in range(j+delta+1,4+delta):term=multiply(term,[i,1])
            for i,x in enumerate(term):total[i]+=(-1)**j*comb(7,delta+2*j)*x
        expected=[0]
        for x in reversed(coefficients_u):
            expected=multiply(expected,[delta,2]);expected[0]+=x
        if delta:expected=[-x for x in multiply(expected,[1,2])]
        assert total==expected,(delta,total,expected)


def central_data(n):
    m,delta=divmod(n,2)
    w0,w1=obstructions(n)
    a=n*abs(w1) if delta else abs(w0)
    d=(m+1)*(m+2)*(m+3)*(2*(m+4) if delta else 1)
    e=abs(w1) if delta else abs(w0)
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
    for p in range(2,m+8):
        if prime(p):
            power=p
            while power*p<=2*n+8:
                power*=p
            z*=power
    a,d,e=central_data(n)
    return 8**16*4**n*a*a>64*15**15*m*d*d*e*e*z*z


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
        (2*h-2*n+1)*valuation(h,p)+(h-1)*valuation(h+7,p)
        +(n-h)*valuation(n+h+7,p) for h in range(1,n+1))


def check_irreducibility(data):
    counts={'linear':0,'prime':0,'inequality':0}
    residual=[]
    for n in range(1,540):
        if n==1:
            counts['linear']+=1
        elif (prime(n) and n>=11 and n!=151) or prime(n+7):
            counts['prime']+=1
        elif resultant_criterion(n):
            counts['inequality']+=1
        else:
            residual.append(n)
    assert counts==data['partition_counts']=={
        'linear':1,'prime':190,'inequality':213}
    assert residual==data['exceptions']
    assert [r['n'] for r in data['irreducibility']]==residual
    assert len(residual)==135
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
    print(f'Jacobi (7,0) irreducibility: 1 linear, 190 Eisenstein, '
          f'213 exact inequalities; {len(residual)} remaining degrees, '
          f'{reductions} reductions and {factors} factors verified.',flush=True)


def check_groups(data):
    small=[]
    wild=[]
    for n in range(2,300):
        w0,w1=obstructions(n)
        ps=[p for p in range(3,n-2) if prime(p) and 2*p>n+7 and w0*w1%p]
        if ps:
            p=ps[0]
            dv=disc_valuation(n,p)
            assert dv==p+max(2*n+7-3*p,0) and dv%2
            assert fraction_valuation(central_absolute_value(n),p)==1
            assert fraction_valuation(central_absolute_value(n-p),p)==0
            assert valuation(comb(2*n+7,n),p) in [0,1]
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
    print(f'Jacobi (7,0) groups: {count} modular witnesses and '
          f'{len(wild)} good wild-prime degrees, with both central valuations '
          'and the wider-interval discriminant formula verified.',flush=True)


def check_constants_and_zernike(data):
    check_central_polynomial_identity()
    # Direct seven-term central coefficient, independently of the formula.
    for n in range(2,540):
        central=sum((-1)**((n-k)//2)*comb(7,k)*comb(n,(n-k)//2)
                    for k in range(n%2,min(7,n)+1,2))
        assert central_absolute_value(n)==abs(Fraction(central,2**n))
    # Neither cubic numerator has a root modulo 11.
    assert all(a%11 and b%11 for a,b in map(obstructions,range(11)))
    # Odd-degree prime 151 is excluded from the direct Eisenstein shortcut.
    assert 302==2*151 and prime(151)
    # Energy constant c7 and the infinite irreducibility endpoint m=270.
    assert Fraction(8**16,15**15)>Fraction(1,1600)
    assert 273<17**2 and 270<17**2
    assert 38400*270**3*17==12849062400000
    assert Fraction(8,3)**31>12849062400000
    assert Fraction(540,7)>Fraction(761,10)
    # RR gives at least seven primes in ((n+7)/2,n-3] from n=300.
    assert 2*Fraction(2072,1000)<5
    assert Fraction(8,3)**6>300 and 300<18**2
    assert Fraction(300-13,2)-5*18-7*6>0
    assert Fraction(1,2)-Fraction(5,2*17)-Fraction(7,300)>0
    assert 2*Fraction(213,1000000)<Fraction(1,1000)
    assert (Fraction(499,1000)-Fraction(1,3))*300>Fraction(13,2)
    assert Fraction(300,3)>7*6 and Fraction(1,3)>Fraction(7,300)
    # For n>=300, 0<W0<n^3 and 0<W1<2n^3; hence ((n+7)/2)^7>W0*W1.
    assert obstructions(300)[0]>0
    assert 3*300**2-4*300-117>0
    assert Fraction(26,300)+Fraction(107,300**2)<1
    assert 300>256
    witnesses=[]
    for n in range(2,17):
        ps=[p for p in range(n+9,2*n+8) if prime(p)]
        assert ps,n
        p=ps[0]
        ell=2*n+8-p
        assert 0<ell<n and ell%2 and 2*ell%p
        witnesses.append((n,p,ell))
    # Nagura applies at x=n+8 from n=17.
    assert 17+8==25 and Fraction(6*(17+8),5)<2*17+8
    print(f'Zernike azimuth seven: {len(witnesses)} small tame-prime intervals; '
          'central identities, rational cutoff and seven-prime avoidance constants verified.',flush=True)


if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/'content/named-updates/2026-12-10-continuation/jacobi07-certificates.json').read_text())
    assert data['bounds']=={'last_degree':539,'infinite_half_degree':270,
                           'infinite_group_degree':300}
    check_irreducibility(data)
    check_groups(data)
    check_constants_and_zernike(data)
