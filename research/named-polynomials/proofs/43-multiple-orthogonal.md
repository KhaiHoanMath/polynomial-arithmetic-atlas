# Generic multiple orthogonal polynomials

Prepared 6 December 2026. The assertions are over rational function fields in independent parameters. They do not assert irreducibility at every numerical parameter specialization.

Fix an integer \(r\ge2\) and a multi-index \(\boldsymbol n=(n_1,\ldots,n_r)\) with positive integer entries; put \(N=\sum_jn_j\). The polynomials are monic type II multiple orthogonal polynomials, extended rationally in their parameters by the Rodrigues formulas below. Their original real orthogonality conditions are not restrictions on these generic coefficient fields.

## Two facts about specialization and Laguerre monodromy {#proof-multiple--two-facts-about-specialization-and-laguerre-monodromy}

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

## Multiple Laguerre polynomials of the first kind {#proof-multiple--multiple-laguerre-polynomials-of-the-first-kind}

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

## Jacobi–Piñeiro polynomials {#proof-multiple--jacobipineiro-polynomials}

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

## Multiple Laguerre polynomials of the second kind {#proof-multiple--multiple-laguerre-polynomials-of-the-second-kind}

For independent \(\alpha,c_1,\ldots,c_r\), their monic Rodrigues formula is
\[
 (-1)^N\left(\prod_jc_j^{n_j}\right)
 L_{\boldsymbol n}^{(\alpha,\boldsymbol c)}(X)
 =X^{-\alpha}\prod_{j=1}^r(D-c_j)^{n_j}X^{N+\alpha}.
\]
This is Van Assche–Coussement, §3.3, (3.37), using \(e^{c_jX}D^{n_j}e^{-c_jX}=(D-c_j)^{n_j}\).

Set \(c_1=\cdots=c_r=1\), leaving \(\alpha\) free. The operator product becomes \((D-1)^N\), and the normalization is \((-1)^N\). The result is exactly the monic ordinary Laguerre polynomial \((-1)^N N!L_N^{(\alpha)}(X)\). All coefficients are polynomial in \(\alpha,c_1,\ldots,c_r\) divided only by \(\prod c_j^{n_j}\); hence this specialization is regular. It is also separable at its generic point. Therefore the original polynomial is irreducible with arithmetic and geometric group \(S_N\) over the stated independent-parameter fields.

As for the first kind, coalescing the weights is an algebraic specialization of the Rodrigues formula; uniqueness of a multiple-orthogonality problem with coalesced weights is neither assumed nor needed.

## A named alias already covered: generalized Dunkl–Hermite {#proof-multiple--a-named-alias-already-covered-generalized-dunklhermite}

The one-parameter generalized Hermite family, orthogonal for \(|X|^{2\mu}e^{-X^2}\) when \(\mu>-1/2\), satisfies
\[
 H_{2m}^{\mu}(X)=(-1)^m2^{2m}m!L_m^{(\mu-1/2)}(X^2),
 \qquad
 H_{2m+1}^{\mu}(X)=(-1)^m2^{2m+1}m!X L_m^{(\mu+1/2)}(X^2).
\]
See Dehghani–Mojaveri–Shirin–Saedi, §2, (3a)–(3b); this normalization reduces to physicists' Hermite at \(\mu=0\). For \(m\ge1\) and independent \(\mu\), division by the forced \(X\) in odd degree gives the existing catalogue row “Generic generalized Laguerre polynomial with squared argument,” under the invertible parameter shift \(t=\mu+\delta-1/2\). Add this named alias and its source rather than a duplicate row. The group is therefore already proved to be \(C_2\wr S_m\), both arithmetically and geometrically, and the residual is irreducible.

For a direct check, the pair action is the generic Laguerre \(S_m\). At \(t=-1\), \(L_m^{(t)}(X^2)\) has exactly one double root at \(X=0\), the remaining roots are simple and nonzero, and its constant term has valuation one in \(t+1\). Local inertia is a single pair flip. The pair-flip lemma proves the full signed group. This is a named identification of an existing theorem, not an extra counted family.

## Primary references {#proof-multiple--primary-references}

