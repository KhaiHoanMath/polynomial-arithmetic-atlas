"""Exact finite Frobenius bridge for the ordinary Stern offset-eleven family.

The infinite theorem is proved separately. This checks every n needed below it.
All finite-field factorization is exact via python-flint.
"""
import json
from fractions import Fraction
from pathlib import Path
from flint import nmod_poly, fmpz_poly
from sympy import primerange, isprime, Poly, symbols
from sympy.polys.numberfields import galois_group


def coeff(n, p=3):
    # Ascending coefficients of A_{n,p,2}; divide by x+1 for even n.
    c = [1, p+1] + [p+2] * (n-2) + [p]
    if n % 2 == 0:
        d = [1]
        for a in c[1:-1]:
            d.append(a-d[-1])
        assert d[-1] == p and c[-1] == d[-1]
        c = d
    return c


def witness(n, p=3, maxq=2000):
    c = coeff(n,p)
    D = len(c)-1
    assert D % 2 == 1
    if D == 1:
        return {"n":n,"degree":D,"kind":"linear"}
    for q in primerange(2,maxq+1):
        if q == p:
            continue
        f = nmod_poly(c,q)
        factors = f.factor()[1]
        if f.degree()!=D or any(e!=1 for _,e in factors):
            continue
        degrees = sorted(g.degree() for g,e in factors)
        eligible=[r for r in degrees if isprime(r) and 2*r>D and r<=D-3]
        if eligible:
            r=eligible[0]
            return {"n":n,"degree":D,"q":q,"factor_degrees":degrees,
                    "kind":"large_prime_cycle","cycle":r}
        if D in (3,5,7):
            # A unique degree-two factor and other factors odd produce a
            # transposition after an odd power. Prime degree is primitive.
            if degrees.count(2)==1 and all(a%2==1 for a in degrees if a!=2):
                return {"n":n,"degree":D,"q":q,"factor_degrees":degrees,
                        "kind":"transposition_prime_degree"}
    raise RuntimeError(f"No bridge witness at n={n}, p={p}")


def verify_record(r,p=3):
    n,D=r["n"],r["degree"]
    c=coeff(n,p)
    assert len(c)-1==D
    reciprocal=list(reversed(c))
    f=nmod_poly(reciprocal,p)
    assert f.gcd(f.derivative()).degree()==0
    if D==1:
        return
    q=r["q"]
    assert q>=2 and all(q%a for a in range(2,__import__('math').isqrt(q)+1))
    g=nmod_poly(c,q)
    fs=g.factor()[1]
    assert all(e==1 for h,e in fs)
    assert sorted(h.degree() for h,e in fs)==r["factor_degrees"]
    if r["kind"]=="large_prime_cycle":
        ell=r["cycle"]
        assert isprime(ell) and 2*ell>D and ell<=D-3
        assert ell in r["factor_degrees"]
        X=nmod_poly([0,1],q)
        # Independent Frobenius-gcd verification; does not use the returned
        # factorization or an irreducibility claim about its factors.
        assert g.gcd(g.derivative()).degree()==0
        linear=g.gcd(X.pow_mod(q,g)-X).degree()
        prime_part=g.gcd(X.pow_mod(q**ell,g)-X).degree()
        assert prime_part-linear==ell
        # Every other degree is below ell: the appropriate Frobenius power
        # yields a single ell-cycle.
    else:
        assert isprime(D)
        ds=r["factor_degrees"]
        assert ds.count(2)==1 and all(t%2 for t in ds if t!=2)
        # A second certificate for the transposition, using only Frobenius
        # gcd degrees and not trusting the returned factorization.
        X=nmod_poly([0,1],q)
        assert g.gcd(g.derivative()).degree()==0
        s={j:g.gcd(X.pow_mod(q**j,g)-X).degree() for j in (1,2,3,4,6)}
        assert s[2]-s[1]==2
        assert s[4]-s[2]==0
        assert s[6]-s[3]-s[2]+s[1]==0


def verify_cutoff_constants():
    F=Fraction
    def exp_bounds(x,n):
        term=F(1); total=term
        for j in range(1,n+1):
            term*=x/j
            total+=term
        following=term*x/(n+1)
        return total,total+following/(1-x/(n+2))
    assert exp_bounds(F(197,100),20)[1]<F(7171,1000)<F(16*157,50*7)
    assert exp_bounds(F(46,100),5)[0]>F(11,7)
    H=sum((F(1,j) for j in range(1,101)),F())
    assert exp_bounds(H-F(57,100),50)[0]>101
    assert F(11,100)>(F(48,5)+F(46,100))/100


def verify_resultants():
    for n in range(2,301):
        C=fmpz_poly([3*(n-1),11*n-4,9*n-3,2*n])
        J=(fmpz_poly([-3,-2]+[0]*(n-3)+[1,3,1]) if n>=3
           else fmpz_poly([-3,-1,3,1]))
        delta=int(fmpz_poly(list(reversed(coeff(n)))).discriminant())
        even=int(n%2==0)
        numerator=(-1)**(n*(n+1)//2)*4**even*int(C.resultant(J))
        denominator=15*(5*n-2)**2*(n+2)**(2*even)
        assert numerator==denominator*delta
        D=len(coeff(n))-1
        assert (delta>0)==((-1)**((D-1)//2)>0)
        if even and n>=4:
            assert delta%3==(-1)**(n//2)%3
        elif not even:
            exponent=(n+1)//2 if n%3==2 else (n-1)//2
            assert delta%3==(-1)**exponent%3
        if n>=9 and n%8==1:
            assert delta%8==5


def verify_small_groups():
    # These are independent diagnostics, not part of the infinite proof.
    # They cover the Kummer defect at 6|u and two different sextic wreath
    # actions, as well as the irreducible prime-degree seed boundary.
    Y=symbols('Y')
    examples=[(2,2,2),(2,3,6),(2,4,8),(2,5,20),(2,6,6),
              (3,1,6),(3,2,48),(4,2,48),(5,1,120),(6,1,120)]
    for n,u,expected in examples:
        c=list(reversed(coeff(n)))
        f=Poly(sum(a*Y**(u*j) for j,a in enumerate(c)),Y)
        group,_=galois_group(f)
        assert group.order()==expected,(n,u,group.order(),expected)


if __name__=="__main__":
    records=[witness(n) for n in range(2,301)]
    for row in records:
        verify_record(row)
    verify_cutoff_constants()
    verify_resultants()
    verify_small_groups()
    dest=Path(__file__).with_name("offset11_frobenius.json")
    dest.write_text(json.dumps(records,indent=2)+"\n")
    print(f"Verified all n=2,...,300; maximum witness prime {max(r.get('q',0) for r in records)}")
    print("All reciprocal residuals have squarefree reduction modulo 3 in the finite bridge.")
    print("Independent Frobenius-gcd checks, rational cutoff comparisons, 299 cubic-resultant identities,")
    print("all stated discriminant congruences through n=300, and ten small Galois-group diagnostics passed.")
