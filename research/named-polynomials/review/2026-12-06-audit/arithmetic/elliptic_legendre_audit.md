# Elliptic and Legendre division-polynomial audit

Audit date: 6 December 2026. Scope: `proofs/19-modular.md`, the elliptic and Legendre sections of `proofs/40-moduli.md`, their catalogue rows, and the generic elliptic input to the Lattès dynatomic section. This is an independent review of the private archive, not a claim of peer review or publication.

## Findings requiring an edit

### 1. The unversioned Bourdon–Genao reference has the wrong locator

The currently served manuscript is Abbey Bourdon and Tyler Genao, *Uniform polynomial bounds on torsion from rational geometric isogeny classes*, arXiv:2409.08214v2, 5 March 2025, 11 pages. **Proposition 4, printed page 4**, gives the required maximal degree on $X_1(\ell^k)$. This version has no Corollary 5; its next result is Proposition 5, a different mixed-level bound. Thus the references to “Proposition 4 and Corollary 5” and the sentence directly invoking Corollary 5 should be corrected. The mathematics survives without an additional theorem.

Primary manuscript: <https://arxiv.org/pdf/2409.08214v2>.

Suggested replacement for the second sentence of the paragraph on specialized classical modular polynomials:

> Bourdon–Genao's Proposition 4 gives degree $\ell^{2k-2}(\ell^2-1)/2$ for every point $[E,P]$ on $X_1(\ell^k)$. Forgetting the generator has degree $\varphi(\ell^k)/2$, so the orbit of the cyclic subgroup $\langle P\rangle$ has size at least $\ell^{k-1}(\ell+1)$, the total number of such subgroups. Hence all cyclic kernels form one orbit.

For complete precision, the field degree inequality used here is

\[
[\mathbb Q([E,\langle P\rangle]):\mathbb Q]
\geq
\frac{[\mathbb Q([E,P]):\mathbb Q]}{\varphi(\ell^k)/2}
=\ell^{k-1}(\ell+1).
\]

Since $E/\mathbb Q$ is non-CM, its geometric automorphism group is exactly the two signs, so the residue field of $[E,P]$ is $\mathbb Q(x(P))$. This also verifies the primitive division-polynomial argument already present in the notes. The subsequent argument that distinct kernels have distinct target $j$-invariants is correct: the geometric Hom group of two isogenous non-CM elliptic curves is free of rank one, and two isogenies of equal degree differ only by sign.

Affected catalogue IDs:

- `classical-modular-polynomials-at-rational-non-cm-j-invariants`;
- `primitive-elliptic-division-polynomials-at-prime-powers`.

Replace both source labels by “Bourdon–Genao, arXiv:2409.08214v2, Proposition 4 (p. 4); cyclic-kernel degree follows by forgetting the generator.” The primitive-division row may omit the last clause. In `proofs/19-modular.md`, replace both the direct Corollary 5 attribution and the grouped reference label.

### 2. Make the Legendre monodromy locator exact

Corvaja–Tsimerman–Zannier, *Finite Orbits in Surfaces with a Double Elliptic Fibration and torsion values of sections*, DOI 10.5802/aif.3783, is an online-first, 38-page article, first published 26 March 2026. The matrices occur on **printed page 10, §2.1, in the paragraph immediately after equation (2.1)**. Equation (2.1) itself lists the two periods.

Primary journal PDF: <https://aif.centre-mersenne.org/item/10.5802/aif.3783.pdf>.

The source prints the upper and lower unipotents with both off-diagonal entries $2$. Replacing the lower generator by its inverse gives the entry $-2$ used in the proof notes, with no change of generated group. Thus this is a locator/convention clarification, not a correction to any group calculation. The freely generated monodromy subgroup must be distinguished from the principal congruence subgroup $\Gamma(2)$: adjoining $-I$ gives $\Gamma(2)$, which is all that the action on abscissae needs. The notes already make this essential distinction correctly.

Suggested source locator in both relevant rows and the chapter: “§2.1, p. 10, paragraph following equation (2.1).” The older arXiv:2302.00859v2 has different organization and does not contain this paragraph, so substituting its URL while retaining this locator would be incorrect.

### 3. Correct the prime-division outcome filter

The row `elliptic-division-polynomials-at-a-prime` has object “an odd prime $\ell$” but proves uniform irreducibility only for $\ell>37$, supplying a transitivity criterion at the remaining primes. Its outcome should be **Factorization criterion**, preserving the stated full-prime scope. The `irStatus: Proved` is appropriate for that criterion; `gStatus: Partial` correctly reflects the unresolved full-linear versus nonsplit-normalizer possibility above 37.

## Legendre family: the all-level groups and factor kernels are correct

Let $R=\mathbb Z/N$, $N\ge3$, and

\[
H_N=
\begin{cases}
\operatorname{GL}_2(R),&N\text{ odd},\\
\ker(\operatorname{GL}_2(R)\to\operatorname{GL}_2(\mathbb F_2)),&N\text{ even}.
\end{cases}
\]