- W. Van Assche and E. Coussement, *Some classical multiple orthogonal polynomials*, Journal of Computational and Applied Mathematics **127**(1–2) (2001), 317–347. DOI: [10.1016/S0377-0427(00)00503-3](https://doi.org/10.1016/S0377-0427(00)00503-3). [Author preprint](https://arxiv.org/pdf/math/0103131), §3.1, (3.24); §3.2, (3.34); §3.3, (3.37). These are the primary definitions and Rodrigues identities; the arithmetic group deductions above are supplied here.
- NIST Digital Library of Mathematical Functions, [18.5.12](https://dlmf.nist.gov/18.5.E12) (finite Laguerre coefficient formula), [18.7.21](https://dlmf.nist.gov/18.7.E21) (Jacobi-to-Laguerre limit). The normalization in this note is explicitly monic.
- A. Dehghani, B. Mojaveri, S. Shirin and M. Saedi, *Cat-States in the Framework of Wigner-Heisenberg Algebra*, [arXiv:1603.08801](https://arxiv.org/pdf/1603.08801), §2, (3a)–(3b), printed p. 4, for the generalized Hermite/Laguerre identification. For the established Dunkl-classical terminology, see Y. Ben Cheikh and M. Gaied, *Characterization of the Dunkl-classical symmetric orthogonal polynomials*, Applied Mathematics and Computation **187**(1) (2007), 105–114, DOI [10.1016/j.amc.2006.08.108](https://doi.org/10.1016/j.amc.2006.08.108), Definition 1.1 and Theorem 1.4.


## Multiple Hermite polynomials with independent centers {#proof-multiple--multiple-hermite-polynomials-with-independent-centers}

**Contribution in these notes — Khai-Hoan Nguyen-Dang.** We prove generic irreducibility for every positive multi-index with at least two entries, and determine the arithmetic groups in odd total degree and in the balanced two-center case. We also determine the geometric group if an entry equals one or the odd-degree discriminant criterion below applies. The definition and classical Hermite identities come from the existing literature; the deductions for the independent-center family are proved below.

The statements below concern rational function fields in independent parameters. They do not assert irreducibility at every tuple of numerical centers. The family is the monic type II multiple Hermite family for the weights \(e^{-X^2+c_jX}\); see Van Assche–Coussement, *Some classical multiple orthogonal polynomials*, §3.4, printed pp. 15–16, [DOI](https://doi.org/10.1016/S0377-0427(00)00503-3), [author text](https://arxiv.org/pdf/math/0103131).

### Definition and the heat operator {#proof-multiple--definition-and-the-heat-operator}

Fix \(r\ge2\), positive integers \(n_1,\ldots,n_r\), and \(N=\sum_jn_j\). Put \(a_j=c_j/2\), and define the finite operator
\[
\mathcal T=\exp(-D^2/4)=\sum_{k\ge0}\frac{(-1)^kD^{2k}}{4^k k!},\qquad D=d/dX.
\]
The sum terminates on every polynomial. The monic multiple Hermite polynomial is
\[
H_{\boldsymbol n}(X;\boldsymbol a)
=\mathcal T\prod_{j=1}^r(X-a_j)^{n_j}.
\tag{1}
\]
For completeness, \(\mathcal T X\mathcal T^{-1}=X-D/2\), so the right side is \(\prod_j(X-a_j-D/2)^{n_j}1\). The raising operators commute, since they differ only by scalar constants. On multiplying by \(e^{-X^2+c_jX}\), the \(j\)-th operator becomes \(-D/2\). Integration by parts therefore gives the required \(n_j\) orthogonality conditions for the \(j\)-th weight at distinct real centers. This identifies (1) with the named family, and (1) extends it polynomially to all parameter values.

Write \(h_s=\mathcal T X^s=2^{-s}H_s^{\mathrm{phys}}(X)\) for the monic physicists' Hermite polynomial. For $s\ge2$, its residual after removing \(X\) in odd degree is irreducible over \(\mathbb Q\). Its full group on the nonzero roots is \(W_{\lfloor s/2\rfloor}\), by the Hermite chapter of this companion. Also
\[
h_{2k}(0)=(-1)^k\frac{(2k)!}{4^k k!}\ne0,
\qquad h_{2k+1}(0)=0.
\tag{2}
\]

### Irreducibility at every multi-index over the rational parameter field {#proof-multiple--irreducibility-at-every-multi-index-over-the-rational-parameter-field}

**Theorem.** For every positive multi-index with at least two entries, \(H_{\boldsymbol n}\) is irreducible over \(\mathbb Q(a_1,\ldots,a_r)\).

Let \(R=\mathbb Q[a_1,\ldots,a_r]\). Since (1) is monic, a factorization over its fraction field has monic factors in the integrally closed ring \(R[X]\). Setting every \(a_j=0\) gives \(h_N\), without lowering the degree of either factor. If \(N\) is even, the irreducibility of \(h_N\) immediately rules this out.

If \(N\) is odd, \(h_N=X(h_N/X)\), with its second factor irreducible and of degree \(N-1\). Since \(N\ge3\), any factorization of (1) must therefore include a monic linear factor, or equivalently a root \(b\in R\). The coefficient of \(X^k\) in (1) has total parameter degree at most \(N-k\). If \(b\) had total degree \(d>1\), its term \(b^N\) would have degree \(Nd\), larger than every other term of \(H_{\boldsymbol n}(b)\). Thus \(d\le1\).

The homogeneous part of total degree \(N\) in \((X,\boldsymbol a)\) is \(\prod_j(X-a_j)^{n_j}\). Hence the degree-one part of \(b\) must equal one of the \(a_j\); a constant root is impossible by the same homogeneous identity. At \(\boldsymbol a=0\), its constant part is a rational root of \(h_N\), and must be zero. The only candidates are therefore \(b=a_j\).

Fix such a candidate. Specialize \(a_j=0\) and every other center to a single variable \(u\). Set \(M=N-n_j\ge1\). Evaluation of (1) at zero becomes
\[
\sum_{k=0}^{M}\binom Mk(-u)^{M-k}h_{n_j+k}(0).
\tag{3}
\]
If \(n_j\) is even, the leading coefficient, at \(k=0\), is nonzero by (2). If \(n_j\) is odd, the first nonzero coefficient is the one at \(k=1\), again by (2). Expression (3) is therefore nonzero. None of the candidates is a root, completing the proof.

### Exact arithmetic groups in odd degree and balanced two-center degree {#proof-multiple--exact-arithmetic-groups-in-odd-degree-and-balanced-two-center-degree}

If \(N=2m+1\) is odd, the specialization at all centers zero is separable and has group \(W_m\) on \(2m\) roots, fixing zero. This embeds into the generic arithmetic group \(G\le S_N\). The irreducibility just proved makes \(G\) transitive. A point stabilizer contains \(W_m\), which acts transitively on the remaining \(N-1\) points, so \(G\) is doubly transitive. It also contains an individual pair flip, a transposition. Conjugating that transposition by the doubly transitive group gives every transposition. Thus
\[
\operatorname{Gal}\bigl(H_{\boldsymbol n}/\mathbb Q(\boldsymbol a)\bigr)=S_N
\quad(N\text{ odd}).
\tag{4}
\]

For \(r=2\) and \(\boldsymbol n=(m,m)\), set \(b=(a_1+a_2)/2\) and \(v=(a_1-a_2)/2\). Translation commutes with \(\mathcal T\), so
\[
H_{m,m}(b+Y)=\mathcal T_Y(Y^2-v^2)^m
\]
is even in \(Y\). Its roots form \(m\) opposite pairs about the rational-function center \(b\), giving the upper bound \(W_m\). Separability and the absence of a central root follow, for example, from the specialization \(v=0\), which gives \(h_{2m}\). This specialization has the full arithmetic group \(W_m\). Consequently
\[
\operatorname{Gal}\bigl(H_{m,m}/\mathbb Q(a_1,a_2)\bigr)=W_m.
\tag{5}
\]
For \(m\ge2\), (5) excludes \(S_{2m}\). This is why a generic full symmetric assertion for all multiple Hermite multi-indices would be false.

### Arithmetic and geometric groups when an index equals one {#proof-multiple--arithmetic-and-geometric-groups-when-an-index-equals-one}

If at least one \(n_j=1\), both groups are \(S_N\). Specialize every other center to zero and retain its center \(u\). Formula (1) becomes
\[
H_{N-1,1}(X;0,u)=h_N(X)-u h_{N-1}(X).
\]
The Hermite recurrence and derivative identity give, for \(R=h_N/h_{N-1}\),
\[
R'=2R^2-2XR+N.
\tag{6}
\]
The corresponding discriminant formula for a linear combination of consecutive physicists' Hermite polynomials is classical: see [Sawa–Uchida, *J. Math. Soc. Japan* 71 (2019), Theorem 3.8, equation (3.9), pp. 846–847](https://doi.org/10.2969/jmsj/79877987), [published text](https://www.jstage.jst.go.jp/article/jmath/71/3/71_831/_pdf). We use (6) directly to identify the ramification of the pencil.

The numerator and denominator are coprime, the poles of \(R\) are simple, and infinity is also a simple pole. Thus they are unramified. At a finite critical point with value \(v\), (6) gives
\[
v\ne0,\qquad X=v+\frac{N}{2v},\qquad R''=-2v\ne0.
\]
Each critical point is simple, and its value determines it uniquely. Consequently the connected degree-\(N\) cover defined by \(R\) has exactly one simple ramification point above each branch value. Its monodromy is transitive and generated by transpositions, hence is \(S_N\). This proves the geometric group at the specialized pencil. The specialization preserves degree and separability, so the same full geometric group occurs at the independent centers. The arithmetic group is then also \(S_N\).

### A further geometric criterion in odd degree {#proof-multiple--a-further-geometric-criterion-in-odd-degree}

Suppose \(N\ge3\) is odd. Partition the multi-index entries into two nonempty sets with sums \(m,n\), so \(m+n=N\). If
\[
 C_{m,n}=\frac{N!\,\lfloor m/2\rfloor!\,\lfloor n/2\rfloor!}
 {\lfloor N/2\rfloor!\,m!\,n!}
 \notin\mathbb Q^{*2},
 \tag{7}
\]
then the geometric group is also \(S_N\). In particular, this holds if an entry equals two and \(N\) is not a square, because \(C_{2,N-2}=N\). This is a sufficient criterion: a square value in (7) does not imply a smaller group.

To prove it, put \(d_s=\operatorname{disc}(h_s)\). The Hermite recurrence and derivative identity give
\[
 d_s=2^{-s(s-1)/2}\prod_{j=1}^s j^j,
 \qquad [d_s]=\left[\frac{s!}{\lfloor s/2\rfloor!}\right]
 \text{ in }\mathbb Q^*/\mathbb Q^{*2}.
 \tag{8}
\]
Indeed \(h_s'=s h_{s-1}\) and
\(\operatorname{Res}(h_s,h_{s-1})
 =(-(s-1)/2)^{s-1}\operatorname{Res}(h_{s-1},h_{s-2})\)
prove the first formula by induction; the second follows by retaining only odd exponents. These are the classical identities in [DLMF Table 18.9.1 and (18.9.25)](https://dlmf.nist.gov/18.9), in monic normalization.

Specialize the centers in the two sets to zero and \(u\), respectively, and let
\[
 D_{m,n}(u)=\operatorname{disc}_X\left(\mathcal T X^m(X-u)^n\right).
\]
Then \(D_{m,n}(0)=d_N\), while \(\deg D_{m,n}=2mn\) and its leading coefficient is \(d_m d_n\). For the assertion at infinity, use \(v=1/u\): the two root clusters tend to the simple roots of \(h_m(X)\) and \(h_n(X-u)\). Hensel lifting gives roots \(\xi_i+O(v)\) and \(u+\eta_j+O(v)\). Their within-cluster squared differences tend to \(d_m d_n\), and their \(mn\) cross-cluster squared differences contribute \(u^{2mn}\). This also fixes the sign and scalar of the leading coefficient.

If the generic discriminant were a square over \(\overline{\mathbb Q}(\boldsymbol a)\), every absolute irreducible factor would have even exponent. Thus its factorization over \(\mathbb Q\) would have even exponents as well, giving \(cQ(\boldsymbol a)^2\) with \(c\in\mathbb Q^*\), \(Q\in\mathbb Q[\boldsymbol a]\). The displayed specialization is nonzero at zero, so the ratio of its constant and leading coefficients would be a rational square. But that ratio is \(d_N/(d_m d_n)\), whose squareclass is \([C_{m,n}]\) by (8), a contradiction. Hence the geometric group is not contained in \(A_N\). It is normal in the already proved arithmetic group \(S_N\); every proper normal subgroup of \(S_N\) is contained in \(A_N\) for odd \(N\ge5\), and for \(N=3\) the only proper normal subgroups are \(1,A_3\). The geometric group is therefore \(S_N\).

For example, the splits \((m,n)=(2,3),(2,5),(3,4)\) give \(C_{m,n}=5,7,35/3\), respectively. The criterion proves geometric \(S_5,S_7,S_7\). At \((2,7)\), it gives the square \(9\), so this criterion alone gives no conclusion.

**Corollary (two entries equal to two).** If at least two multi-index entries equal two and the total degree \(N\) is odd, the geometric group is \(S_N\). The available subset sums two and four give \(C_{2,N-2}=N\) and \(C_{4,N-4}=N(N-2)/3\). If \(N\) is not a square, use the first value. If it is a square, then \(3\nmid N-2\), so the second value has odd \(3\)-adic valuation \(v_3(N)-1\) and is a rational nonsquare. In particular this settles every multi-index \((2,2,n)\) with odd positive \(n\).

For even multi-indices with no entry equal to one outside the balanced two-center case, or for geometric groups outside the cases just proved, the present note makes no uniform exact-group claim. The catalogue therefore records the family group status as **Partial**, while rational-function-field irreducibility is **Proved**. These deductions are supplied in the companion; the multiple-orthogonality literature is used for the definition, not credited with the group results.
