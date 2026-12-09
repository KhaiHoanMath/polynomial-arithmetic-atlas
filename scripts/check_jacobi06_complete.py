#!/usr/bin/env python3
"""Exact all-degree bridge for Jacobi and Zernike endpoint parameter 6.

Python standard library only. The unbounded assertions use the accompanying
written proof; this verifies every finite certificate and symbolic identity.
"""
from fractions import Fraction
from math import comb,factorial,isqrt,prod
from pathlib import Path
import json

from check_lobatto_complete import prime,check_factorization as original_check_factorization

PARAMETER = 6
HALF = {6:250,8:310}[PARAMETER]
GROUP = {6:500,8:600}[PARAMETER]


def check_factorization(c,row):
    assert all(0<=x<row['p'] for f in row['factors'] for x in f)
    return original_check_factorization(c,row)


def coefficients(n):
    a=PARAMETER
    return [(-1)**j*comb(n,j)*comb(n+j+a,j) for j in range(n+1)]


def obstructions(n):
    if PARAMETER==6:return 3*n*n+21*n-2,n*n+7*n-26
    return n**4+18*n**3-13*n*n-846*n+24,n*n+9*n-16


def central_data(n):
    m,delta=divmod(n,2);u=abs(obstructions(n)[delta])
    if PARAMETER==6:return (n*u if delta else 3*u),prod(m+j for j in range(1,4)),u
    return (16*n*u if delta else u),prod(m+j for j in range(1,5)),u


def central_absolute_value(n):
    m=n//2;a,d,e=central_data(n)
    return Fraction(comb(2*m,m)*a,4**m*d)


def resultant_criterion(n):
    m=n//2
    if m<1:return False
    z=1;a=PARAMETER
    for p in range(2,m+a+1):
        if prime(p):
            power=p
            while power*p<=2*n+a+1:power*=p
            z*=power
    b,d,e=central_data(n)
    return (a+1)**(2*a+2)*4**n*b*b>64*(2*a+1)**(2*a+1)*m*d*d*e*e*z*z


def valuation(n,p):
    assert n>0 and prime(p)
    result=0
    while n%p==0:result+=1;n//=p
    return result


def fraction_valuation(x,p):
    return valuation(x.numerator,p)-valuation(x.denominator,p)


def disc_valuation(n,p):
    a=PARAMETER
    return -n*(n-1)*(p==2)+sum((2*h-2*n+1)*valuation(h,p)
           +(h-1)*valuation(h+a,p)+(n-h)*valuation(n+h+a,p) for h in range(1,n+1))


def square(n):
    return isqrt(n)**2==n


def squareclass_proxies(n):
    a=PARAMETER
    norm_proxy=factorial(a)*factorial(2*n+a)
    disc_proxy=factorial(n)*prod(h+a for h in range(2,n+1,2))*prod(
        n+h+a for h in range(1,n+1) if (n-h)%2)
    return norm_proxy,disc_proxy


