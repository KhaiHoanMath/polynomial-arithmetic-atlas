#!/usr/bin/env python3
"""Exact standard-library proof of norm height one in all976 finite seeds."""
from fractions import Fraction
from math import factorial,gcd
from pathlib import Path
import json

def factor(n):
    n=abs(n);out={};p=2
    while p*p<=n:
        while n%p==0:out[p]=out.get(p,0)+1;n//=p
        p+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

def main():
    rows=[]
    for b in [3,4,5]:
        for a in range(1-b,b):
            if not a or gcd(a,b)!=1:continue
            for n in range(4,65):
                # Factor only the small individual terms, not a large product.
                vals={}
                def add(k,sgn):
                    for p,e in factor(k).items():vals[p]=vals.get(p,0)+sgn*e
                for k in range(1,n+1):add(k,1)
                for _ in range(n):add(b,1)
                for j in range(n):add(a+b*j,-1)
                vals={p:e for p,e in vals.items()if e}
                height=0
                for e in vals.values():height=gcd(height,abs(e))
                assert height==1,(a,b,n,vals)
                lam=Fraction((-1)**n*factorial(n)*b**n,1)
                for j in range(n):lam/=a+b*j
                reconstructed=Fraction(1 if lam>0 else -1)
                for p,e in vals.items():reconstructed*=Fraction(p)**e
                assert reconstructed==lam
                rows.append({'a':a,'b':b,'n':n,'norm':str(lam),
                             'valuations':[[p,vals[p]]for p in sorted(vals)],'height':height})
    assert len(rows)==976
    out={'passed':True,'seeds':976,'degree_range':[4,64],
         'uses_factorization_or_galois_oracle':False,'records':rows}
    Path(__file__).with_name('taylor_norm_height_verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: all976 Taylor norms have valuation height one; exact signed rational reconstruction verified.')

if __name__=='__main__':main()
