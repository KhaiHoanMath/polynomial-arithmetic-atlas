"""Independent exact tests for all-exponent prime-power levels.

Requires python-flint. Finite tests supplement the uniform argument.
"""
from fractions import Fraction as F
from flint import fmpz_poly, nmod_poly

X = fmpz_poly([0,1])


def main():
    y = nmod_poly([0,1],2)
    g = y**6+y+1
    assert len(g.factor()[1])==1 and y**21%g==y**5+y**4+y**3+y+1
    assert len((y**18+y**3+1).factor()[1])==1
    assert F(3,40)**4 * 2**15 > 1
    assert (F(21,20)**4-1) > F(21,20)*F(3,40)
    assert F(21,20)*F(3,40) < F(2,25)
    assert F(21,20)/F(23,25) < F(6,5)
    for n,p in [(4,5),(6,7)]:
        # Raise both upper bounds to 2n to remove fractional exponents.
        positive = F(6,5*p)**(4*n)*F(21,10)**(2*n*(n-2))*F(2)**(2*(n-1)*(n-2*p))
        negative = F(6,5*p)**(n*n)*F(21,10)**(n*n*(n-2))*F(2)**(n*(n-1)*(n-2-p))
        assert max(positive,negative) < F(1,4)**(2*n)
    print("Exact norm inequalities and finite-field noncube verified.")
    count = 0
    for n in (4,6):
        for sign in (-1,1):
            for q in (2,3,5,7,11,13):
                for b in (3,5,6,7,9,10,11,12,14,15,21,30):
                    for level in (-q**b, q**b):
                        for d in (2,3,5,6,7,9,10,11,12,15):
                            f = X**(n*d)+sign*X**d-level
                            factors = f.factor()[1]
                            assert len(factors)==1 and factors[0][1]==1, (n,sign,q,b,d)
                            count += 1
    print("Verified",count,"factorizations with non-power-of-two exponents.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
