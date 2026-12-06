#!/usr/bin/env python3
"""Replay Apéry S_n certificates using integer arithmetic and the standard library.

The modular arithmetic routines are shared with check_coxeter_narayana.py.
The certificate generator uses FLINT; this verifier does not.
"""
from pathlib import Path
from math import comb
import json
from check_coxeter_narayana import trim,add,mul,rem,gcd,powmod,is_prime

def prime_divisors(d):
    ans=[];p=2
    while p*p<=d:
        if d%p==0:
            ans.append(p)
            while d%p==0:d//=p
        p+=1
    if d>1:ans.append(d)
    return ans

def irreducible(f,p):
    f=trim(f);d=len(f)-1
    assert d>=1 and f[-1]==1
    if d==1:return True
    checks={d//q for q in prime_divisors(d)}
    h=x=[0,1]
    for k in range(1,d+1):
        h=powmod(h,p,f,p)
        if k in checks and gcd(add(h,[0,-1],p),f,p)!=[1]:return False
    return h==x

def check_factorization(cs,w):
    p=w['p'];unit=w['unit'];fs=w['factors']
    assert is_prime(p) and 0<unit<p and cs[-1]%p==unit
    product=[unit]
    for f in fs:
        assert all(0<=c<p for c in f) and irreducible(f,p)
        product=mul(product,f,p)
    assert product==[c%p for c in cs]
    der=[i*cs[i]%p for i in range(1,len(cs))]
    assert gcd(product,trim(der),p)==[1]
    ds=sorted(len(f)-1 for f in fs)
    assert ds==w['degrees']
    return ds

def main():
    data=json.loads(Path(__file__).with_name('apery_certificates.json').read_text())
    bound=data['bound'];cases=data['cases']
    assert {(r['kind'],r['n']) for r in cases}=={(k,n) for k in (2,3) for n in range(1,bound+1)}
    assert len(cases)==2*bound
    for i,r in enumerate(cases,1):
        k,n=r['kind'],r['n'];cs=r['coefficients']
        assert not r['missing']
        assert cs==[comb(n,j)**2*comb(n+j,j)**(k-1) for j in range(n+1)]
        if n==1:
            assert len(cs)==2 and cs[1]!=0
            continue
        ws=r['witnesses']
        assert check_factorization(cs,ws['irreducible'])==[n]
        if n>=3:
            assert check_factorization(cs,ws['stabilizer_cycle'])==[1,n-1]
            ds=check_factorization(cs,ws['transposition'])
            assert 2 in ds and sum(d%2==0 for d in ds)==1
        if i%20==0:print(f'checked {i}/{len(cases)}',flush=True)
    print(f'PASS: both Apéry families have exact S_n certificates in every degree 1..{bound}.')

if __name__=='__main__':main()
