"""Evaluate the exact sign rules in Articles 15 and 18 by an integer resultant."""
import argparse
from math import isqrt, factorial
from flint import fmpz_poly
def group(c):
    n=len(c)-1
    assert c[-1]==1
    P=fmpz_poly(c)
    v=(-1)**(n*(n-1)//2)*int(P.resultant(P.derivative()))
    assert v
    alt=v>0 and isqrt(v)**2==v
    return {'degree':n, 'base_group':('A' if alt else 'S')+str(n),
            'base_order':factorial(n)//(1+int(alt)), 'discriminant':v}

def stern(k):
    if k<3:raise ValueError("Require k >= 3")
    if k<5:return {'group':'trivial','order':1}
    n=k-2
    coeff=[1,2]+[3]*(n-2)+[1]
    if n%2==0:
        d=[1]
        for a in coeff[1:-1]: d.append(a-d[-1])
        assert d[-1]==1
        coeff=d
    return group(coeff)

def jones(n):
    if n<3:raise ValueError("Require n >= 3")
    c=[-1,-1,-1]+[0]*(n-2)
    c[n-1]+=1
    c[n]+=1
    result=group(c)
    result.update(total_degree=2*n,
                  signs='even' if n%2 else 'all',
                  total_order=result['base_order']*2**(n-(n%2)))
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('family',choices=['stern','jones','folded'])
    parser.add_argument('index',type=int,help='k in 2^k-7, b in T(5,b), or n for Q_n(X^2)')
    p=parser.parse_args()
    j=p.index
    if p.family=='jones':
        if j<3 or j%2==0 or j%5==0:parser.error('Require b >= 3 odd and prime to 5')
        j=(j+3)//2
    print(stern(j) if p.family=='stern' else jones(j))