The stated arithmetic group on all exact-order abscissae is $H_N/\{\pm I\}$; the geometric group is $(H_N\cap\operatorname{SL}_2(R))/\{\pm I\}$.

Here are the delicate steps checked separately.

1. The two integral unipotents, together with $-I$, generate $\Gamma(2)$. Surjectivity of reduction from $\operatorname{SL}_2(\mathbb Z)$ at modulus $\operatorname{lcm}(2,N)$ gives the claimed geometric action after quotienting by sign, including even $N$. It is unnecessary, and would in general be incorrect, to assert that the full geometric action on torsion points contains $-I$ before taking this quotient.

2. The rational two-torsion bounds the arithmetic image by $H_N/\{\pm I\}$. Its determinant is the cyclotomic character and is surjective over $\mathbb Q(\lambda)$. Since the determinant-one kernel is already the whole geometric group, the bound is attained. This does not rely on an unjustified identification of arithmetic and geometric monodromy.

3. At odd $N$, determinant-one matrices act transitively on primitive columns. At even $N$, they act transitively on each of the three nonzero parity classes: complete each of two primitive columns of the same parity to a determinant-one basis and adjust the second columns to have the same parity. Therefore there are exactly three irreducible factors, each of degree $J_2(N)/6$, over both constant fields.

4. For a parity block represented by $e_1$, the kernel on that individual block can exceed the common sign kernel. If $4\mid N$, use the common sign to normalize $Ae_1=e_1$. Then

\[
A=\begin{pmatrix}1&b\\0&d\end{pmatrix},\qquad
b\equiv0\pmod2,\quad d\equiv1\pmod2.
\]

Applying $A$ to $e_1+2e_2$ forces the positive sign, because its first coordinate is $1\pmod4$. Thus $2b=2(d-1)=0$ modulo $N$. Conversely these equations fix every primitive vector in this parity block. After quotienting by common sign the arithmetic kernel is explicitly

\[
K_N=\left\{\left[
\begin{pmatrix}1&\epsilon N/2\\0&1+\delta N/2\end{pmatrix}
\right]:\epsilon,\delta\in\{0,1\}\right\},
\]

of order four. The geometric kernel consists of the two elements with $\delta=0$. The exact individual-factor groups are therefore $(H_N/\{\pm I\})/K_N$ and the corresponding determinant-one quotient by its order-two kernel. This works when $N$ has odd prime factors as well as at powers of two.

5. If $N=2m$ with $m>1$ odd, the Chinese remainder theorem identifies each parity block with the primitive columns modulo $m$, up to sign. Its action is faithful after dividing by the global signs. No extra factor kernel remains.

The $N=4$ example is a useful independent check. Its three quadratic factors split over

\[
\mathbb Q(\lambda,\sqrt\lambda,\sqrt{1-\lambda},i),
\]

giving $C_2^3$ arithmetically and $C_2^2$ geometrically; each individual factor has group $C_2$.

## Finite fields: the index classification and mixed-level criterion are correct

For $p\nmid N$, the root set is the primitive vectors in $(\mathbb Z/N)^2$ modulo a single common sign. The action kernel of $\operatorname{GL}_2(\mathbb Z/N)$ on this set is exactly $\{\pm I\}$, as follows by testing $e_1,e_2,e_1+e_2$. Consequently the stated cyclic splitting-group order is correct for every $N$, including $N=2$.

The classification of irreducible indices as a prime, 4 or 6 survives the following boundary and lifting checks.

- At a prime, any invariant line prevents transitivity. In the irreducible quadratic case a Frobenius eigenvalue $\alpha$ acts on $\mathbb F_{\ell^2}^{\times}/\{\pm1\}$. For odd $\ell$, its quotient order $M=(\ell^2-1)/2$ is even. If $\alpha$ generates the quotient, its exponent is coprime to $M$, hence also to $2M$; so $\alpha$ must be primitive in the full multiplicative group. At $\ell=2$, signs coincide and the same primitive-quadratic criterion applies directly.

- At $N=4$, odd trace forces an irreducible quadratic modulo 2. The ring $(\mathbb Z/4)[A]$ has 12 units, acting regularly on primitive vectors. Cayley–Hamilton gives $A^3=(t^2-Q)A-tQI$. Its sign class is nontrivial exactly for $Q\equiv3\pmod4$, and then $A^6=I$. This proves the exceptional order-six orbit.

- At $2\ell$, the signed root set is a product of sets of sizes 3 and $(\ell^2-1)/2$. Two transitive cycles give a transitive product precisely when these sizes are coprime, which forces $\ell=3$. Primitivity over $\mathbb F_3$ is exactly nonzero trace and determinant $-1$, yielding the stated level-six criterion.

