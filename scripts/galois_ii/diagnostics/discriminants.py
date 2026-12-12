from flint import fmpz_poly as P
from math import isqrt
from collections import Counter
X=P([0,1])
def disc(f):
    n=f.degree()
    return (-1)**(n*(n-1)//2)*int(f.resultant(f.derivative()))
def test(n):
    f=X**n+X**(n-1)-X**2-X-1
    c=P([n-1,2*n-2,2*n-4,n-2])
    D=(-1)**(n*(n-1)//2)*int(f.resultant(c))
    if n<=100:assert disc(f)==D
    H=X**n*(X+2)-X**2-X-1
    c=P([2*n,3*n-1,3*n-4,n-1])
    d=(-1)**(n*(n+1)//2)*int(H.resultant(c))
    fac=3*(3*n-2)**2
    if n%2==0:fac*=((n-2)//2)**2
    d,r=divmod(d,fac)
    assert not r
    if n<=100:
        g=H//(X**2-1 if n%2==0 else X-1)
        assert disc(g)==d,(n,disc(g),d)
    for value in (D,d):
        if n%4 in [0,3]:assert value<0
        if n%8 in [1,6]:assert value%8==5
        assert value%4==1
    if n%8==5 and n%3:assert D%3==2
    if n%24 in (10,18,21):assert d%3==2
    return D,d
if __name__=='__main__':
    exceptions=[]
    for n in range(3,2001):
        values=test(n)
        if any(v>=0 and isqrt(v)**2==v for v in values):exceptions.append(n)
    print('Checked both discriminants for 3 through 2000. Square exceptions:',exceptions)
