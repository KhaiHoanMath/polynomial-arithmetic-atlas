# Independent audit: two integral families with complete torsion and modular-polynomial groups

## Exact scope and source correction

This note proves the assertions below for **every integer** parameter in these two families:

\[
 E_t:y^2+y=x^3-x+3t,\qquad
 E'_t:y^2+y=x^3+x^2+3t.
\]

The proof does not require a squarefree discriminant, a search bound on the parameter, or a conjecture. It combines established results of Serre, Tate, and Jones with explicit congruences and elementary matrix arguments. No historical priority is claimed for the general method or for the seed curves at \(t=0\).

**Essential audit correction.** Serre's 1972 Proposition 21 does not apply to every semistable curve without an additional small-prime hypothesis. At \(\ell=2,3,5\), it requires a bad prime whose discriminant valuation is not divisible by \(\ell\). The congruence and elementary descents below establish the valuation facts needed at 2 and 3. We prove the mod-2 image directly from an irreducible cubic, use Proposition 21 at 3 and all primes at least 7, and prove the mod-5 image with a separate Frobenius argument. This closes the full parameter ranges displayed above without imposing additional congruences on \(t\).

## 1. Invariants, minimality, and the necessary valuations

Put \(s=r=12t+1\). The standard integral Weierstrass invariants are

