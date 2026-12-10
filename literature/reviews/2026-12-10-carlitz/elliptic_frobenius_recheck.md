# Independent recheck: Frobenius–Euler cubic and elliptic all-level proofs

**Verdict: pass in the stated scopes.** This adversarial rereading found no missing global descent class, incorrect even-torsion normalization, unsupported independence assertion at level 72, or error in the composite-level actions and quadratic-twist conclusion. No source correction is required by this review.

This is a mathematical audit of the two HTML chapters, supplemented by rerunning their reviewed exact verifiers. It is not a claim that finite tests replace their infinite arguments, and it does not extend either theorem beyond the parameters stated in the chapters. The repository sources and certificate files were not edited.

## 1. Reviewed material and verification record

All repository paths below are relative to `atlas-review-2026-12-10/repo`.

| Chapter | HTML source | Standard-library verifier | Certificate input |
|---|---|---|---|
| Rational-shape cubic | `content/named-updates/2026-12-10-important/frobenius-cubic-complete.html` | `scripts/check_frobenius_cubic_complete.py` | `content/named-updates/2026-12-10-important/frobenius-cubic-certificates.json` |
| Elliptic division and modular polynomials | `content/named-updates/2026-12-10-important/elliptic-all-levels.html` | `scripts/check_elliptic_all_levels.py` | `content/named-updates/2026-12-10-important/elliptic-all-levels-certificates.json` |

Both scripts were read before execution. They use the Python standard library, read their local JSON certificates, and perform exact integer, rational, polynomial, finite-field, or finite-group operations. They do not obtain a rank or Galois group from a remote service. Successful terminal output is preserved in:

- `frobenius_cubic_recheck.txt`;
- `elliptic_all_levels_recheck.txt`.

The cubic verifier passed the affine transformation, discriminant and halving identities; all 33 potential integral-basis obstructions; all 405 bounded unit candidates; the four norm-square classes; the three derived covering systems and nine primitive parity rows; and the good-reduction counts and rational order-three point.

The elliptic verifier passed 34,436 matrix-conjugation cases, two full special-linear generation checks, 84 supported-inertia checks, all 80 relative mod-five Frobenius generation cases, 16 point counts, both uniform two-division obstructions, both noncube identities, six division-polynomial/resolvent checks, six valuation examples, four degree/group-order examples, and 99 whole-division degree checks. These finite checks support the explicit constructions; the arguments below supply their all-parameter and all-level scope.

## 2. Frobenius–Euler: completeness of the rational-shape classification

### 2.1 The reduction loses no finite rational parameter

For every defined shape $u\ne1$, the rational affine change $z=(1-u)x-1$ identifies the cubic with

\[
P_u(z)=z^3+3uz-u(1+u).
\]

A rational root produces $v=2u+1-3z$, followed by $X=4z+3$, $Y=4v$, on

\[
E:\quad Y^2=X^3-51X+142.
\]

The displayed inverse substitutions recover $z,v,u$ from every finite rational point. Their denominators are nonzero fixed integers. Thus there is no exceptional denominator or missed rational-shape branch. The point at infinity is correctly excluded from this inverse affine correspondence.

### 2.2 The number-field calculation exhausts the global classes

The auxiliary cubic is $K=\mathbb Q(\theta)$, with $\theta^3+3\theta+2=0$, and $\alpha=-6+2\theta-3\theta^2$. Its two polynomial discriminants, $-216$ and $-13824$, have support exactly at 2 and 3.

The proof of $\mathcal O_K=\mathbb Z[\theta]$ is sufficient: a prime dividing the order index must be 2 or 3 and would yield a nonintegral residue-class representative whose division by that prime is integral. Testing trace, second symmetric coefficient, and norm excludes all $2^3-1+3^3-1=33$ possibilities. The existence of such a representative follows from a nonzero element of prime order in the finite quotient of the maximal order by the given order; no maximal-order computation is assumed.

Minkowski's bound is strictly below 5. The two primes of norm 2 and the prime of norm 3 are principal, witnessed respectively by $\theta$, $\theta+1$, and $\theta^2-\theta+3$, whose norms are $-2,2,3$. There is no prime of norm 4, because the factorization modulo 2 has only degree-one residue factors. Every integral ideal of norm at most 4 is consequently principal. This proves class number one, including the possible norm-four composite ideals.

