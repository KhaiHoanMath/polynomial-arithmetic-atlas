# Rational compositions of three Newton bases

<span id="three-newton-bases-composition-groups-theorem"></span>

Two fibers determine the full kernel on the blocks of a rational composition. A fiber with a single pole supplies the normal closure of infinity inertia. A fiber with a single finite root supplies the remaining quotient, including when the rational map is unramified at infinity.

## The pencil and the two groups {#three-bases}

Let \(k\) be a field of characteristic zero and \(\Omega=\overline{k}\). Fix \(n\ge1\) and three lists
\[
 (a_i)_{0\le i<n},\quad (b_i)_{0\le i<n},\quad
 (c_i)_{0\le i<n}
\]
in \(k\), each without internal repetitions. The lists may overlap one another. For \(\lambda_0,\ldots,\lambda_n\in k^\times\) and independent parameters \(A,C\), set
\[
 \begin{aligned}
 Q_j(A)&=\prod_{i=j}^{n-1}(A-a_i),&
 D_j(C)&=\prod_{i=0}^{j-1}(C-b_i),\\
 P_j(Y)&=\prod_{i=0}^{j-1}(Y-c_i),&
 F(Y)&=\sum_{j=0}^n\lambda_jQ_j(A)D_j(C)P_j(Y).
 \end{aligned}
\]
Empty products are one. Let \(G=U/V\in k(X)\) be nonconstant, with \(\gcd(U,V)=1\) and \(e=\max(\deg U,\deg V)\). Write \(M_{\rm ar}\) for the splitting field of \(U(X)-YV(X)\) over \(k(Y)\), and put
\[
 \begin{aligned}
 H_{\rm ar}&=\operatorname{Gal}(M_{\rm ar}/k(Y)),&
 K&=M_{\rm ar}\cap\Omega,\\
 M&=\Omega M_{\rm ar},&
 H&=\operatorname{Gal}(M/\Omega(Y)).
 \end{aligned}
\]
For \(h\in H_{\rm ar}\), let \(\overline h\) denote its restriction to \(K\).

**Theorem.** The polynomial \(V(X)^n F(G(X))\) has degree \(ne\) and is irreducible over \(\Omega(A,C)\). Its groups over \(\Omega(A,C)\) and \(k(A,C)\), respectively, are
\[
 \begin{aligned}
 G_{\rm geom}&=H\wr S_n=H^n\rtimes S_n,\\
 G_{\rm ar}&=\bigl\{((h_i),\sigma)\in H_{\rm ar}^n\rtimes S_n:
            \overline h_1=\cdots=\overline h_n\bigr\}.
 \end{aligned}
\]
The exact constant field is \(K\). These groups act on \(n\) blocks of \(e\) points, the inverse images under \(G\) of the \(n\) roots of \(F\). No normal-generation assumption on the inertia of \(G\) is needed.

