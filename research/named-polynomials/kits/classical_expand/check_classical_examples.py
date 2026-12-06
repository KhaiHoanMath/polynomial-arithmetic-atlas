"""Regression checks on sample instances from the accompanying all-index proofs.
Python 3.10+ and python-flint 0.9+, without -O.
"""
from math import gcd
from flint import fmpz_poly, nmod_poly
from verify_jones import normalized
from verify_mirimanoff import quotient

X=fmpz_poly([0,1])
ONE=fmpz_poly([1])


def is_prime(n):
    return n>=2 and all(n%p for p in range(2,1+int(n**0.5)))


def is_irreducible(f):
    if f.degree()<1:
        return False
    fs=f.factor()[1]
    return len(fs)==1 and fs[0][1]==1


def checks_sequences():
    f0,f1=fmpz_poly(),ONE
    l0,l1=2*ONE,X
    j0,j1=fmpz_poly(),ONE
    v0,v1=2*ONE,ONE
    for n in range(2,49):
        f0,f1=f1,X*f1+f0
        l0,l1=l1,X*l1+l0
        j0,j1=j1,j1+2*X*j0
        v0,v1=v1,v1+2*X*v0
        assert is_irreducible(f1)==is_prime(n)
        assert is_irreducible(l1)==(n & (n-1)==0)
        if n>=3:
            assert is_irreducible(j1)==(is_prime(n) or n==4)
        assert is_irreducible(v1)==(is_prime(n) or n & (n-1)==0)


def checks_named_fields():
    lehmer=X**10+X**9-X**7-X**6-X**5-X**4-X**3+X+1
    g=X**5+X**4-5*X**3-5*X**2+4*X+3
    assert is_irreducible(lehmer)
    for prime,target in [(2,[5]),(5,[2,3])]:
        h=nmod_poly([int(x) for x in g],prime)
        assert sorted(f.degree() for f,e in h.factor()[1])==target
    assert g(2)*g(-2)==1
    for t in range(-40,41):
        cubic=X**3-t*X**2-(t+3)*X-1
        quartic=X**4-t*X**3-6*X**2+t*X+1
        sextic=X**6-2*t*X**5-5*(t+3)*X**4-20*X**3+5*t*X**2+2*(t+3)*X+1
        assert is_irreducible(cubic) and cubic.discriminant()==(t*t+3*t+9)**2
        assert is_irreducible(quartic)==(t not in (0,-3,3))
        assert is_irreducible(sextic)==(t not in (-8,-3,0,5))
        if t in (-26,-2,0,1,2,26):
            f=X**4-2*(t*X-1)**2
            assert f.discriminant()==256*(t**4-8)


def check_jones_discriminants():
    for b in range(3,150,2):
        coeffs,_=normalized(2,b)
        j=fmpz_poly(coeffs)
        n=b+1
        c=n-2
        v=n-1
        seq=[2,-v]
        for k in range(2,n):
            seq.append(-v*seq[-1]-c*n*seq[-2])
        predicted=(-1)**(n*(n-1)//2+1)*(n**n+3*c**(n-2)-seq[n-1]-2*n*seq[n-2])
        discriminant = int(j.discriminant())
        assert discriminant*v*v==predicted
        for q in range(3, b+1, 2):
            if b % q == 0 and is_prime(q):
                assert (2*discriminant + (-1)**(b*(b-1)//2)) % q == 0


def check_mirimanoff_formulas():
    t=X*(X+1)
    q=t+1
    for n in range(6,61):
        if n==7:
            continue
        h,critical=quotient(n)
        m=len(h)-1
        b=(n-3*(n%2))//2-3*m
        p=sum((coef*q**(3*i)*t**(2*(m-i)) for i,coef in enumerate(h)),fmpz_poly())
        if n%2:
            assert n*t*q**b*p == h[-1]*((X+1)**n-X**n-1)
        else:
            assert 2*q**b*p == h[-1]*((X+1)**n+X**n+1)
        assert p.gcd(p.derivative()).degree()==0
        # Re-express p in t and check the exact monic quadratic-composition discriminant identity.
        d=3*m
        dpoly=sum((coef*(X+1)**(3*i)*X**(2*(m-i)) for i,coef in enumerate(h)),fmpz_poly())
        lead=h[-1]
        # For nonmonic dpoly, the identity for its monic associate gives the same square class.
        # Scaling both discriminants and -1/2 evaluation gives the displayed clearing factor.
        assert int(p.discriminant())==((-1)**d*critical*lead)*int(dpoly.discriminant())**2


def main():
    checks_sequences()
    checks_named_fields()
    check_jones_discriminants()
    check_mirimanoff_formulas()
    print('Passed all sample polynomial, factorization and discriminant checks.')


if __name__=='__main__':
    main()
