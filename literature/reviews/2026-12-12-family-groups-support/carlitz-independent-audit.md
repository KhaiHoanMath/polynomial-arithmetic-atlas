# Independent audit of the Carlitz baseline and coordinate-power groups

Date: 12 December 2026.

## Decision

The complete baseline theorem
\[
\operatorname{Gal}(R_n/\overline{\mathbb Q}(q))
=\operatorname{Gal}(R_n/\mathbb Q(q))
=C_2\wr S_{\lfloor(n-1)/2\rfloor},\qquad n\ge3,
\]
passes an independent proof audit. The coordinate-power theorem for \(R_n(X^a,Q^b)\), every \(n\ge3\) and \(a,b\ge1\), is supported by that baseline and by its complete Kummer relation computation. Its exceptional geometric factorization at \(n=4\), \(a,b\) even, has the correct constant term \(-1\) in both factors in the current source.

One sentence in the proof of the constant-field formula needs a precision edit, described in §6 below. The stated group, order and constant-field formulas themselves are correct. The theorem does not determine groups for arbitrary dominant monomial maps that mix both coordinates; the expanded monomial entry must retain its partial group status.

## Sources actually read

The complete relevant parts of the following source files were read, including the delicate nonarchimedean proof rather than only the attached review:

- `research/carlitz_base_groups.tex` in the whole-family attachment. It differs from the current repository's `carlitz_q_eulerian_galois_groups.tex` only by a trailing blank line.
- `content/named-updates/2026-12-10-carlitz/source/carlitz_q_eulerian_irreducibility.tex` in the repository, through the complete proof of the baseline irreducibility theorem. Its later generalizations are not needed here.
- `research/carlitz_power_groups.md` in the whole-family attachment, in full.
- The two attached independent audit notes, used for comparison only after reading the arguments.

The primary external sources were opened directly:

