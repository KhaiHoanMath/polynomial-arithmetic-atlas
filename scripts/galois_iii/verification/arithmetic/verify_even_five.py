"""Standard-library replay of all finite even-winding-five certificates.

No polynomial factorization or Galois-group oracle is used.  Every displayed
factor is checked by multiplication and the exact finite-field Rabin test.
Every discriminant is recomputed by a rational 3-by-3 determinant.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial, isqrt
import json
import time


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def sub(a,b,p):
    return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%p
                 for i in range(max(len(a),len(b)))])


def rem(a,b,p):
    a=a[:]
    inv=pow(b[-1],-1,p)
    while len(a)>=len(b):
        k=len(a)-len(b)
        c=a[-1]*inv%p
        if c:
            for j,v in enumerate(b):
                a[k+j]=(a[k+j]-c*v)%p
        trim(a)
    return a


def mul(a,b,p):
    if not a or not b:
        return []
    # Integer packing gives the convolution exactly: the radix exceeds
    # every possible coefficient of the nonnegative convolution.
    bits=(min(len(a),len(b))*(p-1)**2).bit_length()
    mask=(1<<bits)-1
    u=sum(c<<(bits*i) for i,c in enumerate(a))
    v=sum(c<<(bits*i) for i,c in enumerate(b))
    w=u*v
    return trim([((w>>(bits*i))&mask)%p for i in range(len(a)+len(b)-1)])


def power(a,n,f,p):
    ans=[1]
    a=rem(a,f,p)
    while n:
        if n&1:
            ans=rem(mul(ans,a,p),f,p)
        n//=2
        if n:
            a=rem(mul(a,a,p),f,p)
    return ans


def gcd(a,b,p):
    while b:
        a,b=b,rem(a,b,p)
    if not a:
        return []
    inv=pow(a[-1],-1,p)
    return [c*inv%p for c in a]


def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))


def prime_divisors(n):
    return [p for p in range(2,n+1) if n%p==0 and prime(p)]


def irreducible(f,p):
    d=len(f)-1
    assert d>=1 and f[-1]==1
    tests={d//q for q in prime_divisors(d)}
    x=rem([0,1],f,p)
    z=x
    for i in range(1,d+1):
        z=power(z,p,f,p)
        if i in tests:
            assert gcd(f,sub(z,x,p),p)==[1]
    assert z==x


def coefficients(n):
    a=[0]*(n+1)
    a[0]=a[2]=a[4]=-1
    a[n-2]+=1
    a[n]+=1
    return a


def madd(a,b,sign=1):
    return [[a[i][j]+sign*b[i][j] for j in range(3)] for i in range(3)]


def mmul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


I=[[Q(i==j) for j in range(3)] for i in range(3)]


def mpow(a,n):
    ans=I
    while n:
        if n&1:
            ans=mmul(ans,a)
        n//=2
        if n:
            a=mmul(a,a)
    return ans


def det(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def discriminant(n):
    a=n-4
    M=[[Q(0),Q(0),-Q(n-2,a)],
       [Q(1),Q(0),-Q(2*(n-2),a)],
       [Q(0),Q(1),Q(-2)]]
    v=madd(M,I)
    w=madd(madd(mmul(M,M),M),I)
    P=madd(mmul(mpow(M,n-2),mmul(v,v)),mmul(w,w),-1)
    D=(-1)**((n+1)//2)*a**n*det(P)
    assert D.denominator==1
    return D.numerator


def discriminant_mod8(n):
    a=n-4
    t=(n-2)*pow(a,-1,8)%8
    M=[[0,0,-t%8],[1,0,-2*t%8],[0,1,6]]
    reduce=lambda A:[[v%8 for v in row] for row in A]
    def pwr(A,k):
        B=[[int(i==j) for j in range(3)] for i in range(3)]
        while k:
            if k&1:
                B=reduce(mmul(B,A))
            k//=2
            if k:
                A=reduce(mmul(A,A))
        return B
    assert pwr(M,6)==I
    v=reduce(madd(M,I))
    w=reduce(madd(madd(mmul(M,M),M),I))
    P=reduce(madd(mmul(pwr(M,n-2),mmul(v,v)),mmul(w,w),-1))
    return int((-1)**((n+1)//2)*pow(a,n,8)*det(P))%8


def main():
    start=time.monotonic()
    data=json.loads(Path(__file__).with_name('even_five_certificates.json').read_text())
    records=data['records']
    expected=[n for n in range(5,218,2) if n%10!=3]
    assert [r['n'] for r in records]==expected
    checks=0
    for r in records:
        n=r['n']; degrees=[]
        for w in r['witnesses']:
            p=w['prime'];assert prime(p)
            prod=[1]
            ds=[]
            for f in w['factors']:
                assert all(0<=c<p for c in f)
                irreducible(f,p)
                prod=mul(prod,f,p)
                ds.append(len(f)-1)
                checks+=1
            assert len(set(tuple(f) for f in w['factors']))==len(w['factors'])
            assert prod==[a%p for a in coefficients(n)]
            assert ds==w['degrees'] and sum(ds)==n
            degrees.append(ds)
        criterion=r['criterion']
        if criterion=='large_prime_cycle':
            t=r['cycle']
            assert prime(t) and n/2<t<=n-3 and t in degrees[0]
        elif criterion=='prime_degree_transposition':
            assert prime(n)
            assert [d for d in degrees[0] if d%2==0]==[2]
        elif criterion=='long_cycle_transposition':
            assert n-1 in degrees[0]
            assert [d for d in degrees[1] if d%2==0]==[2]
        else:
            raise AssertionError(criterion)
        D=discriminant(n)
        assert str(D)==r['discriminant']
        assert D<0 or isqrt(D)**2!=D
        if n%3:
            assert D%3==(2*(-1)**((n-1)//2))%3
        assert D%8==discriminant_mod8(n)
        assert r['group']=='S_'+str(n)
    r=50
    lower=Q(r**r,factorial(r))**2*Q(157,200)**r
    assert lower>5**(r+1)
    assert Q(51,50)**100*Q(157,1000)>1
    mod8_table={1:5,3:5,5:1,7:5,9:1,11:1,
                13:1,15:1,17:5,19:1,21:5,23:5}
    for residue,value in mod8_table.items():
        n=residue if residue>=5 else residue+24
        assert discriminant_mod8(n)==value
    for n in range(1,24,2):
        if n!=9:
            assert n%4==3 or n%3!=0 or mod8_table[n]==5
    print('VERIFIED:',len(records),'groups;',checks,'irreducible modular factors;',
          '86 cubic-determinant discriminants; exact Minkowski endpoint and ratio;',
          'modulo-3 identities and complete modulo-8 residue table.')
    print('Elapsed seconds:',round(time.monotonic()-start,3))


if __name__=='__main__':
    main()