def check_central_polynomial_identity():
    def multiply(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        while len(c)>1 and c[-1]==0:c.pop()
        return c
    us=([-2,21,3],[-26,7,1]) if PARAMETER==6 else ([24,-846,-13,18,1],[-16,9,1])
    r=PARAMETER//2
    for delta,coefficients_u in enumerate(us):
        total=[0]*(r+1)
        for j in range((PARAMETER-delta)//2+1):
            term=[1,2] if delta else [1]
            for i in range(j):term=multiply(term,[-i,1])
            for i in range(j+delta+1,r+1):term=multiply(term,[i,1])
            for i,x in enumerate(term):total[i]+=(-1)**j*comb(PARAMETER,delta+2*j)*x
        while len(total)>1 and total[-1]==0:total.pop()
        expected=[0]
        for x in reversed(coefficients_u):
            expected=multiply(expected,[delta,2]);expected[0]+=x
        if delta:
            expected=multiply(expected,[1,2])
            expected=[(-2 if PARAMETER==6 else -32)*x for x in expected]
        elif PARAMETER==6:expected=[-3*x for x in expected]
        assert total==expected,(delta,total,expected)


def check_irreducibility(data):
    counts={'linear':0,'reducible':0,'prime':0,'inequality':0};residual=[]
    a=PARAMETER
    for n in range(1,2*HALF):
        if n==1:counts['linear']+=1
        elif a==6 and n==2:counts['reducible']+=1
        elif (prime(n) and n>a and not(a==6 and n==13)) or prime(n+a):counts['prime']+=1
        elif resultant_criterion(n):counts['inequality']+=1
        else:residual.append(n)
    expected=({'linear':1,'reducible':1,'prime':139,'inequality':209} if a==6 else
              {'linear':1,'reducible':0,'prime':194,'inequality':266})
    assert counts==data['partition_counts']==expected
    assert residual==data['exceptions']==[x['n'] for x in data['irreducibility']]
    assert len(residual)==(149 if a==6 else 158)
    reductions=factors=0
    for index,record in enumerate(data['irreducibility'],1):
        n=record['n'];possible=set(range(1,n//2+1))
        for row in record['rows']:
            ds=check_factorization(coefficients(n),row);sums={0}
            for d in ds:sums|={b+d for b in sums}
            possible&=sums
            assert sorted(possible)==row['remaining']
            reductions+=1;factors+=len(ds)
        assert not possible,(a,n,possible)
        if index%25==0:print(f'Parameter {a}: verified {index}/{len(residual)} modular cases through n={n}.',flush=True)
    assert (reductions,factors)==((525,2618) if a==6 else (545,2797))
    print(f'Jacobi ({a},0) irreducibility: partition {counts}; {len(residual)} modular cases, '
          f'{reductions} reductions and {factors} factors verified.',flush=True)


def check_groups(data):
    a=PARAMETER;small=[];wild=[]
    for n in range(2,GROUP):
        if a==6 and n==2:continue
        u,v=obstructions(n)
        ps=[p for p in range(3,n-2) if prime(p) and 3*p>2*(n+a) and u*v%p]
        if ps:
            p=ps[0]
            assert disc_valuation(n,p)==p
            assert fraction_valuation(central_absolute_value(n),p)==1
            assert fraction_valuation(central_absolute_value(n-p),p)==0
            assert valuation(comb(2*n+a,n),p)==0
            N=Fraction(factorial(n+a)**2,factorial(a)*factorial(2*n+a))
            assert fraction_valuation(N,p)==0
            wild.append((n,p))
        else:small.append(n)
    assert [x['n'] for x in data['groups']]==small
    count=0
    for record in data['groups']:
        n=record['n'];ds=check_factorization(coefficients(n),record['transposition'])
        assert ds.count(2)==1 and all(d==2 or d%2 for d in ds);count+=1
        if n>=4:
            assert check_factorization(coefficients(n),record['long'])==[1,n-1];count+=1
    assert (len(small),len(wild),count)==((25,472,49) if a==6 else (31,567,60))
    print(f'Jacobi ({a},0) groups: {count} full modular witnesses and {len(wild)} good-prime degrees; '
          'central, leading, discriminant and root-product valuations verified.',flush=True)


def check_constants_and_zernike(data):
    a=PARAMETER;check_central_polynomial_identity()
    for n in range(2,2*HALF):
        central=sum((-1)**((n-k)//2)*comb(a,k)*comb(n,(n-k)//2)
                    for k in range(n%2,min(a,n)+1,2))
        assert central_absolute_value(n)==abs(Fraction(central,2**n))
    q=7 if a==6 else 11
    assert all(u%q and v%q for u,v in map(obstructions,range(q)))
    assert 2*Fraction(2072,1000)<5 and 2*Fraction(213,1000000)<Fraction(1,1000)
    assert Fraction(8,3)**7>GROUP
    if a==6:
        assert Fraction(7**14,13**13)>Fraction(1,24**2)
        assert 253<16**2 and 250<16**2
        assert 2304*250**3*16==576000000000
        assert Fraction(8,3)**28>576000000000
        assert Fraction(500,7)>Fraction(698,10)
        assert 500<23**2 and 500>22**2
        assert Fraction(500-21,3)-5*23>5*7
        assert Fraction(1,3)-Fraction(5,44)-Fraction(5,500)>0
        assert (Fraction(1,3)-Fraction(1,1000)-Fraction(1,4))*500>7
        assert 500>Fraction(8*3**5,2**5)
        assert 3+Fraction(21,500)<4 and 1+Fraction(7,500)<2
        assert 3*500**2+21*500-2>0 and 500**2+7*500-26>0
        assert 26==2*13 and prime(13)
    else:
        assert Fraction(9**18,17**17)>Fraction(1,80**2)
        assert 313<18**2 and 310<18**2
        assert 76800*310**4*18==12766754304000000
        assert Fraction(8,3)**38>12766754304000000
        assert Fraction(620,7)>Fraction(864,10)
        assert 600<25**2 and 600>24**2
        assert Fraction(600-25,3)-5*25>7*7
        assert Fraction(1,3)-Fraction(5,48)-Fraction(7,600)>0
        assert (Fraction(1,3)-Fraction(1,1000)-Fraction(1,4))*600>Fraction(25,3)
        assert 600>Fraction(4*3**7,2**7)
        assert Fraction(18,600)+Fraction(24,600**4)<1
        assert Fraction(13,600**2)+Fraction(846,600**3)<1
        assert 1+Fraction(9,600)<2 and 600**2+9*600-16>0
    k=5 if a==6 else 7
    assert Fraction(GROUP,4)>k*7 and Fraction(1,4)>Fraction(k,GROUP)
    special=[]
    for n in range(2,GROUP):
        N,D=squareclass_proxies(n)
        assert not square(N)
        if square(N*D):special.append(n)
    assert special==([4,10] if a==6 else [])
    intervals=[];nagura_start=25-(a+1)
    for n in range(3,nagura_start,2):
        ps=[p for p in range(n+a+2,2*n+a+1) if prime(p)]
        assert ps,(a,n)
        p=ps[0];ell=2*n+a+1-p
        assert 0<ell<n and ell%2==0 and 2*ell%p
        intervals.append((n,p,ell))
    assert nagura_start+a+1==25 and Fraction(6*25,5)<2*nagura_start+a+1
    if a==6:
        assert coefficients(2)==[1,-18,45]
        # P_2^(0,6)(X)=(3X-1)(15X-13)/4, and the Zernike residual
        # equals (3X^2-2)(15X^2-14). All three squareclasses below are nontrivial.
        assert [(-1)**j*comb(8,j+6)*comb(8+j,j) for j in range(3)]==[28,-72,45]
        assert (3*15,3*(-14)+(-2)*15,(-2)*(-14))==(45,-72,28)
        assert not square(6) and not square(210) and not square(6*210)
        for n,p in ((4,13),(10,19)):
            ell=2*n+7-p
            assert prime(p) and n+7<p<2*n+7 and 0<ell<n and ell%2==0
            N,D=squareclass_proxies(n)
            assert square(N*D)
    print(f'Zernike order {a}: all finite norm/discriminant square tests, {len(intervals)} small odd-degree '
          f'tame-prime intervals, exact exceptions, symbolic central identities and infinite constants verified.',flush=True)


if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/f'content/named-updates/2026-12-10-continuation/jacobi{PARAMETER:02d}-certificates.json').read_text())
    assert data['bounds']=={'last_degree':2*HALF-1,'infinite_half_degree':HALF,'infinite_group_degree':GROUP}
    check_constants_and_zernike(data)
    check_groups(data)
    check_irreducibility(data)