The unit calculation is also global. The known unit $U=1+\theta-\theta^2\in(1/25,1/16)$ can normalize the positive real embedding of **any** unit into $[U,1)$; this normalization does not assume that $U$ is fundamental. The norm is then $+1$, and the complex embeddings have absolute value less than 5. The displayed embedding estimates bound the integral coordinates by $|a|,|b|\le4$, $|c|\le2$. The exact 405-case norm calculation leaves only $1,U$, and the half-open normalization interval excludes 1. Therefore all units are $\pm U^j$. This is the essential bridge from the finite enumeration to the full unit group.

### 2.3 The descent map and its kernel are proved, not assumed

The map $\delta(P)=[X-\alpha]$, with $\delta(O)=1$, is a homomorphism by the chord-and-tangent intersection identity, including vertical lines and repeated intersections. There is no rational point with $Y=0$, since the cubic defining $\alpha$ is irreducible.

If $X-\alpha=\gamma^2$, the three conjugates $r_i$ of $\gamma$ can be given common sign so that $r_1r_2r_3=-Y$. Their elementary symmetric sums are rational. The chapter's explicit point

\[
Q=(X+s_2,-Y-s_1s_2)
\]

lies on $E$, and its tangent of slope $-s_1$ gives $2Q=P$. The sign is consistent. The tangent denominator cannot vanish at this rational $Q$, because that would produce rational two-torsion. Together with the homomorphism property this proves exactly $\ker\delta=2E(\mathbb Q)$.

For a prime outside 2 and 3, negative valuation of $X$ is even by the curve equation. For nonnegative valuation, the complementary factor in

\[
Y^2=(X-\alpha)(X^2+\alpha X+\alpha^2-51)
\]

is a unit wherever the first factor vanishes: it reduces to the derivative $3\alpha^2-51$, whose norm has no prime support outside 2 and 3. This justifies even valuations at every other prime ideal. It does not require the order $\mathbb Z[\alpha]$ itself to be maximal.

Class number one, the full unit group, and the three supported prime generators now exhaust all square classes. The rational norm-square condition reduces them to exactly $1,A,U,AU$, where $A=-\theta(\theta+1)$. No hidden ideal-class or unit contribution remains.

For each nontrivial class, clearing the coordinates of $\gamma$ gives a primitive integral quadruple $(a,b,c,w)$. Every mixed coefficient of the resulting quadratic forms is even, so the forms modulo 4 depend only on these four parities. The nine listed rows exhaust the nonzero parity vectors satisfying both equations modulo 2, and each fails at least one equation modulo 4. This proves the obstruction for arbitrary denominators, rather than for a bounded point search.

### 2.4 Global point completeness and the group conclusion

The resulting equality $E(\mathbb Q)/2E(\mathbb Q)=0$, together with Mordell–Weil finite generation, forces rank zero and odd torsion. This is the explicit global finiteness input. Good reduction at 5, with three points, bounds all prime-to-five torsion by 3. Good reduction at 7, with nine points, then excludes a possible five-primary part. Hence rational torsion has order dividing 3. The point $(3,4)$ has exact order 3, completing the rational point set without analytic rank, BSD, or database point-completeness input.

The two finite rational points yield precisely $u=0,-1$. For the remaining rational shapes, the discriminant square class is $-3(u^2+6u+1)$. Writing $u=a/b$ in lowest terms, a putative square gives an integral equation $w^2=-3(a^2+6ab+b^2)$; reduction after division by 3 forces both $a,b$ divisible by 3. Thus the discriminant is nonsquare, and the irreducible cubic has group $S_3$.

The boundary cases are correct and complete: $u=0$ has a triple rational root and trivial splitting group; $u=-1$ has one rational root and a quadratic factor with group $C_2$; $u=1$ is undefined in the stated normalization. The theorem concerns degree three for all rational shapes, not all degrees of the Frobenius–Euler family.

## 3. Elliptic proof: the all-level step and its exact scope

### 3.1 The parameter families supply the required valuations

The final families are $y^2+y=x^3-x+3t$ and $y^2+y=x^3+x^2+3t$, for every integer $t$, with the two additional displayed seeds. Their discriminants are nonzero, congruent to 5 modulo 8, and prime to 3. Every bad prime is greater than 3 and has multiplicative reduction, since $c_4$ is a unit there. The given models are minimal at these bad primes, so the valuations used in the Tate calculation are the minimal discriminant valuations.