- For odd $\ell$, transitivity modulo $\ell$ bounds the matrix order modulo $\ell^2$ by $\ell(\ell^2-1)$, smaller than $\ell^2(\ell^2-1)/2$. At 8 the order divides 12, while there are 24 roots. At two distinct odd primes, the order is at most $(\ell^2-1)(r^2-1)/8$, smaller than the root count. At $4\ell$, the order is at most $3(\ell^2-1)$, whereas the root count is $6(\ell^2-1)$. Every excluded index has one of these divisors.

The fixed-point formula remains valid at the sometimes troublesome level $N=2$: the two kernels for the signs coincide, and the factor $1/2$ cancels their duplication. At $N>2$, the two sign possibilities are disjoint on exact-order points, and each abscissa has two representatives. Thus the two Möbius inversions in the notes give the factor degrees correctly.

For characteristic-power levels, the reduced geometric torsion is trivial in the supersingular case and cyclic in the ordinary case. The ordinary criterion therefore reduces exactly to generation of $(\mathbb Z/p^a)^\times/\{\pm1\}$ by the unit Frobenius root. For mixed levels, first project to the two signed primitive sets. Transitivity requires the two projection cycles and coprime lengths. Unless one level is 2, the simultaneous-sign quotient has two points over each projected pair; the sign disagreement after the product of those lengths is exactly the additional condition for one orbit. No independence of the two signs was inadvertently assumed.

## Generic cubic and Lattès checks

The generic cubic argument correctly fills the mod-two quotient lost on passing to Legendre form. Order the three roots and set $u=e_2-e_1$, $\lambda=(e_3-e_1)/u$. Since $e_1+e_2+e_3=0$, this ordered-root field is the purely transcendental field $\mathbb Q(u,\lambda)$, with $S_3$ over $\mathbb Q(A,B)$. The coordinate change gives a quadratic twist of Legendre, which leaves abscissa actions unchanged. At even $N$, multiplying exact-order points by $N/2$ shows that their abscissa field contains all three two-torsion abscissae; hence the $S_3$ quotient supplies the missing mod-two image. This establishes the generic group $\operatorname{GL}_2(\mathbb Z/N)/\{\pm I\}$, with determinant one geometrically.

The Lattès dynatomic proof also correctly preserves possible entanglement between levels: its kernel is the scalar units which are a sign **separately at each active level**, not necessarily one common sign modulo their least common multiple. The two irreducible exceptions $(d,n)=(2,1),(2,2)$ follow from the active levels 3 and 5; in every other case both $d^n-1$ and $d^n+1$, or the corresponding two level-one choices, are active. The argument distinguishing exact from formal periods is valid in characteristic zero because the multipliers $\pm d^n$ or $d^{2n}$ are not roots of unity.

## Other source checks and status advice

- Furio–Lombardo's arXiv:2305.17780v2, 25 November 2025, **Theorem 1.5, p. 3**, states the full-linear/full-nonsplit-normalizer alternative for primes above 37 exactly as used. Their introductory reference to Serre's lifting lemma also supports passing from a full residual image to a full $\ell$-adic image. Primary source: <https://arxiv.org/pdf/2305.17780v2>.

- Genao–Mayle–Rouse, *A uniform bound on the smallest surjective prime of an elliptic curve*, **The Ramanujan Journal 70 (2026), article 22**, published 12 May 2026, DOI 10.1007/s11139-026-01376-8. Theorem 2 gives an $\ell$-adic surjective prime at most 7; the immediately following paragraph derives surjectivity of at least one of the residual representations at 2, 3 or 5. Both statements in the notes are correctly distinguished. Primary source: <https://link.springer.com/article/10.1007/s11139-026-01376-8>.

- Bisatt–Furio–Lombardo, arXiv:2603.04021v2, 8 June 2026, **Theorem 1.1 (= 9.1), p. 2**, has precisely the finite-level nonsplit-normalizer inverse-image assertion used in the notes, for non-CM $E/\mathbb Q$ and primes above 7. It remains appropriate to identify this source as a preprint. Primary source: <https://arxiv.org/pdf/2603.04021v2>.

- The general Weil row only summarizes a Kummer extension and its quotient. However, the associated proof already supplies the full lifting condition $\prod_i\epsilon_i^{v_i}=h(c_v)/c_{hv}$, which is correct and genuinely specifies the permutation group once the trace-field Galois action and square-class relations are known. There is no missing-extension mathematical error in that proof. A change of `gStatus` to `Partial` is nevertheless reasonable under a catalogue convention requiring an actual group determination rather than a reduction to the unspecified group of the trace polynomial. Describe that change as an editorial sharpening: “proved structural reduction; no uniform group; the trace-polynomial group remains input-dependent.” Do not say the proof only supplies a short exact sequence.

## Independent computation

`verify_elliptic_legendre_audit.py` checks all 76,662 invertible matrices at levels 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15 and 16 against the finite-field transitivity criterion. It separately verifies the individual Legendre parity-block kernels and transitivity at levels 4, 6, 8, 10, 12, 14 and 16. All checks passed; the complete short output is `elliptic-legendre-verification.log`.

These are finite consistency checks independent of the archive's Weierstrass polynomial recurrences. They do not replace the all-level proofs above.
