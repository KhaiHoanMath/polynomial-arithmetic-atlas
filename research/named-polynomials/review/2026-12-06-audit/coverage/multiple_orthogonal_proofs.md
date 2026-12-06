# Generic Galois groups for three multiple orthogonal families

Prepared 6 December 2026. The assertions are over rational function fields in independent parameters. They do not assert irreducibility at every numerical parameter specialization.

Fix an integer \(r\ge2\) and a multi-index \(\boldsymbol n=(n_1,\ldots,n_r)\) with positive integer entries; put \(N=\sum_jn_j\). The polynomials are monic type II multiple orthogonal polynomials, extended rationally in their parameters by the Rodrigues formulas below. Their original real orthogonality conditions are not restrictions on these generic coefficient fields.

## Two facts about specialization and Laguerre monodromy

**Separable specialization.** Let a monic polynomial have coefficients regular on an integral parameter space over an algebraically closed characteristic-zero field. On the open set where its discriminant is nonzero, the cover that orders all its roots is finite étale. On a normal parameter space, a connected component of this cover is the finite étale torsor for the generic Galois group. Pulling it back to any integral subvariety not contained in the discriminant locus again gives a finite étale torsor; a connected component has group equal to its stabilizer in the original group. Hence the specialized splitting group embeds in the generic group. All parameter spaces used below are open subsets of affine space and are normal; this argument applies in every codimension. Consequently a separable specialization with group \(S_N\) proves that the original degree-\(N\) polynomial has group \(S_N\). The same statement applies to a coefficientwise limit after a rational change of variables, when the normalized coefficients are regular at the limiting parameter.

**Generic Laguerre.** The group of \(L_N^{(a)}(X)\) over \(\overline{\mathbb Q}(a)\) is \(S_N\). Here is a direct proof, to make the uses of specialization explicit. For \(1\le k\le N\), the finite coefficient formula gives
\[
 L_N^{(-k)}(X)=\frac{(N-k)!}{N!}(-X)^k L_{N-k}^{(k)}(X),
 \qquad
 L_N^{(a)}(0)=\frac{(a+1)\cdots(a+N)}{N!}.
\]
The second expression has a simple zero at \(a=-k\); the first has one cluster of \(k\) roots at zero, and all other roots are nonzero and simple, by ordinary Laguerre orthogonality at parameter \(k>-1\). In the completed local field at \(a=-k\), the cluster factor is Eisenstein of degree \(k\). Tame inertia therefore gives one \(k\)-cycle, fixing every other root. In particular, for \(N\ge3\) the group contains an \(N\)-cycle, an \((N-1)\)-cycle, and a transposition. The first gives transitivity. The stabilizer of the point fixed by the \((N-1)\)-cycle is transitive on the other points, so the group is doubly transitive. Conjugates of the transposition give all transpositions, hence \(S_N\). The cases \(N=1,2\) follow directly from the same local argument.

Generic Jacobi also has geometric group \(S_N\): its coefficientwise Jacobi-to-Laguerre limit retains the free Laguerre parameter. More explicitly, let \(J_N^{(b,a)}\) be monic shifted Jacobi on \([0,1]\). The coefficient of \(X^j\) in \(s^{-N}J_N^{(1/s,a)}(sX)\) is
\[
 \frac{(-1)^{N+j}\binom Nj(a+j+1)_{N-j}}
 {\prod_{\ell=j}^{N-1}[1+s(N+a+1+\ell)]}.
\]
It is regular at \(s=0\) and becomes the coefficient of the monic \(L_N^{(a)}\). Thus the preceding specialization fact applies. This is the monic limit in Van Assche–Coussement (1.12), equivalently DLMF (18.7.21).

In both cases the arithmetic group over the corresponding rational function field contains the geometric group and is a subgroup of \(S_N\); thus it too is \(S_N\).

## Multiple Laguerre polynomials of the first kind

