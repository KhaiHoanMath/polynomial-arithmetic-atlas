#!/usr/bin/env python3
"""Verify the exact heptagon reciprocal-circumradius S38 certificate.

FLINT reconstructs the integer elimination polynomial from the side lengths.
The modular certificate is then checked with elementary Python polynomial
arithmetic and Rabin's criterion; no factorization routine is used in replay.
This finite example is independent validation, not the proof of the uniform
Heron monodromy theorem.
"""
from pathlib import Path
from functools import reduce
from math import gcd
import json
from flint import fmpz_mpoly_ctx

CTX=fmpz_mpoly_ctx.get(['T','u'])
T,u=CTX.gens()

def coeffs_T(P):
    data=P.to_dict(); d=max(k[0] for k in data)
    return [CTX.from_dict({(0,j):v for (i,j),v in data.items() if i==e})
            for e in range(d+1)]

def extend(P,c):
    p=c*T; q=T*T+c*c-4
    A=CTX.constant(0); B=CTX.constant(0)
    for coeff in reversed(coeffs_T(P)):
        A,B=p*A+B, coeff-q*A
    return B*B+p*A*B+q*A*A

def eliminate(sides):
    sq=[a*a for a in sides]
    P=T-(2-sq[0]*u)
    for j in range(1,len(sq)-1):
        P=extend(P,2-sq[j]*u)
    c=2-sq[-1]*u; H=CTX.constant(0)
    for coefficient in reversed(coeffs_T(P)):
        H=H*c+coefficient
    data=H.to_dict()
    assert all(i==0 for i,j in data)
    val=min(j for i,j in data)
    degree=max(j for i,j in data)-val
    a=[int(data.get((0,j+val),0)) for j in range(degree+1)]
    content=reduce(gcd,a)
    if a[-1]<0: content=-content
    a=[x//content for x in a]
    return a,val,content

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a

def sub(a,b,p):
    return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%p
                 for i in range(max(len(a),len(b)))])

def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def rem(a,b,p):
    a=a[:];b=trim(b[:]);lead_inv=pow(b[-1],-1,p)
    while len(a)>=len(b) and a!=[0]:
        j=len(a)-len(b);c=a[-1]*lead_inv%p
        for i,v in enumerate(b):a[i+j]=(a[i+j]-c*v)%p
        trim(a)
    return a

def pgcd(a,b,p):
    while b!=[0]:a,b=b,rem(a,b,p)
    z=pow(a[-1],-1,p)
    return [(v*z)%p for v in a]

def ppow(a,k,m,p):
    r=[1]
    while k:
        if k&1:r=rem(mul(r,a,p),m,p)
        a=rem(mul(a,a,p),m,p);k//=2
    return r

def prime_divisors(n):
    out=[];q=2
    while q*q<=n:
        if n%q==0:
            out.append(q)
            while n%q==0:n//=q
        q+=1
    if n>1:out.append(n)
    return out

def irreducible(f,p):
    d=len(f)-1
    if d==1:return True
    if ppow([0,1],p**d,f,p)!=[0,1]:return False
    return all(pgcd(f,sub(ppow([0,1],p**(d//q),f,p),[0,1],p),p)==[1]
               for q in prime_divisors(d))


def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate',type=Path,default=Path(__file__).resolve().parents[1] / 'content/named-updates/2026-12-09/heptagon-radius-certificate.json')
    args=parser.parse_args()
    data=json.loads(args.certificate.read_text())
    coefficients,valuation,content=eliminate(data['side_lengths'])
    assert coefficients==data['coefficients_ascending']
    assert int(valuation)==data['removed_u_valuation']==32
    assert int(content)==data['removed_content']==1
    assert len(coefficients)-1==data['degree']==38
    # Low-degree normalization checks are independent classical formulas.
    assert eliminate([3,4,5])[0]==[-4,25]
    quad=eliminate([2,3,5,7])[0]
    assert quad==[-1072071,12200706,11758021]
    assert quad==[-357*3003,357*36859-319*3003,319*36859]
    print('Verified exact resultant recurrence: degree 38 after removing u^32.')
    for kind,certificate in data['cycle_certificates'].items():
        p=certificate['prime'];assert prime_divisors(p)==[p]
        f=[x%p for x in coefficients];assert f[-1]
        derivative=[(i*f[i])%p for i in range(1,len(f))]
        assert pgcd(f,trim(derivative),p)==[1]
        product=[certificate['unit']];degrees=[]
        for factor in certificate['factors']:
            g=factor['coefficients_ascending'];multiplicity=factor['multiplicity']
            assert multiplicity==1
            assert irreducible(g,p)
            product=mul(product,g,p);degrees.append(len(g)-1)
        assert product==f
        assert sorted(degrees)==certificate['factor_degrees']
        print('Verified',kind,'modulo',p,':',sorted(degrees))
    assert data['cycle_certificates']['irreducible']['factor_degrees']==[38]
    assert data['cycle_certificates']['long_cycle']['factor_degrees']==[1,37]
    assert data['cycle_certificates']['transposition_power']['factor_degrees']==[1,2,3,5,27]
    print('S38 certificate passed: transitivity, a 37-cycle and a transposition power.')

if __name__=='__main__':
    main()