| Model | \(b_2\) | \(b_4\) | \(b_6\) | \(b_8\) | \(c_4\) | \(\Delta\) |
|---|---:|---:|---:|---:|---:|---|
| \(E_t\) | \(0\) | \(-2\) | \(s\) | \(-1\) | \(48\) | \(64-27s^2\) |
| \(E'_t\) | \(4\) | \(0\) | \(r\) | \(r\) | \(16\) | \(-r(27r+16)\) |

In particular,

\[
 \Delta'_t=-(12t+1)(324t+43).
\]

Both discriminants are \(5\pmod8\); the first is \(1\pmod3\) and the second is \(2\pmod3\). Thus both models are nonsingular and have good reduction at 2 and 3. Every bad prime \(q\) is at least 5 and satisfies \(q\nmid c_4\). The model is minimal there, since a change lowering the discriminant valuation would lower the valuation of \(c_4\) by a positive multiple of four, which is impossible for an integral model with unit \(c_4\). Unit \(c_4\) and nonunit discriminant give multiplicative reduction. Hence these models are globally minimal and semistable.

Squares and their negatives modulo 8 lie in \(\{0,1,4,7\}\). The congruence \(\Delta\equiv5\pmod8\) therefore excludes both possibilities. Two elementary arguments exclude cubes.

**First discriminant.** In fact \(64-27s^2\) is not a cube for any odd integer \(s\). If it were \(c^3\), then \(c\) would be odd and \(c\equiv1\pmod3\). Write \(c=4-3a\), with \(a\) an odd integer. The factorization

\[
 64-(4-3a)^3=9a(3a^2-12a+16)=27s^2
\]

implies \(3\mid a\); set \(a=3b\), where \(b\) is odd. It follows that

\[
 b(27b^2-36b+16)=s^2.
\]

The second factor is \(3(3b-2)^2+4>0\), so \(b>0\). Its greatest common divisor with \(b\) is \(\gcd(b,16)=1\). Thus \(b=u^2\) and \(27b^2-36b+16=v^2\) for positive integers \(u,v\). Since \(u\) is odd,

\[
 27u^4-36u^2+16\equiv7\pmod{16},
\]

which is not a square. This is a contradiction.

**Second discriminant.** For any odd integer \(r\), the two factors \(r\) and \(27r+16\) are coprime. If \(-r(27r+16)\) were a cube, each signed factor would itself be a cube: \(r=a^3\), \(27r+16=b^3\). But then \(b^3\equiv16\equiv7\pmod9\), whereas cubes modulo 9 are \(0,1,8\).

Therefore, for each \(\ell\in\{2,3\}\), there is a bad prime \(q_\ell\) such that

\[
 \ell\nmid v_{q_\ell}(\Delta).
\]

For \(\ell=2\), all even valuations would make the discriminant a square or minus a square. For \(\ell=3\), all valuations divisible by 3 would make it an integral cube, including its sign. These are precisely the exclusions just proved.

## 2. Surjectivity at every prime, including 2, 3, and 5

**The mod-2 image.** More generally, for any integer constant term \(n\), the 2-division cubics of \(y^2+y=x^3-x+n\) and \(y^2+y=x^3+x^2+n\) are

\[
 4X^3-4X+4n+1,\qquad 4X^3+4X^2+4n+1.
\]

A rational root would make \(z=2X\) a rational root of the respective monic integer polynomial

\[
 z^3-4z+8n+2,\qquad z^3+2z^2+8n+2.
\]

Thus \(z\) is an integer. Modulo 2 it must be even, but at an even \(z\) either polynomial is \(2\pmod8\), a contradiction. The cubics are irreducible. Their discriminant squareclass is the elliptic discriminant, which is \(5\pmod8\), so their Galois group is \(S_3\), proving the full mod-2 image.

**Other primes apart from 5.** The source used here is [Serre 1972, §5.4.1, Proposition 21, printed p. 306, proof pp. 306–307](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=49). It states that, for a semistable elliptic curve over \(\mathbb Q\), if the mod-\(\ell\) image is proper and either \(\ell\ge7\) or some bad valuation \(v_q(j)\) is not divisible by \(\ell\), then the representation has Jordan–Hölder characters \(1\) and the mod-\(\ell\) cyclotomic character. The small-prime hypothesis is explicit in part (b) of the statement. Since \(v_q(j)=-v_q(\Delta)\) at our bad primes, Section 1 verifies it at 3.

Consequently, any exceptional prime \(\ell=3\) or \(\ell\ge7\) would divide \(\#E(\mathbb F_p)\) at every good prime \(p\ne\ell\): the Frobenius trace would be \(1+p\pmod\ell\).

Direct counting gives complete parity coverage at 2 and constant reductions at 3:

| Model | \(\#E(\mathbb F_2)\), even \(t\) | \(\#E(\mathbb F_2)\), odd \(t\) | \(\#E(\mathbb F_3)\) |
|---|---:|---:|---:|
| \(E_t\) | 5 | 1 | 7 |
| \(E'_t\) | 5 | 1 | 6 |

The constant terms vanish modulo 3. Modulo 2 their value is the parity of \(t\). The numbers of affine points above successive \(x\)-coordinates at 2 are \((2,2)\) for even \(t\) and \((0,0)\) for odd \(t\), in both families. At 3 the respective lists are \((2,2,2)\) and \((2,1,2)\). Add the point at infinity. These are exhaustive residue classes, not a sample of parameters.

The prime \(\ell=3\) is excluded by the count 1 or 5 at 2. For every \(\ell\ge7\), the counts at 2 and 3 are coprime, so they cannot both be divisible by \(\ell\).

**The separate mod-5 argument.** Let \(G\subseteq\operatorname{GL}_2(\mathbb F_5)\) be either image. Frobenius at 2 has trace \(-2\) or \(+2\) and determinant 2. Its eigenvalues modulo 5 are \(1,2\) or \(3,4\), respectively; the eigenvalue ratio has order 4 in either case. Frobenius at 3 has determinant 3 and trace 2 or 3. Writing that matrix as \(B\), Cayley–Hamilton gives \(B^3=B-I\) or \(B^3=B+I\), respectively, and in either case \(B^6=3I\). Neither \(B^2\) nor \(B^3\) is scalar, so its projective order is 6.

Under the classical exceptional isomorphism \(\operatorname{PGL}_2(\mathbb F_5)\simeq S_5\), an order-four element is a 4-cycle, and an order-six element has cycle type \((3,2)\). A subgroup containing both is transitive: an intransitive subgroup containing the 4-cycle would have an orbit of size four and a fixed point, but the order-six element has no fixed point. Transitivity of prime degree implies primitivity. Cubing the order-six element gives a transposition, and a primitive subgroup containing a transposition is the full symmetric group. For completeness, the last assertion follows by taking the graph of all conjugate transposition edges: its connected components form a block system, and the edge transpositions of a connected graph generate the full symmetric group. Thus the projective image is all \(S_5\). Finally \(B^6=3I\) supplies the whole scalar center, because 3 generates \(\mathbb F_5^\times\). Therefore \(G=\operatorname{GL}_2(\mathbb F_5)\).

The exceptional isomorphism can itself be seen without a classification theorem: the faithful action of \(\operatorname{PGL}_2(\mathbb F_5)\) on six projective points embeds it in \(S_6\) with index six. The coset action of \(S_6\) is faithful, since its kernel is a normal subgroup contained in a subgroup of order 120, and the nontrivial normal subgroups of \(S_6\) have orders at least 360. This action identifies the subgroup with a point stabilizer \(S_5\). See also [Elkies, *Projective groups, spaces, geometry*](https://abel.math.harvard.edu/~elkies/M122.23/proj.html).

We have proved

\[
 \rho_{E,\ell}(G_{\mathbb Q})=\operatorname{GL}_2(\mathbb F_\ell)
 \quad\text{for every prime }\ell
\]

for either family. No restriction \(\ell>2\) is silently imposed.

## 3. Full level 72 using two possibly different inertia groups

Write \(G=\rho_{E,72}(G_{\mathbb Q})\). We construct subgroups supported on the two Chinese-remainder factors \(8\) and \(9\) inside this actual common image. This avoids assuming that the two division fields are independent.

### Local inertia

At any multiplicative prime \(q\ge5\), let \(v=v_q(\Delta)\). Tate uniformization gives a basis in which the image of inertia on \(E[72]\) is

\[
 U(v\mathbb Z/72)=
 \left\{\begin{pmatrix}1&va\\0&1\end{pmatrix}:a\in\mathbb Z/72\right\}.
\]

Here the basis may depend on \(q\). For a precise uniformization reference, see [Silverman, *The Arithmetic of Elliptic Curves*, second edition, Appendix C, Theorem 14.1(a), (b), (d), pp. 444–445](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456). Nonsplit multiplicative reduction becomes split over an unramified quadratic extension, so its twist is trivial on inertia. In the Tate description the torsion basis is represented by \(\zeta_{72}\) and a 72nd root of the Tate parameter. Over the maximal unramified local field, every unit has a 72nd root, while the Tate parameter has valuation \(v\). The tame Kummer character of a uniformizer is surjective onto \(\mathbb Z/72\), and multiplication by \(v\) gives the displayed image. This proves the full parameter range in the subgroup, not just the existence of one unipotent.

### A matrix lemma valid in characteristics 2 and 3

Let \(R=\mathbb Z/p^a\), with \(p=2\) or 3. Suppose a subgroup contains all
\(U(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)\), and its reduction modulo \(p\) has no invariant line. It contains some matrix \(g=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\) with \(c\in R^\times\). Put \(h=U(-a/c)g\). Direct multiplication yields

\[
 hU(t)h^{-1}
 =V\!\left(-c^2(\det g)^{-1}t\right),\qquad
 V(t)=\begin{pmatrix}1&0\\t&1\end{pmatrix}.
\]

The multiplier is a unit, so every lower elementary matrix belongs to the subgroup. Upper and lower elementary matrices generate \(\operatorname{SL}_2(R)\): row reduction over the local ring reduces any determinant-one matrix to a diagonal matrix, and those diagonals are products of elementary matrices. This calculation divides only by units; it does not divide by 2 or 3.

The same argument applies when the elementary subgroup is supported on just one factor of a direct product. Its conjugates remain supported on that factor, even when the conjugating element has a nontrivial other component.

### Apply the lemma separately to 8 and 9

Choose the bad prime \(q_2\) of Section 1, where \(v_{q_2}(\Delta)\) is odd. Taking ninth powers in its inertia subgroup gives every \(U(t)\) on the 8-factor and the identity on the 9-factor. The reduction modulo 2 is full by Section 2, so a conjugating element moving its fixed line exists. The matrix lemma proves

\[
 \operatorname{SL}_2(\mathbb Z/8)\times\{I\}\subseteq G.
\]

Choose \(q_3\), where \(3\nmid v_{q_3}(\Delta)\). Taking eighth powers gives the identity on the 8-factor and every upper elementary matrix on the 9-factor. Full mod-3 image and the same matrix lemma give

\[
 \{I\}\times\operatorname{SL}_2(\mathbb Z/9)\subseteq G.
\]

The primes and their Tate bases may differ. Each conclusion is unchanged by a change of basis, since \(\operatorname{SL}_2\) is normal in \(\operatorname{GL}_2\). These inclusions therefore give \(\operatorname{SL}_2(\mathbb Z/72)\subseteq G\) in one common global basis. The Weil pairing makes the determinant the full cyclotomic character. Hence

\[
 G=\operatorname{GL}_2(\mathbb Z/72).
\]

## 4. All levels, exact groups, and polynomial irreducibility

[Jones 2010, Lemma 5, p. 1550](https://homepages.math.uic.edu/~ncjones/almostall.pdf#page=4) now applies: no exceptional prime and full image at 72 imply that the curve is a Serre curve. The relevant character and conductor are given in §4, especially Lemma 17, p. 1558; the exact finite-level image is equation (27), §5.3, pp. 1564–1565.

Write \(\Delta=d u^2\), where \(d\) is signed squarefree and \(u\) is a positive integer. Since \(\Delta\equiv5\pmod8\), one has \(d\equiv5\pmod8\), so \(d\) itself is the fundamental discriminant of \(\mathbb Q(\sqrt\Delta)\). Set \(M=2|d|\), and let \(\chi_d\) be the associated quadratic Dirichlet character. For every \(N\ge2\), the exact image is

\[
 H_N(d)=
 \begin{cases}
 \operatorname{GL}_2(\mathbb Z/N),&M\nmid N,\\
 \{g:\operatorname{sgn}(g\bmod2)=\chi_d(\det g)\},&M\mid N.
 \end{cases}
\]

In particular the conductor correction cannot be omitted. Also \(3\nmid d\), and \(d\ne\pm1\); thus \(M\nmid72\), consistently with Section 3.

For the primitive torsion polynomial

\[
 F_{E,N}(X)=\prod_{\substack{\operatorname{ord}(P)=N\\P\text{ modulo }\pm}}(X-x(P)),
\]

the exact permutation group is \(H_N(d)/\{\pm I\}\). Its degree is 3 for \(N=2\), and \(J_2(N)/2\) for \(N>2\), where \(J_2(N)=N^2\prod_{p\mid N}(1-p^{-2})\). The monic product lies in \(\mathbb Q[X]\); an integral representative is obtained by clearing denominators. A matrix fixing all primitive vectors modulo sign must act on \(e_1,e_2\) by signs, and \(e_1+e_2\) forces those signs to agree. This proves exactly the asserted kernel, including \(N=2\), where \(-I=I\).

For the classical modular polynomial \(\Phi_N(j(E),Y)\), the exact group is

\[
 H_N(d)/Z_N,\qquad Z_N=\{aI:a\in(\mathbb Z/N)^\times\},
\]

acting on the cyclic subgroups of order \(N\), with degree \(N\prod_{p\mid N}(1+1/p)\). Every scalar belongs to \(H_N(d)\). The kernel on cyclic lines is exactly the scalars: the lines of \(e_1,e_2\) force a diagonal matrix, and the line of \(e_1+e_2\) forces its diagonal entries to agree. The curves are non-CM, since their \(j=c_4^3/\Delta\) is nonintegral. Hence the target \(j\)-invariants are distinct: if two isogenies of degree \(N\) have isomorphic targets, identify the targets; their group of homomorphisms has rank one over \(\mathbb Z\), and equal degrees force the homomorphisms to differ by sign, giving equal kernels.

Both actions are transitive. At conductor levels, \(H_N(d)\) has index two in the full linear group. The matrix \(U(1)\) fixes \(e_1\) and its cyclic line, has determinant 1, and has odd signature modulo 2, so it lies outside \(H_N(d)\). Given an element of the full linear group taking the reference vector or line to a target, multiply it on the right by \(U(1)\) when necessary to place it inside \(H_N(d)\), without changing that target. Thus **both polynomial families are irreducible for every \(N\ge2\) and every integer \(t\)**, with the exact groups above.

## 5. Additional audit observations and attribution

There are infinitely many distinct \(j\)-invariants in each parameter family. Equality of the two discriminant values within the first family would give either equal parameters or \(t+u=-1/6\); within the second, it would give either equal parameters or \(t+u=-35/162\). The nontrivial alternatives are impossible for integers. Equality of a \(j\)-invariant across the families would imply \(\Delta_t=27\Delta'_u\), impossible modulo 3. The member \(E_{154}\) of the first family has discriminant \(-92307563=-37^2\cdot67427\), illustrating that squarefreeness is unnecessary.

The universal cubic resolvent of the monic 3-division quartic is

\[
 R(Y)=(Y-b_4/3)^3+\Delta/27.
\]

It follows by inserting \(a=b_2/3,b=b_4,c=b_6,d=b_8/3\) into the quartic resolvent \(Y^3-bY^2+(ac-4d)Y+4bd-a^2d-c^2\), using \(4b_8=b_2b_6-b_4^2\). Full mod-3 image implies its irreducibility through \(\operatorname{PGL}_2(\mathbb F_3)\simeq S_4\), and hence excludes a cube discriminant. That implication is correct in characteristic zero, but it must **not** be used to supply Proposition 21's small-prime hypothesis before full mod-3 image is independently established. The elementary descents in Section 1 avoid this possible circularity entirely.

The seed curves \(y^2+y=x^3-x\) and \(y^2+y=x^3+x^2\) are classical: see Serre 1972, §§5.5.6–5.5.7, printed pp. 309–310, and §5.6 for the first curve's combined image. They are also explicitly listed as Serre curves in [Cojocaru–Grant–Jones, *One-parameter families of elliptic curves over \(\mathbb Q\) with maximal Galois representations*, Proc. London Math. Soc. 103 (2011), 654–675, author PDF, p. 2](https://www.alinacarmencojocaru.com/cojocaru-grant-jones-2011.pdf). The present claims are explicit applications and deductions from established arithmetic and group theory; this audit does not establish a historical first occurrence of these parameter progressions.

### Independent exact arithmetic checks performed

The invariant formulas, both elementary descent identities and their residue obstructions, both 2-division cubics and all eight of their residues modulo 8, and all six family point-count cases were recomputed directly. An additional exhaustive mod-5 check fixes the first Frobenius matrix as either \(\operatorname{diag}(1,2)\) or its negative and runs over all 20 matrices of trace 2 and determinant 3, and all 20 of trace 3 and determinant 3: each of these 80 pairs generates all 480 matrices of \(\operatorname{GL}_2(\mathbb F_5)\). The conjugation identity was checked for every invertible matrix with unit lower-left entry and every parameter modulo 8 and modulo 9: 8,192 and 26,244 cases respectively. Direct subgroup enumeration independently gave \(\langle U(1),V(1)\rangle=\operatorname{SL}_2(\mathbb Z/8)\) of order 384 and \(\operatorname{SL}_2(\mathbb Z/9)\) of order 648. These finite checks support the identities; the all-parameter and all-level conclusions follow from the proofs above.
