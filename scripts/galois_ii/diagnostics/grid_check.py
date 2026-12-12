"""Verify the moving degree and fixed factors when either lower parameter is singular."""
from math import prod
from flint import nmod_poly
from sympy import primitive_root, isprime
from collections import Counter


def test():
    counts = Counter()
    for order in range(1, 17):
        p = next(k*order+1 for k in range(20,300) if isprime(k*order+1))
        generator = int(primitive_root(p))
        q = pow(generator,(p-1)//order,p)
        Y = nmod_poly([0,1], p)
        def poch(u,a,b):
            return prod((1-u*pow(q,j,p))%p for j in range(a,b))%p
        def monic(f):
            return f * pow(int(f.leading_coefficient()),-1,p)
        gauss = [[1]]
        for n in range(1,2*order+2):
            last = gauss[-1]
            gauss.append([1]+[(last[j]+pow(q,n-j,p)*last[j-1])%p for j in range(1,n)]+[1])
        def hahn(n,A,B,T):
            f = 0*Y
            rising = 1+0*Y
            for j in range(n+1):
                c = (-1)**j*pow(q,j*(j-1)//2-(n-1)*j,p)*gauss[n][j]
                c = c*poch(T,0,j)*poch(A,j,n)*poch(B,j,n)%p
                f += rising*c
                rising *= 1-Y*pow(q,j,p)
            assert f.degree() == n
            return monic(f)
        for n in range(1,2*order+2):
            k,r = divmod(n,order)
            for N in {n,n+1,n+2,n+order-1,order*((n+order-1)//order)}:
                B = pow(q,-N,p)
                assert hahn(n,0,B,0)==prod(Y-pow(q,j-N,p) for j in range(n))
                counts['zero shape'] += 1
                for A in {generator,1,pow(q,-1,p),pow(q,1-r,p)}:
                    T=generator
                    a,b=A,B
                    s=max([j for j in range(1,r+1) if pow(q,1-j,p) in [A,B]] or [0])
                    if s and a!=pow(q,1-s,p):
                        a,b=b,a
                        counts['cutoff swapped']+=1
                    if s:
                        a=pow(q,s+1,p)
                        b=b*pow(q,s,p)%p
                    m=r-s
                    assert poch(a,0,m)*poch(b,0,m)!=0
                    f=hahn(m,a,b,T*pow(q,s,p)%p)
                    f=monic(f(Y*pow(q,s,p)))
                    f*=(Y**order-1)**k
                    f*=prod(Y-pow(q,-j,p) for j in range(s))
                    assert f==hahn(n,A,B,T),(n,order,N,A,B,T)
                    counts['free shape']+=1
    print(counts)


if __name__=='__main__':
    test()
