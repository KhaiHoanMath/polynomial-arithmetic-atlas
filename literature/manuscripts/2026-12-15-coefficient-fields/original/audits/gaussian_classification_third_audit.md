# Additional independent audit of the Gaussian classification

The proof in `research/round3/combinatorial/rudin_gaussian_classification.md`
passes this additional algebraic review. This is an audit, not a claim of
priority or a new original Partial-row completion.

1. At every even level the rational residual has odd degree. A rational
irreducible polynomial of odd degree cannot split over a quadratic field.
At an odd level the monic integral residual, if reducible over Q(i), has
exactly two monic conjugate factors in Z[i][X], so it equals U^2+V^2 with
U,V in Z[X]. No leading-coefficient normalization is missing: the odd-level
P polynomial is monic and the forced factor X+1 is monic.

2. The reversal convention is correct:
Q_k(X)=(-1)^k X^(2^k-1) P_k(-1/X). At an odd level P_k(-1)=0, so
Q_k'(1)=-P_k'(-1). The displayed constant
F_(2m+1)(-1)=2^m(4^(m+1)-1)/3 agrees at m=0 and solves the stated two-step
recurrence. Multiplication by 2^m leaves every odd-prime valuation intact.

3. The sum-of-two-squares obstruction is rigorous. If t=2^a u with u>1
odd, M=2^u-1 is 3 modulo 4 and is not divisible by 3. Therefore some prime
ell=3 modulo 4 has odd valuation in M. All other factors
2^(u*2^j)+1 are 2 modulo ell, so the same odd valuation survives in
(4^t-1)/3. Conversely, if t is a power of two, the quotient is a product
of Fermat-type sums of two squares; the proof only needs necessity.

4. I independently derived the mod-7 derivative recurrence. At level
2j+1 the multiplier is 4 and its derivative at X=5 is 3*4^j; at level
2j+2 the multiplier is 2 and its derivative is again 3*4^j. If
A(a)=[[1,a],[1,-a]] and D=[[0,1],[0,-1]], then

    T=A(2)A(4)=[[3,3],[6,5]],
    U=D A(4)+A(2) D=[[1,2],[6,0]].

With J=[[0,1],[0,6]], the relation 4JT-TJ=3U and
w_0-Jv_0=(5,2)^T give the exact variation-of-constants formula.
For j=4h+3, T^4=5I and the displayed T^3 vectors give
P_(8h+7)(5)=0 and P'_(8h+7)(5)=5^h(1+3*4^h).
The derivative vanishes exactly for h=2 modulo 3. For k=2^b-1 with b>=3,
h=2^(b-3)-1 is 0 or 1 modulo 3. This gives a simple root of the residual,
since X+1 evaluates to 6 modulo7. A polynomial U^2+V^2 over F_7 cannot
have a simple root, because -1 is nonsquare and both U and V must vanish.
This excludes the entire remaining infinite parameter set.

5. At k=3 the product of the two displayed cubics is exactly
(X^3-X^2+X)^2+1. Rational irreducibility of the degree-six residual
forces these two cubic factors to be irreducible over Q(i): a quadratic
scalar extension has at most two irreducible factors. The companion
transfer follows from the correct reversal identity.

6. Every identified noncyclotomic factor is non-Hermitian-reciprocal.
Otherwise it would divide both P_k and its ordinary reversal, or the
matching Q pair, contrary to the already proved reciprocal gcd. The
all-input-power phase theorem therefore applies to every factor,
including all four exceptional cubics. A hypothetical unit-circle root
would likewise force a common root of the factor and its Hermitian
reversal, hence self reciprocity by irreducibility.

7. The cyclotomic classification over Q(i) is exact: Phi_d stays
irreducible precisely when 4 does not divide d, and otherwise its two
irreducible factors are the two residue classes 1 and -1 modulo 4 among
primitive exponents. The compositum degree argument handles odd d and
d=2m with m odd as well as d divisible by 4. All input-power factors are
simple and disjoint by separability and preserved Bezout identities.

8. The normalized mate count follows from unique factorization into
one nonself reversal pair, or two at k=3. The endpoint equation forces
unit constant coefficients, so normalization changes only a Gaussian
unit and preserves autocorrelation. The forced self-reciprocal X+1 has
multiplicity exactly one in any mate. Thus the counts 1, 2, 4 and the all-r
descent do not omit nonunit scalar choices or repeated-factor choices.

No correction requested.