For independent \(\alpha_1,\ldots,\alpha_r\), define the monic polynomial by the published Rodrigues formula
\[
 (-1)^N L_{\boldsymbol n}^{\boldsymbol\alpha}(X)
 =e^X\prod_{j=1}^r
 \left[X^{-\alpha_j}D^{n_j}X^{n_j+\alpha_j}\right]e^{-X},
 \qquad D=\frac{d}{dX}.
\]
This is Van Assche–Coussement, §3.2, (3.34). Although written with exponentials and powers, it is a polynomial in \(X\) with coefficients polynomial in the parameters.

Put \(E=XD\). As operators on monomials,
\[
 A_{k,b}:=X^{-b}D^kX^{k+b}
   =(E+b+1)(E+b+2)\cdots(E+b+k).
\]
These operators commute. Write \(s_j=n_1+\cdots+n_{j-1}\) and specialize
\[
 \alpha_j=a+s_j\quad(1\le j\le r).
\]
Then
\[
 \prod_j A_{n_j,a+s_j}=A_{N,a}.
\]
The Rodrigues formula becomes that of the monic ordinary Laguerre polynomial \((-1)^N N!L_N^{(a)}(X)\). Because the original coefficients are polynomial in all \(\alpha_j\), this specialization has no pole; its discriminant is nonzero over \(\mathbb Q(a)\). The specialization theorem therefore gives
\[
 \operatorname{Gal}\!\left(L_{\boldsymbol n}^{\boldsymbol\alpha}/\mathbb Q(\alpha_1,\ldots,\alpha_r)\right)=S_N,
\]
and the geometric group is also \(S_N\). In particular the polynomial is irreducible.

The chosen parameter differences are integers, so the specialized orthogonality measures no longer form the original AT system. This causes no problem: the assertion uses the explicitly continued monic polynomial, whose coefficients and discriminant at the generic point of this specialization have just been checked.

## Jacobi–Piñeiro polynomials

For independent \(\alpha_0,\alpha_1,\ldots,\alpha_r\), their monic Rodrigues formula is
\[
 (-1)^N\prod_{j=1}^r(N+\alpha_0+\alpha_j+1)_{n_j}
 P_{\boldsymbol n}^{(\alpha_0,\boldsymbol\alpha)}(X)
 =(1-X)^{-\alpha_0}\prod_{j=1}^r A_{n_j,\alpha_j}
 (1-X)^{N+\alpha_0}.
\]
Here \((z)_k=z(z+1)\cdots(z+k-1)\). This is Van Assche–Coussement, §3.1, (3.24), with the Jacobi variable on \([0,1]\).

Make the same specialization \(\alpha_j=a+s_j\). The differential-operator product is \(A_{N,a}\), while the normalizing product telescopes to
\[
 \prod_j(N+\alpha_0+a+s_j+1)_{n_j}
   =(N+\alpha_0+a+1)_N.
\]
This is a nonzero element of \(\mathbb Q(\alpha_0,a)\), so the monic coefficients are regular at the generic point of the specialization. The resulting polynomial is precisely the degree-\(N\) monic Jacobi polynomial for weight \(X^a(1-X)^{\alpha_0}\). Its generic discriminant is nonzero and its geometric group is \(S_N\), as above. It follows that the Jacobi–Piñeiro polynomial is irreducible and has group \(S_N\) over both
\[
 \mathbb Q(\alpha_0,\alpha_1,\ldots,\alpha_r)
 \quad\text{and}\quad
 \overline{\mathbb Q}(\alpha_0,\alpha_1,\ldots,\alpha_r).
\]

For regularity, the only divisions used to make the Rodrigues output monic are by the displayed normalizing product. Its image is nonzero. Differentiating the powers and canceling \((1-X)^{\alpha_0}\) gives polynomial coefficients before that normalization. Thus no unmentioned division by differences \(\alpha_i-\alpha_j\) is involved.

## Multiple Laguerre polynomials of the second kind

For independent \(\alpha,c_1,\ldots,c_r\), their monic Rodrigues formula is
\[
 (-1)^N\left(\prod_jc_j^{n_j}\right)
 L_{\boldsymbol n}^{(\alpha,\boldsymbol c)}(X)
 =X^{-\alpha}\prod_{j=1}^r(D-c_j)^{n_j}X^{N+\alpha}.
\]
This is Van Assche–Coussement, §3.3, (3.37), using \(e^{c_jX}D^{n_j}e^{-c_jX}=(D-c_j)^{n_j}\).

