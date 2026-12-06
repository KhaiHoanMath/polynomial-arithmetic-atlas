"""Verify the accompanying finite Galois certificates with Python's standard library.
Usage: python atlas4_euler_verify.py path/to/atlas4_eulercert_*.csv
Factors are counted by gcd with X^(p^k)-X; no computer algebra system is required.
"""
from csv import DictReader
from functools import cache
from math import comb, gcd, isqrt
from pathlib import Path
import sys

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def monic(a, p):
    if not a:
        return a
    inv = pow(a[-1], -1, p)
    return [(k*inv)%p for k in a]

def divmod_poly(a,b,p):
    a=a.copy()
    if not b:
        raise ZeroDivisionError
    assert b[-1]==1
    q=[0]*max(0,(len(a)-len(b)+1))
    while len(a)>=len(b):
        i=len(a)-len(b)
        c=a[-1]
        q[i]=c
        for j,bj in enumerate(b[:-1]):
            a[i+j]=(a[i+j]-c*bj)%p
        a.pop(); trim(a)
    return q,a

def gcd_poly(a,b,p):
    while b:
        b=monic(b,p)
        a,b=b,divmod_poly(a,b,p)[1]
    return monic(a,p)

def subx(a,p):
    a=a.copy()+[0]*max(0,2-len(a))
    a[1]=(a[1]-1)%p
    return trim(a)

def mulmod(a,b,f,p):
    if not a or not b:
        return []
    # Radix width prevents carries between the convolution coefficients.
    width=(min(len(a),len(b))*(p-1)**2).bit_length()//8+1
    def pack(poly):
        return int.from_bytes(b''.join(k.to_bytes(width,'little') for k in poly),'little')
    prod=pack(a)*pack(b)
    n=len(a)+len(b)-1
    data=prod.to_bytes(width*n,'little')
    conv=[int.from_bytes(data[i*width:(i+1)*width],'little')%p for i in range(n)]
    return divmod_poly(trim(conv),f,p)[1]

def powmod(a,n,f,p):
    r=[1]
    while n:
        if n%2:
            r=mulmod(r,a,f,p)
        n//=2
        if n:
            a=mulmod(a,a,f,p)
    return r

def shape(coeff,p):
    assert p>=2 and all(p%j for j in range(2,isqrt(p)+1)),("prime",p)
    if coeff[-1]%p==0:
        return []
    f=monic([c%p for c in coeff],p)
    der=trim([(i*c)%p for i,c in enumerate(f) if i])
    if len(gcd_poly(f,der,p))!=1:
        return []
    root=[0,1]
    d=0
    degrees=[]
    while 2*(d+1)<=len(f)-1:
        d+=1
        root=powmod(root,p,f,p)
        part=gcd_poly(f,subx(root,p),p)
        k=len(part)-1
        assert k%d==0
        if k:
            degrees.extend([d]*(k//d))
            f,rem=divmod_poly(f,part,p)
            assert not rem
            if len(f)>1:
                root=divmod_poly(root,f,p)[1]
    if len(f)>1:
        degrees.append(len(f)-1)
    return sorted(degrees)

def exact_divide(a, b):
    # Division by a monic integral polynomial.
    a=a.copy()
    q=[0]*(len(a)-len(b)+1)
    for i in range(len(q)-1,-1,-1):
        q[i]=a[i+len(b)-1]
        for j in range(len(b)):
            a[i+j]-=q[i]*b[j]
    assert all(x==0 for x in a)
    return q

@cache
def centered_euler(n):
    # E*(Y+2)+E*(Y)=2(Y+1)^n for E*(Y)=2^n E_n((Y+1)/2).
    c=[0]*(n+1)
    for j in range(n,-1,-1):
        t=2*comb(n,j)-sum(c[k]*comb(k,j)*(2**(k-j)) for k in range(j+1,n+1))
        assert t%2==0
        c[j]=t//2
    return c

@cache
def stirling(n,k):
    if n==k:
        return 1
    if k==0 or k>n:
        return 0
    return k*stirling(n-1,k)+stirling(n-1,k-1)

def base_poly(fam,n):
    if fam=='Euler':
        c=centered_euler(n)
        c=exact_divide(c,[0,1] if n%2 else [-1,0,1])
        assert all(x==0 for x in c[1::2])
        return c[::2]
    if fam=='Touchard':
        return [stirling(n,k) for k in range(1,n+1)]
    if fam=='SternPlus':
        f=[1,2]+[1]*(n-2)
        return exact_divide(f,[1,1]) if n%2 else f
    if fam in ('NarayanaA','NarayanaB'):
        # Legendre formula P_d=(2^d d!)^(-1) d^d/dX^d (X^2-1)^d.
        # Type B gives P_n; type A gives P_n', so no use of the generator's
        # binomial Mobius substitution. Common constant has no effect on roots.
        c=[0]*(n+1)
        for j in range(n//2+1):
            c[n-2*j]=(-1)**j*comb(n,j)*comb(2*(n-j),n)
        if fam=='NarayanaA':
            c=[(i+1)*a for i,a in enumerate(c[1:])]
        d=len(c)-1
        c=c[d%2::2]
        g=gcd(*c)
        return [k//g for k in c]
    if fam=='Multinacci':
        return [-1]*n+[1]
    raise ValueError(fam)

def verify(row):
    fam,n=row['family'],int(row['index'])
    coeff=base_poly(fam,n); m=len(coeff)-1
    assert m==int(row['projected_degree'])
    paired=fam in ('Euler','NarayanaA','NarayanaB')
    assert int(row['root_degree'])==m*(2 if paired else 1)
    if fam=='Euler' and n==5:
        assert coeff==[25,-10,1]
        return
    for key in ('transitive','two_transitive','transposition','flip'):
        val=row[key]
        needed=(key=='transitive' or (key in ('two_transitive','transposition') and m>=3)
                or (key=='flip' and paired))
        if not needed:
            continue
        assert val.isdigit(),(fam,n,key,val)
        poly=coeff
        if key=='flip':
            poly=[0]*(2*m+1)
            poly[::2]=coeff
        deg=shape(poly,int(val))
        if key=='transitive':
            ok=(deg==[m])
        elif key=='two_transitive':
            ok=(deg==[1,m-1])
        else:
            ok=(deg.count(2)==1 and all(k==2 or k%2 for k in deg))
        assert ok,(fam,n,key,val,deg)
    
if __name__=='__main__':
    total=0
    for name in sys.argv[1:]:
        with open(name,newline='') as inp:
            rows=list(DictReader(inp))
        for row in rows:
            verify(row)
        print(Path(name).name,len(rows),flush=True)
        total+=len(rows)
    print('Verified',total,'rows, including the separately checked Euler exception.')
