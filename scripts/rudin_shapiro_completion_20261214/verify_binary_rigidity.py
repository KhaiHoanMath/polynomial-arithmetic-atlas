#!/usr/bin/env python3
"""Exact finite regression of minimum-weight rigidity; not an infinite proof.

Factor X^m+1 over F_2 using FLINT, independently replay every factorization
and every irreducibility claim with bit-polynomial arithmetic, and enumerate
ALL reciprocal-factor allocations for the explicit (N,q,m) cases below.
Here N is a power of two, r=q*m, q a power of two, and m odd.
"""
import argparse
import itertools
import json
from pathlib import Path
from flint import nmod_poly, fmpz_poly


def mul(a,b):
    c=0
    if a.bit_count()<b.bit_count(): a,b=b,a
    while b:
        bit=b&-b
        c^=a<<(bit.bit_length()-1)
        b^=bit
    return c


def rem(a,b):
    while a and a.bit_length()>=b.bit_length():
        a^=b<<(a.bit_length()-b.bit_length())
    return a


def gcd(a,b):
    while b: a,b=b,rem(a,b)
    return a


def sqr(a):
    return sum(1<<(2*j) for j in range(a.bit_length()) if a>>j&1)


def rev(a):
    assert a&1
    return int(bin(a)[2:][::-1],2)


def pow_poly(a,e):
    b=1
    while e:
        if e&1: b=mul(b,a)
        e//=2
        if e: a=sqr(a)
    return b


def prime_divisors(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0: n//=p
        p+=1
    if n>1: out.append(n)
    return out


def irreducible(f):
    d=f.bit_length()-1
    assert d>=1
    x=rem(2,f)
    h=x
    checkpoints={d//p for p in prime_divisors(d)}
    for i in range(1,d+1):
        h=rem(sqr(h),f)
        if i in checkpoints and gcd(h^x,f)!=1: return False
    return h==x


def support(a):
    return [j for j in range(a.bit_length()) if a>>j&1]


def factor_odd(m):
    unit,fac=nmod_poly([1]+[0]*(m-1)+[1],2).factor()
    assert int(unit)==1
    values=set()
    product=1
    for f,e in fac:
        b=sum(int(c)<<j for j,c in enumerate(f.coeffs()))
        assert e==1 and b not in values and irreducible(b)
        values.add(b)
        product=mul(product,b)
    assert product==(1<<m)|1
    selfrec,pairs=[],[]
    while values:
        f=min(values)
        values.remove(f)
        g=rev(f)
        if f==g: selfrec.append(f)
        else:
            assert g in values
            values.remove(g)
            pairs.append((f,g))
    return selfrec,pairs


def binary_case(n,q,m):
    assert n&(n-1)==0 and q&(q-1)==0 and m%2==1
    d=n-1
    v=q*d
    r=q*m
    selfrec,pairs=factor_odd(m)
    base=1
    for f in selfrec: base=mul(base,pow_poly(f,v))
    options=[]
    for f,g in pairs:
        fp,gp=[1],[1]
        for e in range(2*v):
            fp.append(mul(fp[-1],f))
            gp.append(mul(gp[-1],g))
        options.append([mul(fp[e],gp[2*v-e]) for e in range(2*v+1)])
    target=pow_poly((1<<m)|1,2*v)
    expected=sum(1<<(r*j) for j in range(n))
    checked=0
    minimum=None
    witness=None
    low=[]
    for allocation in itertools.product(range(2*v+1),repeat=len(pairs)):
        g=base
        for choices,e in zip(options,allocation): g=mul(g,choices[e])
        assert g.bit_length()-1==r*d and g&1
        assert mul(g,rev(g))==target
        checked+=1
        w=g.bit_count()
        if w<=n:
            assert g==expected and w==n
            low.append(dict(weight=w,allocation=list(allocation)))
        else:
            if minimum is None or w<minimum:
                minimum=w
                witness=dict(weight=w,exponents=support(g),allocation=list(allocation))
    assert checked==(2*v+1)**len(pairs) and len(low)==1
    return dict(N=n,q=q,m=m,r=r,degree=r*d,self_reciprocal_factor_count=len(selfrec),
                reciprocal_pair_count=len(pairs),allocations_checked=checked,
                unique_minimum_weight=n,minimum_nonstandard_weight=minimum,
                nonstandard_witness=witness)


def substitute(poly,r):
    coeffs=[0]*(r*poly.degree()+1)
    for i,c in enumerate(poly.coeffs()): coeffs[r*i]=int(c)
    return fmpz_poly(coeffs)


def rational_checks():
    # Characteristic-zero factorization is a diagnostic independent of the
    # binary-allocation enumeration. The infinite proof uses neither.
    powers=[1,2,3,5,7,9,11,15,21,23,31]
    p=q=fmpz_poly([1])
    rows=[]
    x=fmpz_poly([0,1])
    for k in range(1,6):
        shift=x**(1<<(k-1))
        p,q=p+shift*q,p-shift*q
        if k<2: continue
        for name,f,forced in [('P',p,fmpz_poly([1,1])),('Q',q,fmpz_poly([-1,1]))]:
            residual=f//forced if k%2 else f
            for r in powers:
                g=substitute(residual,r)
                unit,factors=g.factor()
                reconstructed=fmpz_poly([int(unit)])
                for a,e in factors: reconstructed*=a**e
                assert reconstructed==g
                assert len(factors)==1 and factors[0][1]==1 and factors[0][0].degree()==g.degree()
                rows.append(dict(k=k,family=name,r=r,degree=g.degree(),irreducible=True))
    return rows


def main():
    if not __debug__:
        raise SystemExit('Do not run these checks with python -O.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('binary_rigidity_checks.json'))
    parser.add_argument('--binary-only',action='store_true',help='omit optional rational-factorization diagnostic')
    args=parser.parse_args()
    cases=[(n,q,m) for m in [1,3,7,15,23,31] for n in [2,4,8] for q in [1,2,4]]
    rows=[binary_case(*case) for case in cases]
    qr=[] if args.binary_only else rational_checks()
    report=dict(purpose='Finite exact regression; the infinite theorem is proved symbolically.',
                factorization_discovery='FLINT; binary irreducibility and identities independently replayed with bit arithmetic',
                binary_case_count=len(rows),allocation_count=sum(a['allocations_checked'] for a in rows),
                cases_with_nonstandard_solutions=sum(a['nonstandard_witness'] is not None for a in rows),
                rational_case_count=len(qr),binary_cases=rows,rational_cases=qr)
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ['binary_cases','rational_cases']},indent=2),flush=True)

if __name__=='__main__': main()
