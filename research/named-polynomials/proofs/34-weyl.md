# Characteristic polynomials and Weyl groups


## Reciprocal and anti-reciprocal polynomials {#proof-weyl--reciprocal-and-anti-reciprocal-polynomials}


Let $z_1,\ldots,z_m$ be independent indeterminates and $u_i=z_i+z_i^{-1}$. The polynomial
\[
P(X)=\prod_{i=1}^m (X^2-u_iX+1)
\]
is the generic monic reciprocal polynomial of degree $2m$ with constant term $1$. Indeed its first $m$ coefficients determine the elementary symmetric functions of the $u_i$ successively, with leading coefficients $\pm1$. Over their rational function field $P$ is irreducible with group $W_m=C_2^m\rtimes S_m$. The involutions $z_i\mapsto z_i^{-1}$ act independently, and permutations of the indices permute the pairs. The ordered $u_i$ give degree $m!$ and adjoining the $z_i$ costs at most $2^m$. The indicated automorphisms attain this entire bound. The action is transitive. [Rivin, *Large Galois groups with applications to Zariski density*, section on reciprocal polynomials](https://arxiv.org/abs/1312.3009)

The generic monic reciprocal polynomial of odd degree is $(X+1)P(X)$; the generic monic anti-reciprocal polynomial of odd degree is $(X-1)P(X)$. In even degree $2m\ge2$ an anti-reciprocal polynomial has the form $(X^2-1)P_{2m-2}(X)$. In each case division by the displayed factor gives a bijection of coefficient spaces. The positive-degree remaining factor is therefore irreducible with the signed group indicated by its number of pairs. For a constant residual the splitting group is trivial.


## Symplectic and special orthogonal matrices {#proof-weyl--symplectic-and-special-orthogonal-matrices}


Let the ground field be the rational function field $\mathbb Q(G)$ of the indicated algebraic group, and let $g$ be its generic element. For $G=\mathrm{Sp}_{2m}$ the characteristic polynomial on the standard representation is irreducible with group $W_m$. For $G=\mathrm{SO}(Q)$ with a nondegenerate rational quadratic form in $2m+1$ variables, the fixed eigenvalue $1$ leaves an irreducible factor of degree $2m$ with the same signed group.

Here is the geometric argument. Over algebraically closed constants, take a maximal torus $T$ and restrict to its generic regular elements. The conjugation map
\[
(G/T)\times T_{\mathrm{reg}}\longrightarrow G_{\mathrm{reg,ss}},
\qquad (gT,t)\longmapsto gtg^{-1}
\]
has Weyl group $W=N_G(T)/T$ acting simply transitively in each geometric fiber. This follows from the uniqueness of the maximal torus centralizing a regular semisimple element. The source is irreducible, so its function field is a Galois extension with group $W$. On the diagonal torus the eigenvalues are $z_i,z_i^{-1}$, together with $1$ in odd orthogonal degree. The action on the nonconstant weights is faithful, making this extension their splitting field. For types $B_m,C_m$ the Weyl group permutes the pairs and reverses any selection of them. Reciprocity also gives the arithmetic upper bound $W_m$, hence equality. [Jouve–Kowalski–Zywina, *Splitting fields of characteristic polynomials of random elements in arithmetic groups*, §2, Proposition 2.1](https://arxiv.org/abs/1008.3662)

[]{#proof-weyl--the-discriminant-character-in-even-orthogonal-dimension}For $\mathrm{SO}(Q)$ in $2m$ variables put $\delta=(-1)^m\det Q$, defined modulo rational squares. With $m\ge2$ the full generic characteristic polynomial is irreducible. Its geometric group $W(D_m)$ consists of the signed permutations with evenly many inversions. Its arithmetic group is $W(D_m)$ when $\delta$ is a rational square and $W_m$ otherwise. To see the difference set $D=\prod_i(z_i-z_i^{-1})$ after choosing one member of each pair. The matrix $Q(g-g^{-1})$ is skew-symmetric and
\[
\operatorname{Pf}\!\bigl(Q(g-g^{-1})\bigr)^2
=\det Q\det(g-g^{-1})=\delta D^2.
\]
The Pfaffian belongs to the base field. Thus the quadratic character on $D$ cuts out the constant extension by $\sqrt{\delta}$. Since $\mathrm{SO}(Q)$ is geometrically integral, its rational function field introduces no algebraic constants. This decides whether the arithmetic group contains the other coset of $W(D_m)$ in $W_m$. The geometric group already acts transitively on the $2m$ weights, because it can invert one chosen pair together with a second. At $m=1$ the split torus instead gives two rational roots, while a nonsplit torus gives a conjugate pair over $\mathbb Q(\sqrt\delta)$.

The same conclusion holds for the characteristic polynomial of a generic $Q$-skew-adjoint matrix $A$, after removing the forced zero root in odd degree. On dense open sets the Cayley transform $g=(I+A)(I-A)^{-1}$ and its inverse identify the two rational function fields. They carry each eigenvalue $\lambda$ to $(1+\lambda)/(1-\lambda)$, so the splitting fields agree with their permutation actions.


## The adjoint characteristic polynomial {#proof-weyl--the-adjoint-characteristic-polynomial}


Let $\mathfrak g$ be a split simple Lie algebra of rank $r$ over $\mathbb Q$, and take $x$ generic in $\mathfrak g$. Over $\mathbb Q(\mathfrak g)$ the polynomial $\det(T-\operatorname{ad}x)$ has factor $T^r$. Its nonzero roots are the roots of the associated root system evaluated at a generic point of a Cartan subalgebra. They are distinct. Replacing $T_{\mathrm{reg}}$ by the regular part of the Cartan subalgebra in the conjugation argument gives the splitting field with group $W$. For the split Lie algebra this construction and the Weyl action are defined over $\mathbb Q$. The irreducible factors correspond to the distinct root lengths, and each factor has splitting group $W$. In fact each length orbit spans the irreducible reflection representation; an element fixing that orbit pointwise acts trivially. [Y. Sun, *Grothendieck's simultaneous resolution and the Springer correspondence*, §2.2, Proposition 2.2](https://gauss.math.yale.edu/~il282/springer.pdf)

| Type | Degrees of factors on nonzero roots |
|:--|:--|
| $A_r$ | $r(r+1)$ |
| $B_r,C_r$ ($r\ge2$) | $2r,\ 2r(r-1)$ |
| $D_r$ ($r\ge4$) | $2r(r-1)$ |
| $E_6,E_7,E_8$ | $72,\ 126,\ 240$, respectively |
| $F_4$ | $24,\ 24$ |
| $G_2$ | $6,\ 6$ |

In type $E_8$ there is also a concrete integral specialization: Jouve, Kowalski and Zywina give a degree-240 polynomial over the rationals with the full Weyl group on the roots. Their specialization is certified in their paper. [Jouve–Kowalski–Zywina, *J. Théor. Nombres Bordeaux* 20 (2008), 761–782, Theorem 1.1](https://doi.org/10.5802/jtnb.649)


## Minuscule characters and half-spin representations {#proof-weyl--minuscule-characters-and-half-spin-representations}


For a split simply connected simple group, let $V_\lambda$ be an irreducible representation of nonzero minuscule highest weight. Its weights occur with multiplicity one and form one $W$-orbit. The distinct weight characters take distinct values at the generic point of the torus. Their orbit spans the reflection representation over $\mathbb Q$, so $W$ acts faithfully on it. The preceding cover therefore proves that the generic characteristic polynomial of $g$ on $V_\lambda$ is irreducible and its arithmetic and geometric groups are $W$ in this weight action. [P. Etingof, MIT 18.755, Lecture 4, *Fundamental and Minuscule Weights*](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/resources/mit18_755_s24_lec04_pdf/)

In type $A_r$ this includes $\bigwedge^k$ of the defining representation, of degree $\binom{r+1}{k}$, $1\le k\le r$. The spin representation in type $B_r$ gives degree $2^r$, and the two half-spin representations in type $D_r$ give degree $2^{r-1}$ each. In the latter case the sign vectors indexing a single orbit have one prescribed parity. The two minuscule $E_6$ representations give irreducibles of degree $27$, and the $E_7$ representation gives degree $56$. These statements concern the generic element of the indicated split group. [B. Moonen, *Notes on Mumford–Tate groups*, Table 3, p. 27](https://www.math.ru.nl/personal/bmoonen/Lecturenotes/CEBnotesMT.pdf)