For \(G(X)=v+\eta X^d\), with \(v\in k\), \(\eta\in k^\times\) and \(d\ge1\), the map has geometric group \(C_d\) and constants \(k(\zeta_d)\). This follows by adjoining a \(d\)-th root of \((Y-v)/\eta\), which has a simple zero. The theorem gives \(C_d\wr S_n\) geometrically, with [the simultaneous cyclotomic action](native-parameter-cover-method.html#radical-blocks) arithmetically.

## The symmetric action on base roots {#degree-drops}

At \(C=b_h\), \(0\le h<n\), all summands of index \(j>h\) vanish and the \(h\)-th keeps its nonzero leading coefficient over \(\Omega(A)\). For \(h\ge1\), putting \(A=a_{h-1}\) in this degree-\(h\) fiber leaves a nonzero multiple of \(P_h(Y)\). Thus all \(h\) finite roots are generically simple. The same statement is empty for \(h=0\).

In the reciprocal polynomial, the coefficient of \(Y^0\) has order one at \(C=b_h\), the coefficients of degrees below \(n-h\) vanish there, and that of degree \(n-h\) is a unit. Equivalently, the projective fiber has a cluster of \(n-h\) roots at infinity and the finite simple roots just described. The [local cycle argument](native-parameter-cover-method.html#local-cycles) gives a single \((n-h)\)-cycle on this cluster. The resulting cycles give the entire group \(S_n\), including the immediate cases \(n\le2\). Write \(L\) for the splitting field over \(\Omega(A,C)\), with roots \(Y_1,\ldots,Y_n\).

Every finite constant \(v\in\Omega\) satisfies \(F(v)\ne0\), because its leading coefficient in \(A\) is \(\lambda_0\). Thus each \(Y_i\) is transcendental over \(\Omega\), avoids all branch values of \(G\), and differs from \(G(\infty)\). Consequently \(U-Y_iV\) has degree \(e\) and is separable. These polynomials have disjoint root sets, and every base root can be recovered as \(G(X)\) on a point of its block. This proves the degree assertion and shows that the geometric splitting field \(E\) of the composition contains \(L\).

For \(n=1\) the sole root is
\[
 Y_1=c_0-\frac{\lambda_0(A-a_0)}{\lambda_1(C-b_0)}.
\]
Then \(k(A,C)=k(Y_1,C)\), so the theorem is the map's own Galois theory with an extra independent variable. Assume henceforth that \(n\ge2\).

## Action of a block stabilizer {#block-stabilizer}

For each \(i\), identify a copy \(M_i\) of \(M\) by \(Y\mapsto Y_i\) inside \(E\). Then \(E=L M_1\cdots M_n\). Its group embeds in \(H^n\rtimes S_n\), with full quotient \(S_n\) on the blocks. For this embedding one chooses isomorphisms from the same Galois closure to all the copies. We show that the stabilizer of a block induces the full \(H\) on that block.

The polynomial \(F\) is primitive in \(\Omega[A,C][Y]\). A common factor of its coefficients would divide \(\lambda_n D_n(C)\), yet the coefficient of \(A^n\) in \(F\) is the nonzero constant \(\lambda_0\). Its spectral irreducibility therefore implies irreducibility in \(\Omega[A,C,Y]\) and hence in \(\Omega(Y)[A,C]\). The latter equation defines an integral curve with a smooth rational point at
\[
 (A,C)=(a_0,b_0),\qquad
 \partial_A F(a_0,b_0)=\lambda_0\prod_{i=1}^{n-1}(a_0-a_i)\ne0.
\]
The curve is geometrically integral. Indeed it is geometrically reduced in characteristic zero, and the unique geometric component through a smooth rational point is invariant under the absolute Galois group. That component descends, and irreducibility leaves no others. Consequently \(\Omega(A,C)(Y_i)\) is regular over \(\Omega(Y_i)\), hence linearly disjoint from \(M_i\) over that field. Restriction from the block stabilizer \(\operatorname{Gal}(E/\Omega(A,C)(Y_i))\) is surjective onto \(H\) as claimed.

## A single pole and the normal closure of inertia {#one-pole}

Let \(I_\infty\le H\) be an inertia group of \(M/\Omega(Y)\) above \(Y=\infty\). Put
\[
 N=\langle h I_\infty h^{-1}:h\in H\rangle,
 \qquad B=\operatorname{Gal}(E/L)\ \le H^n.
\]
At \(C=b_{n-1}\), the earlier degree calculation gives one base root with a simple pole. The other \(n-1\) roots are finite and distinct, and \(L\) is unramified at this divisor. None of the finite residues can equal any fixed \(v\in\Omega\), by the coefficient \(\lambda_0 A^n\) in the specialized evaluation. In particular they all avoid the branch values of \(G\).

At a place of \(L\) above this divisor, all the finite blocks thus give unramified extensions. In the pole block the parameter \(1/Y_i\) has order one. If \(|I_\infty|=f\), the map's completed local extension at infinity is obtained by adjoining an \(f\)-th root of \(1/Y\). Indeed its residue field is algebraically closed and the extension is tame, so a unit in a local parameter identity can be absorbed by Hensel lifting an \(f\)-th root. After pullback the radical equation is still Eisenstein, even after adjoining unramified extensions. Inertia in \(E/L\) therefore gives a full generator of \(I_\infty\) in exactly one block. Conjugating by the block stabilizer and then moving the block by \(S_n\) proves
\[
 N^n\subseteq B.
\]

When \(N=H\) the kernel proof is already complete. This happens for maps with nontrivial infinity inertia and simple geometric group, and for maps with group \(S_e\) and transposition inertia at infinity. It also happens for every polynomial of even degree \(e\) with group \(S_e\). In that case inertia is an \(e\)-cycle, so it is odd. For \(e\ge4\), its commutator with the transposition of two consecutive points on the cycle is a \(3\)-cycle. All conjugates of that \(3\)-cycle generate \(A_e\), proving \(N=S_e\). The case \(e=2\) is immediate.

## A single finite root and the remaining quotient {#one-finite-root}

The extension \(M^N/\Omega(Y)\), with group \(H/N\), is unramified at infinity. It splits completely over \(\Omega((1/Y))\) because the residue field is algebraically closed. Put \(E'=L M_1^N\cdots M_n^N\), using the chosen identifications for \(N\). Restriction to the copies of \(M^N\) identifies \(\operatorname{Gal}(E'/L)\) with the image of \(B\) in \((H/N)^n\), whose kernel on \(B\) is \(N^n\).

Take \(t=C-b_1\). The degree-one reduction of \(F\) has sole root
\[
 y(A)=c_0-\frac{\lambda_0(A-a_0)}{\lambda_1(b_1-b_0)}.
\]
In particular \(\Omega(y(A))=\Omega(A)\). The residue field of the **whole base splitting field** at this divisor must be checked. Put
\[
 a=[Y]F\big|_{t=0},\qquad b=\left.\frac{[Y^n]F}{t}\right|_{t=0}.
\]
Both belong to \(\Omega(A)^\times\). Over \(\Omega(A)((t))\), choose \(\pi^{n-1}=-bt/a\). Then
\[
 \frac{\pi}{a}\,F(Z/\pi)\ \equiv\ Z-Z^n\pmod\pi.
\]
Indeed every coefficient of degree at least two vanishes modulo \(t\), and the rescaled leading coefficient becomes \(-1\) modulo \(\pi\). All \(n\) reduced roots are simple and lie in \(\Omega(A)\). Hensel lifting puts the base splitting field locally inside \(\Omega(A)((\pi))\), a totally ramified extension with residue field \(\Omega(A)\). Its intermediate field, the completion of \(L\), therefore has this very same residue field. The original linear reduction supplies one root with residue \(y(A)\), and the other \(n-1\) roots have poles. This works for \(n=2\), too, when the auxiliary extension is trivial.

Over the completion of \(L\), each pole block of \(E'\) splits, by the splitting at infinity of \(M^N\). In the finite block the residue embedding
\[
 \Omega(Y)\longrightarrow\Omega(A),\qquad Y\longmapsto y(A)
\]
is an isomorphism. The minimal polynomial of a primitive element of \(M^N/\Omega(Y)\) thus reduces to a separable irreducible polynomial of unchanged degree. Every nonzero rational coefficient specializes to a unit. This block gives the full unramified local group \(H/N\).

The local Galois group embeds into \(\operatorname{Gal}(E'/L)\) as a decomposition subgroup. Its action is trivial on every pole block and full on the finite block. Conjugating by the block permutations puts \(H/N\) independently in every coordinate. Thus \(B/N^n=(H/N)^n\) and \(B=H^n\). This proves the entire geometric wreath product. Its transitive action proves irreducibility.

For instance \(G(X)=X+1/X\) has trivial inertia above infinity, so the single-pole argument alone gives no kernel at all. The single finite root supplies the full \(C_2\) on one block, giving \(C_2\wr S_n\) for this map.

For a nontrivial intermediate quotient consider \(G=X^3-3X\). The cubic over \(\Omega(Y)\) is irreducible by the degree of the map and has discriminant \(27(4-Y^2)\), a nonsquare. Thus \(H=S_3\). At infinity inertia is a \(3\)-cycle, so \(N=A_3\). The finite-root argument supplies a sign in each coordinate separately, giving the full \(S_3\wr S_n\). Since the arithmetic map group is also \(S_3\), its constant field is \(k\).

## Arithmetic group and constants {#common-constants}

In the arithmetic splitting field choose copies of \(M_{\rm ar}\) agreeing on \(K\). This is possible because each \(Y_i\) is transcendental over \(K\) and the splitting field contains all the roots above that \(Y_i\). The copies contain the common constant field \(K\). Any arithmetic automorphism acts on all the copies by elements of \(H_{\rm ar}\) with one common restriction to \(K\), together with a permutation of the blocks. This gives the displayed upper bound of order \(|H|^n n![K:k]\). The geometric group has order \(|H|^n n!\), and the arithmetic group maps onto \(\operatorname{Gal}(K/k)\). The upper bound is attained, proving both the exact permutation group and the absence of further constants.

The fixed-cutoff [Hahn](hahn-fixed-cutoff-groups.html), [\(q\)-Hahn](q-hahn-fixed-cutoff-groups.html) and [big \(q\)-Jacobi with fixed third shape](big-q-jacobi-fixed-third-groups.html) applications give the coefficients, fields and admissibility tests separately. Their native parameter extensions use the [monomial change theorem](native-parameter-cover-method.html#monomial-covers).

## Rational changes of the parameters {#rational-first-coordinate}

The geometric splitting field \(E\) is regular over each of \(\Omega(A)\) and \(\Omega(C)\). Consequently **either one** of the two parameters may be replaced by an arbitrary nonconstant rational function of a new indeterminate while the other remains independent. For the simultaneous substitutions
\[
 A=R(T_1),\qquad C=S(T_2),\qquad
 R,S\in k(T)\setminus k
\]
the theorem still holds if \(S\) has at least one unramified point over \(b_0\) on the projective line over \(\Omega\).

**Regularity over the first coordinate.** Put \(\kappa=\Omega(A)\). At \(t=C-b_0\) all \(n\) base roots have poles. Write
\[
 a=F\big|_{t=0}=\lambda_0 Q_0(A),\qquad
 b_*=\left.\frac{[Y^n]F}{t}\right|_{t=0},\qquad
 \pi^n=-b_*t/a.
\]
Both \(a\) and \(b_*\) are nonzero in \(\kappa\). Now \(F(Z/\pi)/a\) reduces to \(1-Z^n\). Its \(n\) simple nonzero reduced roots lie in \(\Omega\), so the splitting field of \(F\) embeds locally in \(\kappa((\pi))\), with every \(1/Y_i\) equal to \(\pi\) times a unit whose residue lies in \(\Omega^\times\). Each unit has an \(f\)-th root there, where \(f=|I_\infty|\). By the [local description at infinity](three-newton-bases-composition-groups.html#one-pole) all the map blocks split over \(\kappa((\pi^{1/f}))\). Thus the whole completion has residue exactly \(\kappa\). An element algebraic over \(\kappa\), if nonzero, has valuation zero at this place. Hence the relative algebraic closure of \(\kappa\) in \(E\) injects under reduction into \(\kappa\) over \(\kappa\). It is precisely \(\kappa\), proving regularity in characteristic zero.

**Regularity over the second coordinate.** Let \(J\) be the relative algebraic closure of \(\Omega(C)\) in \(E\). Its pointwise stabilizer in \(H\wr S_n\) is normal, since \(J\) is invariant. It contains inertia at every \(A=a_i\), by the same injectivity of reduction on \(J\).

At \(A=a_i\), the degree stays \(n\) and the reduction is divisible by \(P_{i+1}\). For \(i=n-1\) it equals \(\lambda_nD_n(C)P_n\). Otherwise, divide out \(P_{i+1}\). The quotient at \(C=b_{i+1}\) is a nonzero constant, and its leading coefficient vanishes simply there. Its reversal is Eisenstein, so it is separable and has no constant root over \(\Omega(C)\). This proves that the full reduction at \(A=a_i\) is separable and has exactly the constant roots \(c_0,\ldots,c_i\). For \(j\le i\), \(F(c_j)\) vanishes to order one at \(A=a_i\), since at \(C=b_0\) it equals \(\lambda_0Q_0(A)\). Thus the root tending to \(c_j\) meets it to first order.

Let \(D\) be the normal subgroup of \(H\) generated by the inertia groups above all the \(c_j\). We claim \(D^n\) fixes \(J\). At \(A=a_0\), only the block meeting \(c_0\) can ramify. The first-order contact gives its entire inertia by the tame radical calculation, and conjugation gives its normal closure in every coordinate. Proceed by induction at \(A=a_i\). Inertia projects onto the full inertia above \(c_i\) in that block, since \(Y-c_i\) has order one and inertia maps onto inertia in a Galois tower. The other possibly nontrivial components lie in the preceding inertia groups up to conjugacy. They can be canceled individually by the induction hypothesis. Conjugating again gives the new normal closure in every coordinate. This proves the claim.

The fixed field \(E^{D^n}\) is the compositum of \(L\) with the copies of \(M^D\). At \(A=a_{n-1}\) the base polynomial splits simply with roots \(c_j\), and \(M^D\) splits locally at each \(c_j\) because it is unramified there over algebraically closed constants. Thus \(E^{D^n}\) has residue \(\Omega(C)\) there. Reduction injects \(J\) into that residue field, proving \(J=\Omega(C)\). These arguments include \(n=1\).

**The two substitutions.** In characteristic zero, regularity over either field gives linear disjointness from every finite extension of that field. First substitute \(C=S(T_2)\), retaining the whole geometric group by regularity over \(\Omega(C)\). At an unramified point over \(b_0\), the parameter \(t=S(T_2)-b_0\) is a uniformizer and the residue remains \(\Omega(A)\). Thus the all-pole proof of regularity over \(\Omega(A)\) still applies. The substitution \(A=R(T_1)\) preserves the group as well. The [arithmetic degree comparison](native-parameter-cover-method.html#monomial-covers) proves the same arithmetic group and constants for all these changes.

### A second parameter with a moving multiplier {#moving-multiplier}

A further useful case is
\[
 A=R(T_1),\qquad C=z+\eta(T_1)T_2^b,
\]
where \(z\in k\) avoids \(b_0,\ldots,b_{n-1}\), \(\eta\in k(T_1)^\times\), \(b\in\mathbb Z\setminus\{0\}\). First use regularity over \(\Omega(A)\). At \(C=z\) the reduction has degree \(n\) and is separable over \(\Omega(A)\), since setting \(A=a_{n-1}\) gives \(\lambda_nD_n(z)P_n(Y)\). No root of that reduction lies in \(\Omega\), by the term \(\lambda_0 A^n\). These properties persist upon substituting \(R(T_1)\). Thus the whole composition has same-degree separable reduction. Its splitting field is unramified there, whereas the cyclic cover defined by \(C-z=\eta(T_1)T_2^b\) is totally ramified. This proves disjointness and all the assertions as before.

The argument also allows a moving \(z\in k(T_1)\) whenever this reduction test for the **composed** polynomial is checked on that particular divisor. Such a check is given for the [original Hahn shape coordinates](hahn-fixed-cutoff-groups.html#original-shapes).

## Monomial substitutions in the Newton coordinates {#newton-coordinates}

For \(n\ge2\) the entire theorem survives every dominant integral monomial substitution in \((A,C)\), with no additional restriction on the lists. For \(n=1\) the same conclusion holds if \((a_0,b_0)\ne(0,0)\).

By [adjugate descent](native-parameter-cover-method.html#monomial-covers) it suffices to work geometrically with \(A=U_1^D,\ C=U_2^D\) for all \(D\ge1\). If \(b_0\ne0\), the map \(U_2\mapsto U_2^D\) is unramified above \(b_0\), so the preceding two-substitution result applies. When \(n=1,\ b_0=0,\ a_0\ne0\), replace the target by \(1/(Y-c_0)\). The map becomes \(1/(G-c_0)\) with unchanged splitting groups and constants. Its target root is now a nonzero constant times \(C/(A-a_0)\), giving the preceding case with the two parameters exchanged.

It remains to consider \(n\ge2,\ b_0=0\), so \(b_1 b_{n-1}\ne0\). Regularity over \(\Omega(A)\) preserves the full group after the substitution in \(A\). The **base** splitting field is unramified at \(C=\infty\), since dividing \(F\) by \(C^n\) gives reduction \(\lambda_nP_n(Y)\). The cyclic cover \(C=U_2^D\) is totally ramified there. Thus the pulled-back base group remains \(S_n\).

The geometric group of the full composition after this extension is a normal subgroup of \(H\wr S_n\), by restriction to the intersection with the Galois power cover. It contains the inertia at \(C=b_{n-1}\), since the cover is unramified there. Conjugation in the original full group therefore still supplies \(N^n\).

Finally work above \(C=b_1\), also unramified in the power cover. Each preimage gives the same local calculation with residue field \(\Omega(U_1)\) and finite root \(y(U_1^D)\). The extension \(\Omega(U_1)/\Omega(y(U_1^D))\) is cyclic and totally ramified at infinity, since \(y\) is affine linear. Every nontrivial intermediate field ramifies there, whereas \(M^N\) is unramified there. Thus the two extensions are linearly disjoint. The finite block retains the full residue group \(H/N\), and the pole blocks still split. This proves the full wreath group as before. The [monomial change theorem](native-parameter-cover-method.html#monomial-covers) now gives all exponent matrices, multipliers and arithmetic assertions.

The degree-one hypothesis matters. With \(a_0=b_0=c_0=0\) the single root is a constant multiple of \(A/C\). After \(A=U_1^2,\ C=U_2^2\), composing with \(G(X)=X^2\) gives a split quadratic over algebraically closed constants.

## References and scope

[The Stacks Project, Tag 09E3](https://stacks.math.columbia.edu/tag/09E3) gives the decomposition and inertia formalism used at the degree drops. In particular [Tag 09EH](https://stacks.math.columbia.edu/tag/09EH) treats the extension fixed by inertia. For the regularity test over the first parameter see [Tag 037P](https://stacks.math.columbia.edu/tag/037P), together with separability in characteristic zero. The [earlier three-bases proof](three-newton-bases-fixed-cutoff-hahn-rational-compositions.html) treated irreducibility. The single finite root argument above determines the remaining quotient of the composition group.