- [Sylvain Gaulhiac, *Comparison between admissible and de Jong coverings of rigid analytic spaces in mixed characteristic*](https://arxiv.org/pdf/2201.08065), p. 3 immediately before Proposition 1.2. This states the exact equivalence between total splitting of a finite-degree étale Berkovich morphism at a point and being a topological covering on a neighborhood.
- [S. Ramanujan, *A proof of Bertrand's postulate*](https://ramanujan.sirinudi.org/Volumes/published/ram24.pdf), equation (18), for the two-prime interval assertion at \(x\ge11\).
- [J. Nagura, *On the interval containing at least one prime number*](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf), theorem on printed p. 180 and its completion on p. 181, for a prime between \(x\) and \(6x/5\) when \(x\ge25\).

## 1. Irreducibility and rational Laurent branches

The two boundary coefficient layers are derived correctly from the descent sets, including the endpoint coefficients. The Newton sides have width one and give distinct rational Laurent branches
\[
-\frac1{T_j}=\frac{n-j}{j}q^j+
\frac{n^2(n-2j)}{j^2(j+1)(n-j+1)}q^{j+1}+O(q^{j+2}).
\]
The second coefficient follows from the unique next-smallest elementary-symmetric subset. Its endpoint conventions at \(j=1,n-1\) are correct. The forced even branch is exactly \(T_{n/2}=-q^{-n/2}\).

A normalized integral factor omitting branch 1 has least branch \(k\ge2\). Its first trace coefficient forces \(n=ak\) with \(a\ge3\). The second trace coefficient gives
\[
\frac{a(a-\epsilon)}{k+1}-\frac{a^2}{(a-1)k+1}\in\mathbb Z,
\qquad\epsilon\in\{0,1\}.
\]
The arithmetic lemma is complete. From \(d=(a-1)k+1\) and \(M=(k-1)^2(k+1)\), divisibility gives \(d\mid M\) and \(M/d\equiv1\pmod k\). For \(\epsilon=0\), the inequalities force \(M/d=1\), and reduction modulo \(k+1\) gives a contradiction. For \(\epsilon=1\), they force \(M/d=1\) or \(k+1\); the former is impossible and the latter yields exactly \((a,k,\epsilon)=(4,5,1)\). Thus only index 20 remains.

The index-20 specialization is correctly 19-Eisenstein after translation. The reduced ordinary Eulerian polynomial has degree 18, its translated lower coefficients vanish modulo 19, and its constant is \(20!/2\), of 19-adic valuation one. The monomial leading coefficients ensure that a hypothetical bivariate factor does not lose degree at \(q=1\).

Absolute irreducibility follows from the same rational Laurent branches: every normalized factor over any characteristic-zero constant extension has coefficients in both the polynomial ring over that extension and \(\mathbb Q[[q]]\), hence in \(\mathbb Q[q]\). This also puts the splitting field inside \(\mathbb Q((q))\), so its algebraic constant field is exactly \(\mathbb Q\).

## 2. Independent interchanges within reciprocal pairs

The normalized polynomial \(D_n(t;\phi)=C_n(te^{-in\phi},e^{2i\phi})\) is monic, real and reciprocal. The coefficientwise imaginary-part recurrence and the strict lower-half-plane argument are correct. They give simple negative roots on \(0<\phi<\pi/n\), and the endpoint analysis gives exactly one double root at \(-1\) for odd index.

For odd \(n\), the simple zero of \(C_n(1,q)=[n]_q!\) at a primitive \(n\)-th root proves transversality of that collision. Thus the resulting inertia interchanges one reciprocal pair and fixes every other root.

The even-index argument also supplies the required odd local discriminant order, rather than inferring a transposition from a repeated specialization alone. In the interval \(\pi/n<\phi<\pi/(n-1)\), the partial-fraction inequality \(F'''<0\) makes every central collision exactly triple in \(D_n\). Alternating values at the poles exhaust the remaining degree, proving simplicity of all other roots. The endpoint signs of \(D_n'(-1;\phi)\) are opposite, so some collision has odd parameter order. Removing the fixed factor leaves exactly a double root with an odd discriminant order. This includes the boundary \(n=4\).

Conjugation under the transitive residual group therefore supplies every independent pair flip. The full geometric group is \(C_2^m\rtimes\mathcal G_n\), where \(\mathcal G_n\) is the transitive group on pairs.

## 3. Radial Newton polygons and their exact local groups

For \(n=p+r\) with prime \(p>n/2\) and \(1\le r<m\), Frobenius applied to the Carlitz generating identity gives the exact reduction (A.2)–(A.3). The remaining factor has degree \(2r\), constant 1 and leading coefficient \((-1)^rq^{nr}\). Its reciprocal/anti-reciprocal parity and the special even central factor are correct.

The reduction yields the displayed boundary residues. For the monic pair quotient \(H_n\), on the radial Gauss segment with \(v(q)=\sigma\), its root valuations are exactly
\[
\{j\sigma:1\le j\le m,\ j\ne r\}\cup\{r\sigma+1\}.
\]
This is verified directly by summing the ordered smallest valuations: for \(r\le k<m\), the extra coefficient height is \(\min(1,(k-r+1)\sigma)\). The endpoint constant-coefficient bound is strict enough to leave height one throughout the chosen segment. A transcendental Gauss residue coordinate prevents cancellation when the two terms have equal weight.

At every noncrossing point, all Newton sides have width one. Their slopes are represented by the actual field elements \(q^j\) and \(pq^r\), so the linear residual factors lift into the completed residue field. This remains valid for type-3 Gauss points: no unwarranted discreteness assumption on the value group is used.

At the crossing \(\sigma=1/d\), the only quadratic initial factor is
\[
w^2+(V^d-\beta)w-\frac{\beta d}{r+d}V^d,
\qquad
\beta=\frac{(r-1)!(d-1)!}{(r+d-1)!}\in\mathbb F_p^\times.
\]
The denominators are invertible since \(r+d\le m<p\). Its discriminant is \(\Delta(V^d)\), where
\[
\Delta(U)=(U-\beta)^2+\frac{4\beta d}{r+d}U,
\qquad
\operatorname{disc}_U\Delta=-\frac{16\beta^2dr}{(r+d)^2}\ne0.
\]
Both roots of \(\Delta\) are nonzero and \(d<p\), so \(\Delta(V^d)\) has \(2d\) distinct zeros over the algebraic closure of the residue field. It is therefore nonsquare. The exact local splitting group is \(C_2\), acting on just the two colliding roots; the other roots are already in the completed residue field. This proves each local transposition and covers both the first and last crossing.

## 4. Why the local labels can be compared

This is the crucial global step, and the source supplies it correctly. Let \(N\) be the normal subgroup generated by all transpositions in the pair group \(G\), and let \(E=L^N\). The local groups on the radial segment are trivial or generated by one transposition. Their images in \(G/N\) are therefore trivial, so the cover associated with \(E\) totally splits at every point of the segment.

The precise local topological criterion is present in Gaulhiac's primary paper. The finite cover restricted to the interval is consequently a topological covering of an interval and admits a continuous chosen sheet. Removing the type-1 branch values does not remove any positive-radius Gauss point used in the argument.

For an \(N\)-orbit \(B\), the monic block polynomial \(\prod_{j\in B}(Z-z_j)\) has coefficients in \(E\). Monicity of \(H_n\) makes those coefficients integral over the affine parameter ring, hence regular on the finite normalization. Their absolute values on the chosen sheet are continuous. Newton polygons consequently give continuous root-valuation multisets for each block. Distinct valuation lines cannot change block away from a crossing. At a crossing, the irreducible local quadratic cannot be divided between two block polynomials over the completed base field, so both lines have the same block label. This is sufficient; no unsupported coherent labeling of individual roots is asserted.

Following the moving line through the crossings therefore places \(m-r+1\) initial labels in one \(N\)-orbit. With \(p>3n/4\), this is more than half the degree. Transitivity makes all normal-subgroup orbits equally large, so there is only one. A transitive group generated by transpositions is the full symmetric group. Nagura supplies the necessary prime for \(n\ge34\), and the displayed finite prime table covers the remaining indices except 10 and 11. At 11 the pair degree is the prime 5 and the known transposition suffices. At 10 the explicit squarefree \(1+3\) factorization modulo 19 excludes the sole remaining two-block system.

Thus the all-index pair group is \(S_m\), and the independent pair flips give the stated complete wreath product. Listing the local transpositions alone would not establish this conclusion; the quotient-cover argument above is the essential additional proof.

## 5. Coordinate powers and exact arithmetic constants

The lattice argument supplies every Kummer relation. Pair permutations yield coordinate differences, and pair flips yield the changes \(n-2j\). Their gcd is one for odd index and two for even index. With the original valuation row \((-1,\ldots,-m,1)\), the resulting lattice is full for odd index and has index two for even index. The cases \(m=1\), namely \(n=3,4\), have determinants one and two directly.

The even relation is realized by the exact central-evaluation identity
\[
\Bigl(\prod T_i\Bigr)q^{h_0}=d_n s^2,
\qquad
s=\frac{\prod(q^kT_i-1)}{\binom{2k-1}{k}[k]_q!}.
\]
Its transformation under a single flip has the necessary minus sign. This produces the parity constraint containing both the flip parity and the action on \(\sqrt{d_n}\). Passing from exponent \(ab\) to the intermediate parameter field \(q=Q^b\) gives the exact kernel stated for every \(a,b\), including both-even exponents. The larger parity condition disappears on projection when \(a\) is odd, as a lift can be altered by \(a\).

The residual root action has the correct second shift \(-u_i-bnv\). The kernel on all residual roots is exactly \(\pi=1\), \(\epsilon_i=u_i=0\), \(bnv=0\pmod a\), together with the even parity condition where applicable. Dividing by that kernel gives every displayed order case. The two-orbit geometric exception at \(n=4\), \(a,b\) even, is exhaustive. Its two factors are exchanged arithmetically by the quadratic constant, so the residual stays irreducible over \(\mathbb Q(Q)\).

The raw even polynomial is handled by a simultaneous action on the binomial and residual roots. This correctly accounts for intersections; no disjointness claim is required. The index-2 binomial statement has primitive exponent vector, the correct minimal cyclotomic constant field, and an injective affine action with its displayed congruence. Indices 0 and 1 are units.

## 6. Small precision edit

Coordinate-power §6 currently says that the restriction kernel can reverse the sign of \(\sqrt{d_n}\) while fixing every residual root exactly when \(b h_0e\) is odd. This needs the qualification that \(\sqrt{d_n}\) is not already in \(\mathbb Q(\zeta_a)\). If it already lies there, it is fixed by every residual-root-fixing automorphism because the residual splitting field contains \(\zeta_a\).

A precise replacement is:

> When \(\sqrt{d_n}\notin\mathbb Q(\zeta_a)\), the restriction kernel can reverse its sign while fixing every residual root exactly when \(b h_0e\) is odd. When \(\sqrt{d_n}\in\mathbb Q(\zeta_a)\), the two candidate constant fields already agree. These two cases give (2.6).

For example, \(n=4,a=6,b=1\) has odd \(b h_0e=3\) but \(\sqrt{-3}\in\mathbb Q(\zeta_6)\), illustrating why the qualifier is needed. The theorem already explicitly allows cyclotomic absorption, so this changes no result.

## 7. Exact replay

After inspecting the existing independent checker, I ran

```text
python scripts/check_carlitz_galois.py --n-max 20 --output attachment-review/sparse-audit-work/carlitz-baseline-replay.json
```

It passed 18 quotient reconstructions, 191 boundary checks, 25 exact Frobenius identities, 164 radial Newton polygons, 82 crossing initial forms, the index-10 factorization and all 26 small prime-table entries. The concrete index-20 Eisenstein computation, the index-10 cubic irreducibility check and the corrected index-4 factor identity were also independently replayed symbolically. These are exact checks of proof ingredients and isolated boundary cases. The all-index conclusion comes from the written arithmetic and analytic arguments.

No further mathematical correction was found. The coordinate-power result can be presented as its own complete family, with the broader dominant-monomial family retaining a distinct partial group status.
