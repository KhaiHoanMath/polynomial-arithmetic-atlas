#!/usr/bin/env python3
"""Exact resolution of all residual cases in the parameter triangle n+r<1806."""
from math import comb,factorial
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError('Run without -O')


def coefficients(n,r):
    return [factorial(n)//factorial(j)*comb(n+r-j,n-j) for j in range(n+1)]


def evaluate(f,x):
    value=0
    for c in reversed(f):
        value=value*x+c
    return value


def trim(f):
    while f and f[-1]==0:
        f.pop()
    return f


def difference(f,g,p):
    a=[0]*max(len(f),len(g))
    for i,c in enumerate(f):a[i]+=c
    for i,c in enumerate(g):a[i]-=c
    return trim([c%p for c in a])


def remainder(f,g,p):
    f=trim([c%p for c in f])
    assert g
    inverse=pow(g[-1],-1,p)
    while len(f)>=len(g):
        index=len(f)-len(g)
        multiple=f[-1]*inverse%p
        for j,c in enumerate(g):f[index+j]=(f[index+j]-multiple*c)%p
        trim(f)
    return f


def multiply_mod(f,g,modulus,p):
    out=[0]*(max(0,len(f)+len(g)-1))
    for i,a in enumerate(f):
        for j,b in enumerate(g):out[i+j]=(out[i+j]+a*b)%p
    return remainder(out,modulus,p)


def power_mod(f,exponent,modulus,p):
    out=[1]
    while exponent:
        if exponent&1:out=multiply_mod(out,f,modulus,p)
        exponent//=2
        if exponent:f=multiply_mod(f,f,modulus,p)
    return out


def gcd_poly(a,b,p):
    while b:a,b=b,remainder(a,b,p)
    if not a:return []
    inverse=pow(a[-1],-1,p)
    return [(c*inverse)%p for c in a]


def main():
    report={'linear_exclusions':[]}
    for n,r,lo,hi in [(5,95,-98,-97),(5,1295,-1298,-1297),(7,1023,-1026,-1025),(15,111,-117,-116)]:
        f=coefficients(n,r)
        left,right=evaluate(f,lo),evaluate(f,hi)
        assert left<0<right and hi==lo+1 and n%2==1
        # The proof establishes strict monotonicity from the integral
        # representation, so this excludes the unique real root being integral.
        report['linear_exclusions'].append({'n':n,'r':r,'lower':lo,'upper':hi,
                                           'values':[left,right]})
    p=23
    f=[c%p for c in coefficients(9,47)]
    assert f==[21,12,13,22,8,9,15,9,18,1]
    x=[0,1]
    frobenius=x
    records=[]
    for j in range(1,10):
        frobenius=power_mod(frobenius,p,f,p)
        if j==3:
            g=gcd_poly(f,difference(frobenius,x,p),p)
            assert g==[1]
            records.append({'exponent_index':j,'remainder':frobenius,'gcd':g})
    assert frobenius==x
    report['degree_nine_certificate']={'prime':p,'polynomial':f,
                                      'checks':records,
                                      'final_frobenius_index':9,
                                      'final_remainder':frobenius,
                                      'criterion':'Rabin: prime divisors of degree9 are{3}'}
    report['status']='all five residual cases excluded exactly'
    Path(__file__).with_name('negative_laguerre_five.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
