"""Independent exact embeddings for the explicit rational-radical criterion.

The membership oracle uses SymPy's exact number-field isomorphism algorithm,
not the conductor criterion being checked. These are finite diagnostics;
the unbounded argument is in general_norm_reduction.tex.
"""
from pathlib import Path
import json
import sympy as s
from sympy.polys.numberfields import to_number_field
from sympy.polys.polyerrors import IsomorphismFailed


def fundamental(d):
    d=s.Rational(d)
    # d and numerator*denominator have the same rational square class.
    z=int(d.p*d.q)
    q=1 if z>0 else -1
    for p,e in s.factorint(abs(z)).items():
        if e%2:q*=int(p)
    return q if q%4==1 else 4*q


def v2(n):
    a=0
    while n%2==0:
        n//=2;a+=1
    return a


def criterion(c,D,m,r):
    def quad(t):
        return m%abs(fundamental(t))==0 or m%abs(fundamental(t*D))==0
    if r%2:return bool(s.integer_nthroot(abs(c),r)[1])
    q,exact=s.integer_nthroot(abs(c),r//2)
    if not exact:return False
    if c>0 or m%(2*r)==0:return quad(q)
    k=v2(r)
    assert k==v2(m)
    if k==1:return quad(-q)
    if k==2:return quad(2*q)
    return False


def main():
    cases=[]
    for D in [5,8,12]:
        for m in [2,4,6,8,12]:
            K=to_number_field([s.exp(2*s.pi*s.I/m),s.sqrt(D)])
            for r in s.divisors(m):
                for c in [-16,-8,-4,-3,-1,1,3,4,8,16]:
                    magnitude=s.Integer(abs(c))**s.Rational(1,r)
                    if c>0:beta=magnitude
                    elif r%2:beta=-magnitude
                    else:beta=magnitude*s.exp(s.pi*s.I/r)
                    try:
                        to_number_field(beta,K)
                        belongs=True
                    except IsomorphismFailed:
                        belongs=False
                    predicted=criterion(c,D,m,r)
                    assert belongs==predicted,(c,D,m,r,predicted,beta)
                    cases.append(dict(c=c,D=D,m=m,r=r,belongs=belongs))
            print('completed',D,m,'checks',len(cases),flush=True)
    result=dict(status='passed',checks=len(cases),
                oracle='Exact number-field embeddings, independent of the conductor predicate',
                cases=cases)
    Path(__file__).with_name('rational_radical_criterion_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print('All',len(cases),'exact embeddings agree.')


if __name__=='__main__':main()
