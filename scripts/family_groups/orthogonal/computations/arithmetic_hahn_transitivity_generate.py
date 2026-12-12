"""Discover independent exact Jacobi irreducibility inputs for Hahn transitivity.

All nine shapes and every 2<=n<1024 are covered. The one reducible
Jacobi quadratic (a,n)=(6,2) is replaced by the direct Hahn quadratic.
The replay proves every modular factor rather than trusting FLINT.
"""
from __future__ import annotations
from math import comb,prod
from fractions import Fraction as Q
from pathlib import Path
import json
import gzip
from flint import nmod_poly,fmpz
from arithmetic_hahn_generate import PRIMES,central_numerator

ROOT=Path(__file__).resolve().parents[1]

def criterion(a,n):
    m,delta=divmod(n,2);s=(a-delta)//2
    u=central_numerator(a,delta,n)
    assert u
    den=prod(n+delta+2*v for v in range(1,s+1))
    ratio=Q(comb(n,m)*u,comb(2*m,m)*den*(2**delta))
    A,D=abs(ratio.numerator),ratio.denominator
    S=2*n+a+1;M=m+a;Z=1
    for p in PRIMES:
        if p>M:break
        power=p
        while power<=S:
            Z*=p;power*=p
    W=1
    for p,e in fmpz(abs(u)).factor():
        if p>M:W*=int(p)
    lhs=(a+1)**(2*a+2)*4**n*A*A
    rhs=64*(2*a+1)**(2*a+1)*m*D*D*Z*Z*W*W
    return lhs>rhs,dict(A=A,D=D,Z=Z,W=W,U=u)

def subset_mask(degrees,n):
    mask=1
    for d in degrees:mask|=mask<<d
    return mask & ((1<<(n//2+1))-2)

def main():
    criteria=[];modular=[];max_degree=0;factorizations=0
    for a in range(1,10):
        for n in range(2,1024):
            if (a,n)==(6,2):continue
            yes,details=criterion(a,n)
            if yes:
                criteria.append(dict(a=a,n=n,**details));continue
            coeff=[comb(n+a,n-j)*comb(n+j+a,j) for j in range(n+1)]
            possible=(1<<(n//2+1))-2
            witnesses=[]
            for p in PRIMES:
                if p<=2*n+a:continue
                inv=pow(coeff[-1],-1,p)
                f=[c*inv%p for c in coeff]
                lc,factors=nmod_poly(f,p).factor()
                if any(e!=1 for fac,e in factors):continue
                degrees=sorted(fac.degree() for fac,e in factors)
                now=possible&subset_mask(degrees,n)
                if now==possible:continue
                witnesses.append(dict(p=p,monic=f,
                    factors=[list(map(int,fac.coeffs())) for fac,e in factors],
                    degrees=degrees))
                possible=now
                if not possible:break
            if possible:raise RuntimeError((a,n,possible))
            factorizations+=len(witnesses);max_degree=max(max_degree,n)
            modular.append(dict(a=a,n=n,witnesses=witnesses))
            print('transitive',a,n,[w['degrees'] for w in witnesses],flush=True)
    result=dict(cutoff=1024,shapes=list(range(1,10)),criteria=criteria,
        modular=modular,direct_hahn_quadratic={'a':6,'n':2},
        summary=dict(criterion_pairs=len(criteria),modular_pairs=len(modular),
            modular_factorizations=factorizations,max_modular_degree=max_degree))
    (ROOT/'computations/arithmetic_hahn_transitivity_certificates.json.gz').write_bytes(
        gzip.compress((json.dumps(result,indent=2)+'\n').encode('utf-8'),mtime=0))
    print(json.dumps(result['summary']),flush=True)

if __name__=='__main__':main()