The nonsquare and noncube arguments give, respectively, a bad prime with odd valuation and a bad prime with valuation prime to 3. These primes need not be distinct. In particular, the proof does not require a squarefree discriminant or a valuation-one prime for every member of the infinite families. The explicitly included nonsquarefree example is compatible with the argument.

The small-prime images and the hypotheses of the stated Serre proposition have already been checked in the parent review. This recheck also verified the two-division obstruction modulo 8, the parity-dependent counts at 2, the counts at 3, and the elementary mod-five projective argument. Both signs of the Frobenius trace at 2 are included in the finite verification.

### 3.2 Level 72 is a joint-image proof

For multiplicative reduction at $q>3$, the Tate description at level $n$ prime to $q$ gives inertia $U(ma)$, where $m=v_q(\Delta_{\min})$ and $a\in\mathbb Z/n\mathbb Z$. Prime-to-$q$ roots of units and roots of unity are available over the maximal unramified extension. A nonsplit multiplicative curve introduces only an unramified quadratic twist, which has no effect on inertia.

At level $72=8\cdot9$, ninth powers of inertia at an odd-valuation prime give the full upper-unipotent subgroup supported on the factor modulo 8. Eighth powers at a prime of valuation prime to 3 give the full upper-unipotent subgroup supported on the factor modulo 9. Raising to these powers kills the other factor even when the two inertia bases differ. Tate bases may then be chosen independently in the two Chinese-remainder components.

Full mod-two and mod-three images provide elements moving the corresponding fixed lines. The chapter's conjugation formula produces the full **supported** lower-unipotent subgroup in each component. Conjugating a subgroup that is identity in the other component preserves that support. Elementary matrices then generate the supported $\mathrm{SL}_2(\mathbb Z/8\mathbb Z)$ and $\mathrm{SL}_2(\mathbb Z/9\mathbb Z)$, hence their full product. Cyclotomic determinant surjectivity completes $\mathrm{GL}_2(\mathbb Z/72\mathbb Z)$.

This addresses the genuine possible entanglement problem: full separate projections alone would not suffice, but the proof does not make that inference. Jones's Lemma 5 applies after this joint image and all prime images have been proved full.

### 3.3 Composite levels and the index-two character

Let $d$ be the signed squarefree part of the discriminant. Since $d\equiv5\pmod8$ and $3\nmid d$, it is a fundamental discriminant, with character conductor $|d|$ and Serre level $M=2|d|$. The finite-level image is full unless $M\mid N$. When $M\mid N$, it is exactly the kernel of

\[
\lambda(g)=\epsilon(g\bmod2)\chi_d(\det g).
\]

The projection statement correctly uses the complete conductor: if a component of $M$ is missing from $N$, a lift can change the character through that missing component without altering the reduction modulo $N$. It remains valid when $N$ has arbitrarily high prime powers.

The index-two subgroup is transitive on primitive vectors. A primitive vector over $\mathbb Z/N\mathbb Z$ extends to a basis even when neither coordinate is individually a unit. If an arbitrary transporter has negative character, right multiplication by $U(1)$ fixes its image of $e_1$ and changes the character. Therefore the same subgroup is transitive on opposite pairs and primitive cyclic lines.

On primitive abscissas the kernel is exactly the **single global** scalar pair $\{I,-I\}$, for $N\ge3$. Images of $e_1,e_2,e_1+e_2$ prove this over the whole residue ring, not merely separately at prime-power components. Independent Chinese-remainder signs would generally move the global opposite pair and are not in the kernel. At $N=2$, the scalar-sign kernel collapses to the identity, and the chapter treats that cubic separately.

On primitive cyclic lines the kernel is the full scalar-unit subgroup. Every such scalar lies in the index-two image because its determinant is a square and its mod-two reduction is the identity. Different cyclic subgroups have different quotient $j$-invariants: for a non-CM source, the homomorphism group to an isogenous curve is free of rank one, so equal-degree isogenies with isomorphic targets differ by sign and have equal kernels. Thus the modular specialization is separable at composite levels as well.

### 3.4 Even torsion and whole division polynomials

The normalization in the chapter is correct:

\[
B_{E,N}=\begin{cases}\psi_N/N,&N\text{ odd},\\
\psi_N\psi_2/(2N),&N\text{ even}.
\end{cases}
\]

