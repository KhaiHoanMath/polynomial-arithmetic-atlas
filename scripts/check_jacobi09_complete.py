#!/usr/bin/env python3
"""Exact finite bridge for P_n^(9,0) and all azimuth-nine Zernike residuals."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json

from check_lobatto_complete import prime, check_factorization


def coefficients(n):
    return [(-1)**j*comb(n,j)*comb(n+j+9,j) for j in range(n+1)]


def obstructions(n):
    return n**4+38*n**3+167*n*n-1526*n+24, n**4+2*n**3-373*n*n-2534*n+3984


def check_central_polynomial_identity():
    """Clear the denominators in (J79.8) and compare integer coefficients."""
    def multiply(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        while len(c)>1 and c[-1]==0:c.pop()
        return c
    for delta,coefficients_u in enumerate(([24,-1526,167,38,1],[3984,-2534,-373,2,1])):
        total=[0]*(5+delta)
        for j in range(5):
            term=[1,2] if delta else [1]
            for i in range(j):term=multiply(term,[-i,1])
            for i in range(j+delta+1,5+delta):term=multiply(term,[i,1])
            for i,x in enumerate(term):total[i]+=(-1)**j*comb(9,delta+2*j)*x
        expected=[0]
        for x in reversed(coefficients_u):
            expected=multiply(expected,[delta,2]);expected[0]+=x
        if delta:expected=multiply(expected,[1,2])
        assert total==expected,(delta,total,expected)


def central_data(n):
    m,delta=divmod(n,2)
    w0,w1=obstructions(n)
    a=n*abs(w1) if delta else abs(w0)
    d=(m+1)*(m+2)*(m+3)*(m+4)*(2*(m+5) if delta else 1)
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
    for p in range(2,m+10):
        if prime(p):
            power=p
            while power*p<=2*n+10:
                power*=p
            z*=power
    a,d,e=central_data(n)
    return 10**20*4**n*a*a>64*19**19*m*d*d*e*e*z*z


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
        (2*h-2*n+1)*valuation(h,p)+(h-1)*valuation(h+9,p)
        +(n-h)*valuation(n+h+9,p) for h in range(1,n+1))


def check_irreducibility(data):
    counts={'linear':0,'prime':0,'inequality':0}
    residual=[]
    for n in range(1,660):
        if n==1:
            counts['linear']+=1
        elif (prime(n) and n>=11 and n!=83) or prime(n+9):
            counts['prime']+=1
        elif resultant_criterion(n):
            counts['inequality']+=1
        else:
            residual.append(n)
    assert counts==data['partition_counts']=={
        'linear':1,'prime':232,'inequality':273}
    assert residual==data['exceptions']
    assert [r['n'] for r in data['irreducibility']]==residual
    assert len(residual)==153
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
    print(f'Jacobi (9,0) irreducibility: 1 linear, 232 Eisenstein, '
          f'273 exact inequalities; {len(residual)} remaining degrees, '
          f'{reductions} reductions and {factors} factors verified.',flush=True)


def check_groups(data):
    small=[]
    wild=[]
    for n in range(2,512):
        w0,w1=obstructions(n)
        ps=[p for p in range(3,n-2) if prime(p) and 2*p>n+9 and w0*w1%p]
        if ps:
            p=ps[0]
            dv=disc_valuation(n,p)
            assert dv==p+max(2*n+9-3*p,0) and dv%2
            assert fraction_valuation(central_absolute_value(n),p)==1
            assert fraction_valuation(central_absolute_value(n-p),p)==0
            assert valuation(comb(2*n+9,n),p) in [0,1]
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
    print(f'Jacobi (9,0) groups: {count} modular witnesses and '
          f'{len(wild)} good wild-prime degrees, with both central valuations '
          'and the wider-interval discriminant formula verified.',flush=True)


def check_constants_and_zernike(data):
    check_central_polynomial_identity()
    # Independent nine-term central coefficient identity.
    for n in range(2,660):
        central=sum((-1)**((n-k)//2)*comb(9,k)*comb(n,(n-k)//2)
                    for k in range(n%2,min(9,n)+1,2))
        assert central_absolute_value(n)==abs(Fraction(central,2**n))
    # Neither quartic numerator has a root modulo 11.
    assert all(a%11 and b%11 for a,b in map(obstructions,range(11)))
    # The prime 83 is excluded from the direct n=p Eisenstein shortcut.
    assert 3984==16*3*83 and prime(83)
    # Energy constant c9 and the infinite irreducibility endpoint m=330.
    assert Fraction(10**20,19**19)>Fraction(1,22500)
    assert 333<19**2 and 330<19**2
    assert 864000*330**4*19==194680791360000000
    assert Fraction(8,3)**41>194680791360000000
    assert Fraction(660,7)>Fraction(927,10)
    # RR supplies nine primes in ((n+9)/2,n-3] for n>=512.
    assert 2*Fraction(2072,1000)<5
    assert Fraction(8,3)**7>512 and 512<23**2
    assert Fraction(512-15,2)-5*23-9*7>0
    assert Fraction(1,2)-Fraction(5,2*22)-Fraction(9,512)>0
    assert 2*Fraction(213,1000000)<Fraction(1,1000)
    assert (Fraction(499,1000)-Fraction(1,3))*512>Fraction(15,2)
    assert Fraction(512,3)>9*7 and Fraction(1,3)>Fraction(9,512)
    # Positivity and bounds W0<(35/32)n^4, W1<(257/256)n^4.
    assert Fraction(1526,512**3)<1
    assert Fraction(373,512**2)+Fraction(2534,512**3)<1
    assert Fraction(38,512)+Fraction(167,512**2)+Fraction(24,512**4)<Fraction(3,32)
    assert -373*512**2-2534*512+3984<0
    assert Fraction(35*257,32*256)<Fraction(512+81,512)
    # All finite sign intervals except n=3; a single-flip Frobenius covers n=3.
    assert check_factorization([220,0,-858,0,1092,0,-455],data['zernike_sextic'])==[1,1,1,1,2]
    witnesses=[]
    for n in range(2,15):
        if n==3:continue
        ps=[p for p in range(n+11,2*n+10) if prime(p)]
        assert ps,n
        p=ps[0]
        ell=2*n+10-p
        assert 0<ell<n and ell%2 and 2*ell%p
        witnesses.append((n,p,ell))
    # Nagura applies at x=n+10 from n=15.
    assert 15+10==25 and Fraction(6*(15+10),5)<2*15+10
    print(f'Zernike azimuth nine: {len(witnesses)} small tame-prime intervals '
          'and the sextic single-flip certificate; central identities, rational cutoff '
          'and nine-prime avoidance constants verified.',flush=True)


if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/'content/named-updates/2026-12-10-continuation/jacobi09-certificates.json').read_text())
    assert data['bounds']=={'last_degree':659,'infinite_half_degree':330,
                           'infinite_group_degree':512}
    check_irreducibility(data)
    check_groups(data)
    check_constants_and_zernike(data)
