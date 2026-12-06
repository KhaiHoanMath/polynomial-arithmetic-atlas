# Heun and Eulerian follow-up audit — 6 December 2026

## Result

I checked the generic Heun accessory, marked-eigenpolynomial and full-packet arguments in `proofs/30-guide.md`, including the odd-degree sign identity and the third-derivative deformation. **No mathematical defect was found in those arguments.** I also checked the two Euler–Frobenius projections, including the analytic real-root argument for large degree. Their all-degree claims are supported by the supplied proofs, provided their scope remains the independent-parameter function fields stated in the catalogue.

There is one concrete omission in the ordinary Eulerian arithmetic entry: the residual is also irreducible at every index \(n=2p-1\), for odd prime \(p\). A short independent Eisenstein proof is given in `eulerian_prime_families.md`. This does not settle the all-index conjecture or determine the full group in these infinite families. The same irreducibility addition transfers to the Fubini residual by the rational change of variable already in the companion.

The online report [*Six Infinite Irreducibility Families…*](https://mathematics.distributed.systems/problems/open-supercongruence-galois-frontiers.html) also records \(2p-1\) and further families, with a reported Lean verification. Its compilation has not been repeated here. The independent proof supplied for \(2p-1\) is sufficient without importing that report's other claims. The report's detailed historical attribution to Heidrich should not be repeated without checking his full paper.

## Heun: details that were checked

### Accessory values

For \(Q=x(x-1)(x-t)\), \(B=b_2x^2+b_1x+b_0\), and
\(\theta=n(n-1+b_2)\), the coefficients
\[
a_j=(j-n)(j+n-1+b_2),\quad
d_j=jb_1-(1+t)j(j-1),\quad
c_j=j(b_0+(j-1)t)
\]
correctly describe the tridiagonal operator matrix. At \(t=0\), \(b_0=\epsilon^2\), \(b_2=-2n\), diagonal similarity gives the symmetric tridiagonal matrix with off-diagonals \(\epsilon\sqrt{(j+1)a_j}\). Although the similarity degenerates at \(\epsilon=0\), its characteristic-polynomial identity extends there. Thus the argument legitimately studies its eigenvalue branches near the diagonal limit.

At \(b_1=2k+\epsilon w\), the adjacent collision has first-order discriminant \(w^2+4h_k^2\); all nonadjacent colliding pairs have first-order discriminant \((i-j)^2w^2\). The simple zero near \(w=2ih_k\ne0\) therefore isolates the adjacent transposition. The common labeling can be kept along paths avoiding the finite set of limiting crossing values. These transpositions generate \(S_{n+1}\) over algebraically closed constants.

### Marked root sets

The Jacobi degeneration is taken on a simple accessory branch. Its monic normalization can be obtained from a nonsingular coefficient minor even though the top-down recurrence denominators degenerate in that chart. The local Jacobi specializations \(\alpha=-j\) give actual \(j\)-cycles: the residual factor is simple and avoids the origin for positive \(\beta\), while the constant coefficient vanishes to order one. The cases \(j=n,n-1,2\) give \(S_n\), including separate elementary treatment of \(n=1,2\).

### Independent block actions and parity

At \(b_0=(1-k)t\), the coefficient \(c_k\) vanishes, the degree-at-least-\(k\) subspace is invariant, and precisely \(n-k+1\) eigenpolynomials acquire an exact \(k\)-fold root at the origin. The inverse-matrix cofactor connecting the last of the first \(k\) coefficient equations to the constant term is a nonzero product \(c_1\cdots c_{k-1}\). Consequently the constant term has valuation exactly one in the transverse parameter. This proves the claimed simultaneous \(k\)-cycles.

For \(k=n\), the cycle is supported on one block. Conjugation by the full induced \(S_n\) in its block stabilizer generates an isolated \(S_n\) for even \(n\), and an isolated \(A_n\) for odd \(n\). The latter is transitive even at \(n=3\). For odd \(n\), the \(k=n-1\) collision gives sign changes in exactly two blocks; their conjugates span all even-sum sign vectors. These arguments also rule out globally common roots between distinct eigenpolynomials.

The remaining upper bound for odd \(n\) is genuinely arithmetic, not just geometric. For
\[
D=\prod_\lambda\operatorname{disc}S_\lambda,
\]
all codimension-one zeros and poles are accounted for by finite residue divisors, merging singularities, and degree-loss divisors. Their relevant valuations are
\((k-1)(n-k+1)\), which are even for odd \(n\). The reversal at infinity gives the same parity because multiplying a degree-\(n\) form by a scalar changes its discriminant by a \((2n-2)\)-nd power. Thus \(D=ch^2\) for a rational constant \(c\).

The specialization \(Q=x^3-x\), \(B=3x^2-1\) is valid in the normalized family (\(t=-1\)). All finite residues equal one, so every eigenpolynomial has simple roots. Its even-dimensional real symmetric tridiagonal matrix has simple paired eigenvalues \(\lambda,-\lambda\), with no zero. The paired eigenpolynomials have equal discriminants. Selecting one discriminant from each pair gives a rational number because its value is unchanged by permuting pairs or reversing either pair. Therefore \(D\) specializes to a nonzero rational square, proving that \(c\) is square as well.

The odd-degree packet group is consequently exactly
\[
\left\{(\sigma_1,\ldots,\sigma_{n+1};\pi)
\in S_n^{n+1}\rtimes S_{n+1}:
\prod_i\operatorname{sgn}(\sigma_i)=1\right\}.
\]
The sign character here is the product of the signs inside the blocks; it is not the sign of the block permutation. The catalogue's distinction is correct.

### Higher order

Adding \(\epsilon x\,d^3/dx^3\) near \(b_0=-t+\eta\) changes the second coefficient equation by \(6\epsilon s_3\) and does not change the first. At the undeformed double-root branch,
\[
3t s_3=(\lambda-d_2)s_2.
\]
The discriminant of the local quadratic therefore has nonzero linear part proportional to
\[
\eta+\frac{\lambda-d_2}{t}\epsilon.
\]
Distinct accessory values give distinct tangent directions. Fixing sufficiently small nonzero \(\epsilon\) separates the branch points and yields a transposition supported on one block. Combined with the marked \(S_n\) action and accessory \(S_{n+1}\), this gives the full wreath product for every order at least three. The cases \(n=1,2\) already have it at order two. Derivatives above degree \(n\) simply add irrelevant independent parameters and cause no exception.

The argument for an unrestricted cubic at order two is also sound: the only possible new quadratic square class on descending from its root field is \(\operatorname{disc}(Q)\), but the discriminant norm is a unit at the generic cubic-discriminant divisor. It cannot have that odd valuation, so the internal-sign relation descends to the original coefficient field.

## Euler–Frobenius: details that were checked

The notation must continue to distinguish the Appell variable \(x\), the Eulerian variable \(z\), and a numerical specialization of either parameter.

For the Appell projection, the monic rescaling is Eisenstein at \(z=0\), and the fiber at \(z=1\) is Schur's truncated exponential. Both discriminant formulas are correct. In odd degree their ratio has square class \((n-1)!\), so they rule out a constant times a square. In even degree the odd order \(n-1\) of vanishing already does so. This proves the generic geometric and arithmetic \(S_n\), and justifies the Apostol and higher-order Appell consequences.

For the Eulerian projection, geometric irreducibility follows by primitivity in the other variable, and the degree-preserving Schur fiber gives arithmetic alternating containment. The finite discriminant witnesses then certify all degrees through 1500. In the subsequent analytic argument, I checked:

- the strict ordering of the sign-witness points across both joins;
- the two log-concave tail estimates and the separately handled index-zero term;
- the phase in the Fourier/pole expansion, which is exactly \((-1)^j\) at the chosen points;
- the bound on all remaining pole pairs and the exceptional exponential;
- the two Rouché disks and the additional positive root in odd degree.

The count is \(n-2\) negative real roots and one nonreal pair in even degree; in odd degree it is \(n-3\) negative real roots, one positive real root, and one nonreal pair. Thus every root counted is distinct, and the discriminant is negative. The positive discriminant at shift \(1/2\) rules out a constant times a square. No numerical approximation is needed in the proof once the elementary bounds are checked.

The rational-shape factor-degree restriction is also correct: at a prime with \(v_p(z)=e>0\), the constant term has valuation exactly \(e\), every other nonleading coefficient has valuation at least \(e\), and the Newton polygon has slope \(-e/n\). Reciprocity handles \(e<0\), and taking the least common multiple gives \(n/\gcd(n,h)\).

## Ordinary Eulerian status and references

The ordinary Eulerian row correctly leaves all-index irreducibility open and the full signed group partial. The finite bound \(3\le n\le420\) is stated as certificate-based, not as an all-index theorem. The newly noted \(2p-1\) family adds an infinite proved range without changing either status label.

The primary Sharma–Straus paper is accessible through the [Cambridge PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C8F1019355B9DAEDF0FC0F60677DEAC7/S0008439500070818a.pdf/div-class-title-on-the-irreducibility-of-a-class-of-euler-frobenius-polynomials-div.pdf): *Canadian Mathematical Bulletin* **17** (1974), 265–273, DOI [10.4153/CMB-1974-052-x](https://doi.org/10.4153/CMB-1974-052-x). Its Theorem 6 at \(r=1\) yields the ordinary prime-index case. The paper also considers a more general determinantal Euler–Frobenius family; those extra parameters must not be confused with the free-shift polynomial in the present catalogue.

Arnošt J. J. Heidrich, **On the factorization of Eulerian polynomials**, *Journal of Number Theory* **18** (1984), 157–168, DOI [10.1016/0022-314X(84)90050-7](https://doi.org/10.1016/0022-314X(84)90050-7), remains a relevant source. Its full text was not accessible in this audit, so the proposed added proof does not depend on an unverified theorem number in that article.

## Recommended changes

1. Preserve the Heun and free-parameter Euler–Frobenius mathematical statements and their exact fields.
2. In the ordinary Eulerian row, replace “\(n=p\) and \(n=p+1\)” by “\(n=p,p+1,2p-1\)” for odd prime \(p\), linking the new short proof.
3. Make the same addition to the Fubini row, whose splitting field is already identified with the ordinary Eulerian one.
4. Describe all-parameter group conclusions as proved in the companion; the classical definition papers by Shapiro–Tater and Janson should not be cited as though they state those exact group theorems.
5. Do not present the additional online Eulerian irreducibility families as independently verified here. They require a separate reading of the formal statements and/or a complete human proof.
