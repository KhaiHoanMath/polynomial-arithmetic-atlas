"""Independent identities, finite prime bounds, and the small fixed-sum Jacobi cases."""
from bisect import bisect_right
from fractions import Fraction as F
from math import comb, factorial, prod
from certify import Case, PRIMES, X, ONE, inspect, is_signed, polynomial, primes, primitive
from flint import fmpz_poly

def binom(z,k):
    return prod((z-j for j in range(k)),start=F(1))/factorial(k)

def jacobi(n,u,c):
    return primitive([F(1,2**j)*binom(n+c+j,j)*binom(n+u,n-j) for j in range(n+1)])

def jacobi_small():
    for n in range(2,8):
        for b in range(2,n+1,2):
            for u in (F(1,3),F(2,5),F(3,7)):
                case=Case('CesaroOne',n)
                case.f=jacobi(n,u,-b)
                for p in PRIMES:
                    case.add(p)
                    if case.status()=='S':
                        print('Jacobi',n,b,u,','.join(map(str,sorted(set(case.tags.values())))))
                        break
                else:continue
                break
            else:raise AssertionError((n,b))

def prime_intervals():
    ps=primes(213420)
    for a in (1,3):
        v=[p for p in ps if p%4==a]
        for x in range(9 if a==1 else 7,106706,4):
            assert v[bisect_right(v,x)]<2*x,(a,x)
    for n in range(8,50):
        assert any(n<2*p and p<=n-3 for p in ps)

def primitive_poly(h):
    return primitive([F(int(v)) for v in h])

def checks(N=45):
    aseq={'LommelHalf':F(1,2),'LommelThreeHalves':F(3,2),'LommelOne':F(1)}
    for family,a in aseq.items():
        h0,h1=ONE,primitive([F(0),2*a])
        # Keep rational coefficients exactly by using 2a integral.
        h1=int(2*a)*X
        for n in range(1,N+1):
            g=polynomial(family,n)
            h=fmpz_poly([int(g[(n-j)//2])*2**j if (n-j)%2==0 else 0 for j in range(n+1)])
            assert primitive_poly(h)==primitive_poly(h1),(family,n)
            h0,h1=h1,int(2*(a+n))*X*h1-h0
    s0,s1=ONE,2*X
    B=ONE
    for n in range(1,N+1):
        assert primitive_poly(s1)==X*polynomial('Sylvester',n)
        s0,s1=s1,(n+2*X)*s1-n*X*s0
        B=(1+(2*n-1)*X)*B+2*X*(1-X)*B.derivative()
        H=sum((B[j]*(X-1)**j*(X+1)**(n-j) for j in range(n+1)),fmpz_poly([]))
        h=primitive([F(int(H[j])) for j in range(n%2,n+1,2)])
        assert h==polynomial('TypeB',n) or h==-polynomial('TypeB',n)
        J=jacobi(n,F(2*n+1,2),0)
        assert primitive_poly(J(X-2))==polynomial('BorosMoll',n)
        C=polynomial('CesaroOne',n)
        assert C*(X-1)**2==X**(n+2)-(n+2)*X+n+1
    # B_n(X)=X B_(n-1)(X)+(n-1)^4/((2n-2)^2-1)B_(n-2)(X).
    from flint import fmpq_poly,fmpq
    v0,v1=fmpq_poly([1]),fmpq_poly([0,1]); z=v1
    for n in range(1,N+1):
        g=polynomial('Bateman',n)
        h=sum((fmpq_poly([int(g[j])])*z**(2*j+n%2) for j in range(g.degree()+1)),fmpq_poly([]))
        assert h==h.leading_coefficient()*v1
        v0,v1=v1,z*v1+fmpq(n**4,4*n*n-1)*v0

def sextic():
    import sympy as s
    from sympy.combinatorics.galois import S6TransitiveSubgroups
    z=s.symbols('z')
    h=sum((7-j)*z**j for j in range(7))
    assert s.polys.polytools.degree(h,z)==6
    name,_=s.polys.numberfields.galois_group(h,z,by_name=True)
    assert name==S6TransitiveSubgroups.PGL2F5
    print('CesaroOne(6):',name)

if __name__=='__main__':
    prime_intervals()
    jacobi_small()
    checks()
    sextic()
    print('Independent checks passed')
