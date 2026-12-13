# Final expanded saturated-cutoff and quadratic audit

Reviewed final source: ../qfamilies/krawtchouk_saturated_coprime_appendix.tex, titled “Saturated Krawtchouk cutoffs: all shifted powers in complete degree ranges.” This note supersedes the scope boundary in the earlier coprime-only audit.

Verdict: PASS. No correction is required.

## Mason obstruction and grid descent

The difference equation has the correct signs and falling-factorial derivation. A left endpoint of a chain of adjacent roots would be zero, contradicting the grid norm. A distance-two pair of multiple roots forces the affine middle coefficient and its derivative to vanish; at p=1/2 that coefficient is n/2, a contradiction. Hence the shifted terms are coprime. The extra linear factors cannot meet because Q(1) and Q(n-1) are nonzero. The included Wronskian proof of Mason is correct and gives (ell-3)deg R<=1, excluding ell>=5.

Endpoint valuations force any prime ratio obstruction to divide gcd(n,j). The odd-prime central extension splits by the stated Coxeter argument. The descended rational twist has orders divisible by ell at zero and one but order -1 modulo ell at infinity. Some other finite order is nonzero modulo ell; because Y-j is a unit at every point above it, all ramification indices are divisible by ell. This is exactly the forbidden perfect-power fiber. The separately written quadratic descent is valid, including its quartic fixed-block-sign argument.

## Higher m and exact intersections

Transposition subtraction and root-of-unity absorption exclude every non-diagonal relation modulo m. The diagonal module has size h0=gcd(m,n,j). The restricted kernel contains V0, and [V0,S_n]=V0 for n>=3 by the three-distinct-indices commutator. The n=2 case correctly uses unrestricted rotations because h0=1. Thus the normal inertia closure is exactly the total-rotation kernel.

For d=m/h0, a=(n-j)/h0, b=j/h0, gcd(d,a,b)=1. This gives the exact identities gcd(d,b,ra)=gcd(d,b,r) and gcd(d,a+b,ra)=gcd(d,a+b,r), proving both J/h0 intersection formulas. The scalar signs, D powers, product normalization, constant fields, and complete arithmetic actions all pass. The matching degree bounds exclude a hidden norm/sign coupling.

## Squarefree discriminants through degree ten

The cluster Puiseux bound is correct: a degree-s cluster contributes at least s-1 to the discriminant order. A perfect ell-th-power fiber therefore contributes at least n-n/ell, which is at least two for n>=3. The finite squarefree-discriminant criterion consequently excludes all prime ratio obstructions. The n=4, ell=2 branch condition is valid; the n=2 case remains the coprime-grid theorem.

I independently verified every stored finite certificate using audit_saturated_mod101.py. It reconstructs Q_n over F_101 from falling factorials, computes its raw discriminant by a Sylvester determinant at all 101 parameter values, and compares against the recorded primitive polynomial times its nonzero content. It separately checks the Bezout identities by integer convolution. All n=2,...,10 pass. Since every parameter degree is at most 90, these 101 evaluations certify the entire reduction polynomials. Nonzero leading coefficients and the Bezout identities prove characteristic-zero squarefreeness. The script uses sibling-relative paths for portability.

The final nongrid proof and all-shift corollary pass. The exact complete degree range is n<=10 or gcd(n,6)=1. More generally every nongrid shift and every interior shift with gcd(gcd(n,j),6)=1 are covered. The only retained saturated restrictions have n>10 and an interior common divisor divisible by two or three.

## Complete quadratic all-shift corollary

I independently checked the parent's proposed upgrade and wrote its full proof in Section 8.5 of complex_meixner_krawtchouk.tex. The parent then independently read the written corollary and returned PASS.

For B=1, the initial full wreath group follows from the order-one zero at p=0. Transformed powers are disjoint at p=1 unless a=-2. Direct powers have a private place c=-2/a unless a=-4/3. At that exception the local polynomial is A^2 X^(2m)-(2A/3)z X^m+(2/3)z+(4/9)z^2: Eisenstein gives a 2m-cycle with quotient image (1,1), while the other branch gives (0,1). Their normal closure is the whole wreath group. For B=-a-1, the order-one zero is at p=1 and the field is unramified at p=0 unless a=-2, proving disjointness for both covers.

The sole extra case is a=-2,B=1 under transformed powers. Its norm cover is Z^m=(2/A^2)c/(c-1)^2, so the exact intersection degree is J=gcd(m,2,r), and its scalar is 2D/A^2. The resulting G_J, exact constants, arithmetic action, and irreducibility are correct. Together with the distinguished-shift and nongrid theorems this completes every complex quadratic shift.
