# Galois groups after monomial changes of parameters

<span id="native-parameter-cover-method-theorem"></span>

A substitution in the polynomial variable creates blocks of roots. A substitution in the coefficient parameters can reduce the group acting on those blocks. The two questions can be treated separately. Throughout, \(k\) has characteristic zero, \(\Omega=\overline{k}\), and all parameter coordinates are algebraically independent over \(k\).

## From equal powers to monomial maps {#monomial-covers}

Let \(P(X;\mathbf t)\in k(t_1,\ldots,t_s)[X]\) be separable. Suppose that for every \(D\ge1\) the common power substitution \(t_i=v_i^D\) preserves the geometric Galois group, as a permutation group. Then every substitution
\[
 t_i=c_i\prod_{j=1}^s u_j^{m_{ij}},\qquad
 c_i\in k^\times,\quad M=(m_{ij})\in\operatorname{Mat}_s(\mathbb Z),
 \quad \det M\ne0
\]
preserves the geometric group, the arithmetic group, and the exact constant field. Negative exponents are allowed. The determinant condition ensures that the new parameters still give an embedding of rational function fields.

Indeed, put \(D=|\det M|\) and \(N=\operatorname{sgn}(\det M)\operatorname{adj}(M)\). On further substituting \(u_j=\prod_\ell v_\ell^{N_{j\ell}}\), the equation \(MN=DI_s\) gives \(t_i=c_i v_i^D\). Over \(\Omega\) the constants can be absorbed by rescaling the \(v_i\) independently. In the tower
\[
 \Omega(\mathbf t)\subseteq\Omega(\mathbf u)\subseteq\Omega(\mathbf v)
\]
the splitting groups can only shrink, by restriction to the original splitting field. The two outer groups have the same order, proving the geometric assertion.

Let \(E\) be the original arithmetic splitting field, \(K=E\cap\Omega\), and \(G\) the geometric group. As \(E/k(\mathbf t)\) is finite Galois, \(K/k\) is Galois, and
\[
 [E:k(\mathbf t)]=|G|[K:k].
\]
Here the geometric group identifies with \(\operatorname{Gal}(E/K(\mathbf t))\) by regularity over the relatively algebraically closed constant subfield \(K\) of \(E\). The pulled-back field \(E\,k(\mathbf u)\) contains \(K\). The extension \(K(\mathbf u)/k(\mathbf u)\) still has degree \([K:k]\). The geometric degree is unchanged, so the arithmetic degree is at least \(|G|[K:k]\). Restriction bounds it above by that same number. This proves both the equality of arithmetic permutation groups and the absence of further constants. No splitting of the arithmetic exact sequence is required.

## A disjointness test using coordinate divisors {#axis-inertia}

The cover \(t_i=v_i^D\) over \(\Omega(\mathbf t)\) has group \((\mathbb Z/D\mathbb Z)^s\). At the generic point of either \(t_i=0\) or \(t_i=\infty\), its inertia is the entire \(i\)-th cyclic factor. The \(i\)-th radical or its inverse is Eisenstein and every other radical is a root of a unit, hence unramified.

Suppose the geometric splitting field of \(P\) is unramified at one such divisor for each \(i\). Its intersection with the power cover is then unramified at all the chosen divisors. Their inertia subgroups generate the cover group and die in the common quotient. The intersection is trivial over \(\Omega(\mathbf t)\). Thus every common power preserves the group and the preceding theorem applies.

For a rational composition \(G=U/V\) in the spectral variable, one convenient way to check unramifiedness is to find a same-degree separable fiber of the base polynomial in which no root is a constant in \(\Omega\). All these roots avoid the finitely many branch values of \(G\) and the value \(G(\infty)\). Clearing the denominator then preserves degree and gives separable reduction of the composed polynomial. This applies at the generic point of a divisor, where the other parameters still vary.

## Specialization and cycles {#local-cycles}

A monic polynomial regular at a discrete valuation with same-degree separable reduction has generic Galois group containing that of the reduction. In the completion the simple roots lift uniquely in the unramified extension with residue field their splitting field, and generate that residue field upon reduction. The local group embeds as a decomposition subgroup of the generic group. One may first enlarge the coefficient field and change the variable by a nonzero scalar, since the first operation can only decrease the generic group and the second preserves its action.

For a cluster of \(h\) roots at zero in a fiber with local parameter \(z\), assume that its monic local factor reduces to \(X^h\) and its constant coefficient has order one. The factor is Eisenstein. After an unramified extension of the residue field, substituting \(z=w^h\) and \(X=wZ\) gives a separable initial equation \(Z^h+c=0\) with \(c\ne0\). The \(h\) roots lift by Hensel's lemma. Tame inertia is one \(h\)-cycle, fixing every other simple reduced root. Reversing the polynomial treats a cluster at infinity. At a nonzero finite value \(t_0\), a parameter substitution \(t=cT^a\), with \(c\in k^\times\) and \(a\ge1\), is unramified at each preimage. Both the inertia cycle and the normalized valuations are preserved there.

For \(s\ge3\), a subgroup of \(S_s\) containing single cycles of lengths \(s,s-1,2\) is \(S_s\). The first gives transitivity, the second makes one point stabilizer transitive on the other points, and the resulting double transitivity supplies every conjugate transposition. For \(s=2\) a transposition suffices, and \(S_1\) is trivial.

## Radical blocks and the arithmetic action {#radical-blocks}

Suppose \(B(Z)\) has \(s\ge1\) distinct nonzero roots \(\alpha_i\) and geometric group \(S_s\). Write \(L\) for its geometric splitting field. If the vectors of normalized discrete valuations
\[
 \bigl(v(\alpha_1),\ldots,v(\alpha_s)\bigr)
\]
span \(\mathbb Z^s\), then for every \(r\ge1\) the geometric group of \(B(X^r)\) is \(C_r\wr S_s\). Indeed a relation \(\prod\alpha_i^{e_i}\in L^{\times r}\) annihilates every such vector modulo \(r\). All \(e_i\) therefore vanish modulo \(r\), and the Kummer pairing gives radical degree \(r^s\). The group attains the upper bound \(C_r^s\rtimes S_s\) on the \(s\) blocks. Often a single vector \((\pm1,0,\ldots,0)\) suffices, since all of its coordinate permutations also occur. The same proof works for composite \(r\).

Whenever this full geometric group has been obtained, choose \(\beta_i^r=\alpha_i\) and label the roots by \(\beta_i\zeta_r^j\). The arithmetic group and action are
\[
 \begin{aligned}
 \Gamma_r(k)&=\operatorname{Gal}(k(\zeta_r)/k),\\
 G_{\rm ar}&=C_r^s\rtimes(S_s\times\Gamma_r(k)),\\
 (i,j)&\longmapsto(\sigma(i),uj+b_i).
 \end{aligned}
\]
Here \(u\) is the unit giving the cyclotomic automorphism and \(b_i\in\mathbb Z/r\mathbb Z\). This is an upper bound because all blocks have the same action on roots of unity. It is attained because ratios within any one block supply \(\zeta_r\) and the full geometric group has order \(r^s s!\). The order quotient forces the exact constant field to be \(k(\zeta_r)\). Geometric transitivity proves irreducibility over both parameter fields.

The Kummer input is [Milne, *Fields and Galois Theory*, version 5.10, Theorem 5.30 and Remark 5.32](https://www.jmilne.org/math/CourseNotes/FT.pdf). The adjugate argument and the local tests above explain the extra checks needed when the parameters themselves are raised to powers.