Set \(c_1=\cdots=c_r=1\), leaving \(\alpha\) free. The operator product becomes \((D-1)^N\), and the normalization is \((-1)^N\). The result is exactly the monic ordinary Laguerre polynomial \((-1)^N N!L_N^{(\alpha)}(X)\). All coefficients are polynomial in \(\alpha,c_1,\ldots,c_r\) divided only by \(\prod c_j^{n_j}\); hence this specialization is regular. It is also separable at its generic point. Therefore the original polynomial is irreducible with arithmetic and geometric group \(S_N\) over the stated independent-parameter fields.

As for the first kind, coalescing the weights is an algebraic specialization of the Rodrigues formula; uniqueness of a multiple-orthogonality problem with coalesced weights is neither assumed nor needed.

## A named alias already covered: generalized Dunkl–Hermite

The one-parameter generalized Hermite family, orthogonal for \(|X|^{2\mu}e^{-X^2}\) when \(\mu>-1/2\), satisfies
\[
 H_{2m}^{\mu}(X)=(-1)^m2^{2m}m!L_m^{(\mu-1/2)}(X^2),
 \qquad
 H_{2m+1}^{\mu}(X)=(-1)^m2^{2m+1}m!X L_m^{(\mu+1/2)}(X^2).
\]
See Dehghani–Mojaveri–Shirin–Saedi, §2, (3a)–(3b); this normalization reduces to physicists' Hermite at \(\mu=0\). For \(m\ge1\) and independent \(\mu\), division by the forced \(X\) in odd degree gives the existing catalogue row “Generic generalized Laguerre polynomial with squared argument,” under the invertible parameter shift \(t=\mu+\delta-1/2\). Add this named alias and its source rather than a duplicate row. The group is therefore already proved to be \(C_2\wr S_m\), both arithmetically and geometrically, and the residual is irreducible.

For a direct check, the pair action is the generic Laguerre \(S_m\). At \(t=-1\), \(L_m^{(t)}(X^2)\) has exactly one double root at \(X=0\), the remaining roots are simple and nonzero, and its constant term has valuation one in \(t+1\). Local inertia is a single pair flip. The pair-flip lemma proves the full signed group. This is a named identification of an existing theorem, not an extra counted family.

## Primary references

- W. Van Assche and E. Coussement, *Some classical multiple orthogonal polynomials*, Journal of Computational and Applied Mathematics **127**(1–2) (2001), 317–347. DOI: [10.1016/S0377-0427(00)00503-3](https://doi.org/10.1016/S0377-0427(00)00503-3). [Author preprint](https://arxiv.org/pdf/math/0103131), §3.1, (3.24); §3.2, (3.34); §3.3, (3.37). These are the primary definitions and Rodrigues identities; the arithmetic group deductions above are supplied here.
- NIST Digital Library of Mathematical Functions, [18.5.12](https://dlmf.nist.gov/18.5.E12) (finite Laguerre coefficient formula), [18.7.21](https://dlmf.nist.gov/18.7.E21) (Jacobi-to-Laguerre limit). The normalization in this note is explicitly monic.
- A. Dehghani, B. Mojaveri, S. Shirin and M. Saedi, *Cat-States in the Framework of Wigner-Heisenberg Algebra*, [arXiv:1603.08801](https://arxiv.org/pdf/1603.08801), §2, (3a)–(3b), printed p. 4, for the generalized Hermite/Laguerre identification. For the established Dunkl-classical terminology, see Y. Ben Cheikh and M. Gaied, *Characterization of the Dunkl-classical symmetric orthogonal polynomials*, Applied Mathematics and Computation **187**(1) (2007), 105–114, DOI [10.1016/j.amc.2006.08.108](https://doi.org/10.1016/j.amc.2006.08.108), Definition 1.1 and Theorem 1.4.
