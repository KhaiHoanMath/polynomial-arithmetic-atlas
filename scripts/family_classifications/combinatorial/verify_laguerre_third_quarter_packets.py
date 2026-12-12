#!/usr/bin/env python3
"""Finite all-prime Laguerre packets and norm heights, using exact integers."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

def factors(n):
    n=abs(n);out={};p=2
    while p*p<=n:
        while n%p==0:n//=p;out[p]=out.get(p,0)+1
        p+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

def main():
    rows=[]
    for b in [3,4]:
        for a in range(1-b,b):
            if not a or gcd(a,b)!=1:continue
            for n in range(4,65):
                places=[]
                for j in range(1,n):
                    for q,e in factors(a+b*j).items():
                        if q>n and e==1:places.append({'j':j,'q':q})
                assert places,(a,b,n)
                j,q=places[0]['j'],places[0]['q']
                # Recompute actual monic coefficients, without polynomial software.
                coeffs=[]
                for k in range(n+1):
                    v=Fraction((-1)**(n-k))
                    for t in range(1,k+1):v*=Fraction(n+1-t,t)
                    for t in range(k+1,n+1):v*=Fraction(a+b*t,b)
                    coeffs.append(v)
                def vq(v):
                    num,den=abs(v.numerator),v.denominator;out=0
                    while num%q==0:num//=q;out+=1
                    while den%q==0:den//=q;out-=1
                    return out
                assert [vq(v)for v in coeffs]==[int(k<j)for k in range(n+1)]
                # The nonzero residual has the shifted Laguerre parameter j.
                # Its constant and discriminant are nonzero since every factor
                # appearing in their product formulas lies in1..n<q.
                assert all(t%q for t in range(1,n+1))
                norm=Fraction(1)
                vals={}
                for t in range(1,n+1):
                    norm*=Fraction(a+b*t,b)
                    for p,e in factors(a+b*t).items():vals[p]=vals.get(p,0)+e
                    for p,e in factors(b).items():vals[p]=vals.get(p,0)-e
                vals={p:e for p,e in vals.items()if e}
                h=0
                for e in vals.values():h=gcd(h,abs(e))
                assert h==1 and norm>0 and vals[q]==1
                rec=Fraction(1)
                for p,e in vals.items():rec*=Fraction(p)**e
                assert rec==norm
                rows.append({'a':a,'b':b,'n':n,'place':{'j':j,'q':q},
                             'norm':str(norm),'norm_valuations':sorted(vals.items()),
                             'norm_height':h})
    assert len(rows)==488
    out={'passed':True,'shapes':8,'degree_range':[4,64],
         'all_prime_packets':488,'norm_height_one_cases':488,'records':rows,
         'uses_factorization_or_galois_oracle':False}
    Path(__file__).with_name('laguerre_third_quarter_packet_verification.json').write_text(
        json.dumps(out,indent=2)+'\n')
    print('PASS: all488 Laguerre seeds have a primitive proper tame packet and positive norm of valuation height one.')

if __name__=='__main__':main()