For even $N$, write $\psi_N=\psi_2 f_N(x)$. The polynomial $f_N$ has leading coefficient $N/2$ and degree $(N^2-4)/2$, while $\psi_2^2=4x^3+b_2x^2+2b_4x+b_6$. The product above is therefore monic of degree $(N^2+2)/2$. Its three two-torsion abscissas occur once; the other nonzero torsion points occur in opposite pairs. Dividing by $\psi_2$ instead would omit the two-torsion roots, but that is not the formula used here. At $N=2$ the expression becomes the correct monic cubic $\psi_2^2/4$.

The exact-order factorization $B_{E,N}=\prod_{d\mid N,\ d>1}F_{E,d}$ has disjoint root sets and accounts for every nonzero torsion point. The primitive factor detects the same global-sign kernel as the whole polynomial, so their splitting fields agree. Consequently the whole polynomial is irreducible exactly at prime $N$, as stated.

### 3.5 Quadratic twists

A quadratic twist changes the torsion representation by a scalar character with values $\{\pm I\}$. This character disappears in both polynomial actions. Equivalently, the isomorphism after passage to short Weierstrass form changes the $x$-coordinate by a nonzero rational scaling, and in general coordinates by a rational affine change. Primitive abscissa splitting fields therefore agree, while the modular specialization is literally unchanged because $j$ is unchanged. The discriminant square class is also unchanged.

The proof appropriately extends the **polynomial conclusions** to twists; it does not assert that every twist is semistable or that the full unquotiented adelic representation remains the same Serre subgroup. This qualification should remain explicit in any shortened website summary.

## 4. Primary-source checks and dependencies

The following exact source locations were reopened during this recheck:

- [Milne, *Algebraic Number Theory*, version 3.08](https://www.jmilne.org/math/CourseNotes/ANT.pdf), Theorem 4.3, printed p. 70: the Minkowski ideal-class bound used for the cubic field.
- [Stoll, *Descent on elliptic curves*](https://www.mathe2.uni-bayreuth.de/stoll/talks/short-course-descent.pdf), §1, printed p. 2, and §1.1: finite generation and the Kummer-map framework. The chapter supplies its own explicit kernel and halving calculation.
- [Darmon–Diamond–Taylor, *Fermat's Last Theorem*, author version dated 24 May 2000](https://wstein.org/edu/Fall2003/252/references/darmon-diamond-taylor/Darmon-Diamond-Taylor-Fermats_Last_Theorem.pdf), §2.2, Proposition 2.12, printed pp. 57–58: the multiplicative Tate representation, including the unramified character in the nonsplit case.
- [Jones, *Almost all elliptic curves are Serre curves*](https://homepages.math.uic.edu/~ncjones/almostall.pdf), *Trans. AMS* 362 (2010), Lemma 5, printed p. 1550, and §5.3, equation (27), printed pp. 1564–1565: the level-72 criterion and precise all-level projection formula.
- [Sutherland, 18.783 Lecture 5, Fall 2025](https://math.mit.edu/classes/18.783/2025/LectureNotes5.pdf), Lemma 5.22 and Theorem 5.25: division-polynomial leading terms and separability of multiplication in characteristic zero.

Serre's Proposition 21 and its small-prime hypotheses were independently checked in the parent audit; this focused recheck did not replace that source audit with a secondary summary. No database rank, class-group, unit-group, or torsion-image assertion is needed for the two proofs reviewed here.

## 5. Publication recommendations

No mathematical repair is required. Preserve the following distinctions when polishing:

1. The Frobenius–Euler completion is all rational shapes **in degree three**; higher-degree arithmetic remains a separate question.
2. The cubic's bounded unit enumeration is exhaustive only because its preceding embedding bounds have been proved; retain that argument and the explicit parity obstruction.
3. For elliptic polynomials, distinguish primitive exact-order factors from the generally reducible whole division polynomial.
4. Keep the even-$N$ normalization, the special $N=2$ case, the global-sign kernel, and the mixed-level quadratic correction.
5. State the twist result through the two quotient actions and their splitting fields, without silently strengthening it to an assertion about full torsion representations of twists.

The chapters as reviewed already maintain these distinctions. Their finite certificates are reproducible, and the all-parameter conclusions rest on complete mathematical reductions to those finite inputs.
