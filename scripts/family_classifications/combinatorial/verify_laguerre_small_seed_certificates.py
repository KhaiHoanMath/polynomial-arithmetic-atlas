#!/usr/bin/env python3
"""Independent standard-library replay of all small Laguerre seed certificates."""
from __future__ import annotations
import json,math
from pathlib import Path


def trim(f):
    f=list(f)
    while len(f)>1 and f[-1]==0:f.pop()
    return f

def sub(a,b,p):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]-=x
    return trim([x%p for x in c])

def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def rem(a,b,p):
    a=trim([x%p for x in a]);b=trim([x%p for x in b]);ib=pow(b[-1],-1,p)
    while len(a)>=len(b) and a!=[0]:
        shift=len(a)-len(b);q=a[-1]*ib%p
        for i,x in enumerate(b):a[i+shift]=(a[i+shift]-q*x)%p
        a=trim(a)
    return a

def gcd(a,b,p):
    while b!=[0]:a,b=b,rem(a,b,p)
    k=pow(a[-1],-1,p)
    return [(x*k)%p for x in a]

def power(a,n,f,p):
    b=[1]
    while n:
        if n&1:b=rem(mul(a,b,p),f,p)
        a=rem(mul(a,a,p),f,p);n//=2
    return b

def prime(p):return p>=2 and all(p%q for q in range(2,math.isqrt(p)+1))

def irreducible(f,p):
    f=trim([x%p for x in f]);n=len(f)-1
    if f[-1]!=1:return False
    divs=[q for q in range(2,n+1) if n%q==0 and prime(q)]
    x=[0,1]
    for q in divs:
        if gcd(f,sub(power(x,p**(n//q),f,p),x,p),p)!=[1]:return False
    return rem(sub(power(x,p**n,f,p),x,p),f,p)==[0]

def seed(n,u):
    return [(-1)**(n-j)*math.comb(n,j)*math.prod(2*u+2*t+1 for t in range(j+1,n+1)) for j in range(n+1)]

def determinant(a):
    a=[list(row)for row in a];n=len(a);last=1;sign=1
    for k in range(n-1):
        if a[k][k]==0:
            j=next((j for j in range(k+1,n) if a[j][k]),None)
            if j is None:return 0
            a[k],a[j]=a[j],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                val=a[i][j]*pivot-a[i][k]*a[k][j]
                assert val%last==0
                a[i][j]=val//last
        for i in range(k+1,n):a[i][k]=0
        last=pivot
    return sign*a[-1][-1]

def resultant(f,g):
    m=len(f)-1;n=len(g)-1;fd=f[::-1];gd=g[::-1];rows=[]
    for j in range(n):rows.append([0]*j+fd+[0]*(n-1-j))
    for j in range(m):rows.append([0]*j+gd+[0]*(m-1-j))
    return determinant(rows)

def discriminant(f):
    n=len(f)-1;df=[i*f[i]for i in range(1,len(f))]
    return (-1)**(n*(n-1)//2)*resultant(f,df)

def main():
    data=json.loads(Path(__file__).with_name('laguerre_small_seed_certificates.json').read_text())
    got=set()
    for row in data['certificates']:
        n,u,kind,p=row['n'],row['u'],row['kind'],row['prime']
        assert -18<=u<=45 and n in [3,4] and prime(p)
        cs=seed(n,u)
        if kind=='resolvent':
            assert n==4
            e,d,c,b,_=cs;cs=[4*c*e-b*b*e-d*d,b*d-4*e,-c,1]
        else:assert kind=='seed'
        assert row['coefficients']==cs
        assert irreducible(cs,p),(n,u,kind,p)
        key=(n,u,kind);assert key not in got;got.add(key)
    expected={(3,u,'seed')for u in range(-18,46)if u!=10}
    expected|={(4,u,k)for u in range(-18,46)for k in ['seed','resolvent']}
    assert got==expected
    for u in range(-18,46):
        assert discriminant(seed(2,u))==8*(2*u+5)
        assert discriminant(seed(3,u))==864*(2*u+5)*(2*u+7)**2
        assert discriminant(seed(4,u))==1769472*(2*u+5)*(2*u+7)**2*(2*u+9)**3
        assert (3*(2*u+5)*(2*u+9))%4==3
    p3=seed(3,10)
    q=[1035,-66,1];linear=[-15,1]
    raw=[0]*4
    for i,x in enumerate(q):
        for j,y in enumerate(linear):raw[i+j]+=x*y
    assert raw==p3 and sum(q[i]*15**i for i in range(3))!=0
    assert 66*66-4*1035==216
    print('PASS:191 modular irreducibility certificates;64 quartic S4 groups;63 cubic S3 groups; all192 discriminant identities; exceptional cubic factorization.')

if __name__=='__main__':main()
