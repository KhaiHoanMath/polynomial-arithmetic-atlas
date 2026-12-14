# Third independent audit: rational shape substitutions and full wreath groups

Reviewed source: research/colored_cycle_section.md, 14 December 2026.

## Verdict

The complete statements and their proofs are mathematically correct. In particular:

- The Laguerre theorem holds for every fixed real shift \(B\geq0\), not merely \(B=0\).
- Genus case 2 handles arbitrary rotation data on the inertia generators whose block projections are \(j\)-cycles.
- The argument proves irreducibility and the full geometric group after **every** nonconstant rational parameter substitution.
- The arithmetic constants and semidirect-product action are exact.
- The degree-five example correctly shows that the common threshold \(n\geq6\) cannot be replaced uniformly by \(n\geq5\).

I found no substantive gap and did not need a numerical assumption. Two small wording clarifications are recommended below.

## 1. Genus theorem and independent conjugacy choices

The index lemma is valid in every transitive permutation representation, including a nonfaithful coset action. Factoring each cycle into a spanning tree of transpositions gives a connected graph, and hence at least \(N-1\) transpositions. The index is constant on each conjugacy class, so distinct branch generators may indeed be replaced independently by conjugates when demonstrating a generating collection. No product-one relation for these replacements is required for the index estimate.

For lengths \(n,n-1\), the specified block permutations generate \(S_n\); their quotient is a transposition and its conjugates connect the points. The corresponding powers in the colored group give the all-ones vector and the indicator of an \((n-1)\)-subset. Their difference is a unit rotation.

For lengths \(n-2,3,2\), the first and third block permutations generate \(S_{n-2}\). Conjugating a transposition incident to \(n-2\) by the 3-cycle links both extra points. The colored powers give indicators of a 2-subset and a 3-subset. Their \(S_n\)-conjugates, and subtraction of nested indicators, give every unit rotation. This is valid modulo every \(d\), including even \(d\) and \(3\mid d\).

The two collections use distinct branch points for every \(n\geq6\). For \(n\geq7\), the unused length-one rotation and the unused odd length-four block cycle normally generate the whole wreath group: the first normally generates the rotation subgroup, and the second has normal closure \(S_n\) in the quotient. Their indices cannot both vanish in a nontrivial coset action.

For \(n=6\), the signs of the prescribed block permutations multiply to \(-1\). Thus the true branch-cycle product-one relation forces an additional odd block permutation at another branch point. Its sign is unaffected by inversion or any change of inertia generator. Together with the unused length-one rotation, this again gives a positive extra index. The Riemann–Hurwitz bound is
\[
2g-2\geq-2N+2(N-1)+1=-1,
\]
and parity forces \(g\geq1\).

### Generalized case 2

A private pure rotation of order \(d\) need not have exponent \(1\), but its exponent is a unit modulo \(d\), so its powers supply a unit rotation. Each of the two generating collections therefore contains a unit rotation and projects onto \(S_n\). Conjugation inside that collection supplies every rotation and hence the full wreath group, irrespective of all the other color coordinates.

The third private rotation is unused by those two collections. Paired with the unused odd length-four projection, or the forced additional odd projection when \(n=6\), it supplies the final positive index exactly as claimed.

For \(d=1\), the private rotations are identities and may be unramified; the generation arguments reduce to the \(S_n\) projections, and the extra odd generator still has positive index. Thus no exception at \(d=1\) has been omitted.

Finally, the intersection with \(\mathbb C(t)\) under \(z=R(t)\) is rational by Lüroth. The genus result forces it to be the base field. Since the seed extension is Galois, this proves linear disjointness and exact preservation of its group.

## 2. Laguerre with \(B\geq0\)

The identity at \(\alpha=-j\), the simple parameter zero of the constant term, and ordinary-point uniqueness for the differential equation establish the stated local ramification. The leading coefficient of the Laguerre polynomial is constant, so finite branch points arise only from repeated finite roots. A repeated root can occur only at \(Y=0\); therefore the finite branch locus is contained in \(-2,\ldots,-n\).

At \(B=0\), the local \(j\)-root cluster gives a single \(jd\)-cycle, with no rotations on inactive blocks. The \(n\)-cycle, \((n-1)\)-cycle and transposition in the block quotient give \(S_n\); a private one-block rotation gives the full rotation kernel.

For \(B>0\), the normalization
\[
n!L_n^\alpha(B)=C_n(\alpha+n;B)
\]
agrees with the stated monic Charlier polynomial. Multiplying its two exponential generating functions and taking expectation under the Poisson measure gives \(e^{Buv}\), hence the exact norm \(n!B^n\) and orthogonality. The usual sign-change argument gives \(n\) distinct roots in \((0,\infty)\); zero is excluded also by \(C_n(0;B)=(-B)^n\).

The only possible nonprivate zeros are the integer Charlier roots
\[
x=1,\ldots,n-2,
\]
corresponding to the branch parameters \(\alpha=-j\), \(2\leq j\leq n-1\). The endpoint \(\alpha=-n\) would correspond to \(x=0\), which is not a root, while \(\alpha=-1\) is unramified and therefore is private.

If two adjacent positive integers were both Charlier roots, evaluating
\[
BC_n(x+1;B)+xC_n(x-1;B)-(x+B-n)C_n(x;B)=0
\]
at the lower one would force the preceding integer to be a root. Iteration reaches zero, a contradiction. Thus at most \(\lceil(n-2)/2\rceil\) of the \(n\) zeros are nonprivate, leaving
\[
n-\lceil(n-2)/2\rceil=\lfloor n/2\rfloor+1\geq4
\]
private zeros. This counts all possibilities and is uniform over every real \(B>0\).

At a private zero, the partial derivative in the parameter is nonzero by the simplicity of the Charlier root, and the derivative in \(Y\) is nonzero by the Laguerre differential equation at \(Y=B>0\). The implicit root crosses \(B\) with multiplicity one, giving a pure one-block rotation after the substitution \(Y=B+cX^d\). At nonprivate branch parameters, extra rotations on inactive blocks do not alter the required \(j\)-cycle block projection. Thus genus case 2 applies exactly.

## 3. Jacobi and the exact singular factor

The exclusion on \(\alpha\) is equivalent to excluding \(A=0,-1,\ldots,3-2n\). It implies that every hypergeometric denominator \((A)_k\) for \(k\leq n\), and the prefactor \((A)_n/n!\), is nonzero.

At \(T=-k\), the finite polynomial has degree exactly \(k\) and constant term one. Ordinary-point uniqueness excludes repeated roots away from \(0,1\). At one, a root of multiplicity \(r\geq2\) forces
\[
r=A+n+k.
\]
The range \(2\leq r\leq k\leq n-1\) places \(A\) in the excluded set, so every finite root is simple and nonzero. A simple root at one is harmless and has not accidentally been excluded by the proof.

Every coefficient above degree \(k\) vanishes to parameter order one, including the leading coefficient. Reversal gives the required single Newton segment of horizontal length \(n-k\), hence the pole cluster. After \(Y=cX^d\), this gives a single \((n-k)d\)-cycle. Inverting an inertia generator changes total color \(-1\) to \(+1\) without changing any coset index.

The negative-integer-shape identity has the correct scalar
\[
\frac{(n-s)!}{n!}(\beta+n-s+1)_s,
\]
and substitution gives the asserted \((-c)^s\) factor. Since \(R\) is nonconstant, the scalar does not vanish identically. The moving Jacobi factor at \(X=0\) is nonzero, so the zero factor has **exactly** multiplicity \(ds\). The separate residual-degree-zero statement is correct, and residual degrees 1 through 5 are explicitly outside the asserted result.

## 4. Bessel transfer, irreducibility and constants

Expanding the Laguerre polynomial and setting \(k=n-j\) verifies
\[
y_n(Y;a,b)=(-1)^nn!(Y/b)^nL_n^{1-2n-a}(b/Y).
\]
All roots are nonzero because \(y_n(0;a,b)=1\). Reversal therefore identifies both the splitting field and the root action with the asserted Laguerre substitution.

In all three families the full geometric wreath action is transitive on \(nd\) roots. This proves irreducibility after each rational base change, rather than merely identifying the group of a potentially reducible polynomial.

Let \(M/k(t)\) be the arithmetic splitting field, and let
\[
K_0=M\cap\overline{k}
\]
be its algebraic constant field. Ratios of roots in a block put \(\zeta_d\) in \(M\). Every arithmetic automorphism has one common cyclotomic multiplier, a block permutation, and a rotation vector, giving the stated upper bound
\[
[M:k(t)]\leq d^n n!\,[k(\zeta_d):k].
\]
The geometric degree gives the lower bound
\[
[M:k(t)]\geq d^n n!\,[K_0:k]
\geq d^n n!\,[k(\zeta_d):k].
\]
Equality proves simultaneously that \(K_0=k(\zeta_d)\) and that every allowed affine permutation occurs. Hence the exact semidirect-product statement, including its splitting, follows from the action and order, without an unsupported abstract splitting assumption.

**Wording clarification:** replace “\(k\) containing all the fixed coefficients” by “\(k\) containing every fixed parameter and all coefficients of \(R(t)\).” Also preface the \(\mathbb Q(t)\) formula by “when these coefficients are rational.” The existing wording can be read this way, but the explicit version prevents a field-of-definition ambiguity.

## 5. Degree-five boundary

The Laguerre discriminant product gives squareclass
\[
15(\alpha+2)(\alpha+4).
\]
For \(R(t)=-2+30/(t^2-15)\),
\[
R(t)+2=\frac{30}{t^2-15},\qquad
R(t)+4=\frac{2t^2}{t^2-15}.
\]
Their product times 15 is \((30t/(t^2-15))^2\). The discriminant is nonzero as a rational function, and its squareclass is trivial. Thus the generic group is contained in \(A_5\), which is sufficient to contradict a uniform \(S_5\) statement. No irreducibility claim for this example is needed.

## Sources checked during this audit

The Charlier difference equation was matched against NIST DLMF §18.22, equation (18.22.12) and Table 18.22.2. The normalization difference between the DLMF polynomial and the monic polynomial in the proof is a nonzero scalar and leaves that equation unchanged.

Hajir–Wong's primary text was opened at [Numdam](https://www.numdam.org/item/10.5802/aif.2208.pdf). Lemma 14 supplies genus \(\lfloor(n-2)/4\rfloor\) for the discriminant quadratic field; Proposition 5(a) gives genus greater than one for the other maximal-subgroup fields when \(n\geq6\). These statements support the attribution of the unpowered arbitrary-rational-substitution consequence. They are not used to replace any step of the new direct wreath-group argument.

