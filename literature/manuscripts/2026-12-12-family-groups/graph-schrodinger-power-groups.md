# Graph Schrödinger polynomials: every potential and spectral power

Fix a symmetric matrix \(A=(a_{ij})\in M_N(k_0)\), where \(k_0\) has characteristic zero. Its support graph has an edge \(ij\), \(i\ne j\), precisely when \(a_{ij}\ne0\). The entries of \(A\) are fixed; the potentials \(z_1,\ldots,z_N\) are algebraically independent. No reality or positivity assumption is needed.

For positive integers \(d,b_1,\ldots,b_N\), set
\[
 P(X)=\det\!\left(X^dI-A-\operatorname{diag}(z_1^{b_1},\ldots,z_N^{b_N})\right).
\]

<span id="graph-schrodinger-power-groups-theorem"></span>

## 1. Complete theorem

If the support is connected and \(N\ge2\), then \(P\) is irreducible of degree \(dN\), and its geometric group is
\[
 \operatorname{Gal}(P/\overline{k_0}(\mathbf z))
   =C_d\wr S_N=C_d^N\rtimes S_N.
\]
The group permutes the \(N\) eigenvalue blocks and independently rotates their \(d\) roots.

The exact arithmetic constants are \(k_0(\mu_d)\), and
\[
 \operatorname{Gal}(P/k_0(\mathbf z))
 =C_d^N\rtimes
   \left(S_N\times\operatorname{Gal}(k_0(\mu_d)/k_0)\right).
\]
The last factor multiplies every rotation coordinate by the same cyclotomic exponent.

All disconnected and singleton cases are classified in Section 4. The theorem holds for every matrix in the stated connected symmetric scope and every positive exponent vector. It is a function-field theorem; it does not assert these groups after assigning numerical values to the independent potentials.

## 2. The folded determinant has group \(S_N\)

Work first over an algebraically closed field \(C\) of characteristic zero, and use unpowered potentials \(\mathbf t\). Write
\[
 f(Y,\mathbf t)=\det(YI-A-\operatorname{diag}\mathbf t),
 \qquad D(\mathbf t)=\det(A+\operatorname{diag}\mathbf t).
\]

### 2.1. Connectedness gives irreducibility

The polynomial \(D\) is multiaffine. In any factorization of a multiaffine polynomial over a domain, each variable belongs to at most one factor: degrees in that variable add. Since the top monomial of \(D\) is \(\prod_i t_i\), a nontrivial factorization partitions the variables into two nonempty sets. Normalize the top coefficient of each factor to one.

If \(i,j\) lie in opposite parts, the coefficient omitting \(t_i\) is \(a_{ii}\), and similarly for \(j\). A product of the two factors would therefore have coefficient \(a_{ii}a_{jj}\) on the monomial omitting both \(t_i,t_j\). The determinant instead gives \(a_{ii}a_{jj}-a_{ij}^2\). Hence \(a_{ij}=0\) across the partition, contrary to connectedness. Thus \(D\) is irreducible.

The simultaneous substitution \(t_i\mapsto t_i-Y\) is a polynomial-ring automorphism, and it carries \(D\), up to a nonzero constant, to \(f\). Thus \(f\) is irreducible in \(C(\mathbf t)[Y]\).

### 2.2. A potential at infinity gives a point stabilizer

Induct on \(N\). Choose a leaf of a spanning tree, so that deleting the corresponding vertex \(v\) leaves the induced support connected. As \(t_v\to\infty\), one root has expansion
\[
 Y=t_v+a_{vv}+O(t_v^{-1}),
\]
and the remaining \(N-1\) roots lift the distinct generic eigenvalues of the principal deletion matrix with its independent potentials.

Over \(C(\mathbf t_{\ne v})((t_v^{-1}))\), Hensel lifting fixes the large root and realizes the splitting group of the deletion on the bounded roots. By induction this gives \(S_{N-1}\) fixing one point inside the generic group. Irreducibility supplies transitivity. Orbit-stabilizer then gives a group of order at least \(N(N-1)!=N!\), so the group is \(S_N\). For \(N=2\), irreducibility already gives \(S_2\).

## 3. Coordinate powers preserve the quotient and all radicals

Let \(\Delta(\mathbf t)=\operatorname{disc}_Y f\). Adding the same scalar \(s\) to all potentials translates every eigenvalue, so
\[
 \Delta(t_1+s,\ldots,t_N+s)=\Delta(\mathbf t).
\]
No coordinate \(t_i\) can divide \(\Delta\): otherwise every translate \(t_i-c\) would divide it, an impossibility for a nonzero polynomial. The splitting cover of the monic polynomial \(f\) is therefore unramified at every coordinate divisor. The coordinate-power ramification lemma gives \(S_N\) after every \(t_i=z_i^{b_i}\).

The norm of the folded roots is \(D\). It is irreducible and noncoordinate. Moreover \(D\) and \(\Delta\) are coprime. If \(D\mid\Delta\), translation invariance would make every \(D(\mathbf t+s)\) divide \(\Delta\). These are infinitely many pairwise nonassociate irreducible polynomials: their common top term is \(\prod_i t_i\), whereas their degree-\((N-1)\) part changes by
\[
 s\sum_i\prod_{j\ne i}t_j.
\]
This is impossible.

The power map is finite étale on the torus, so the pullback \(D(\mathbf z^{\mathbf b})\) is reduced there. It has no coordinate factor, and no component is contained in the pullback discriminant. At a generic zero of any component, the folded splitting field is unramified and precisely one eigenvalue has valuation one; all other eigenvalues are units. Conjugating the place by \(S_N\) gives an isolating valuation for each eigenvalue.

If the powered folded eigenvalues are \(\lambda_1,\ldots,\lambda_N\), these valuations imply
\[
 \prod_i\lambda_i^{e_i}\in L^{\times d}
 \quad\Longrightarrow\quad d\mid e_i\ \text{for every }i.
\]
Kummer theory gives the full radical kernel \(C_d^N\). Together with the quotient \(S_N\), this proves the full wreath product and its transitive action. The [shared norm-and-discriminant criterion](torus-power-galois-criteria.html) gives an equivalent proof.

The arithmetic assertion follows by the natural root-label upper bound. The splitting field contains \(\mu_d\), and the full geometric group has order \(d^N N!\). The upper bound has that order times \([k_0(\mu_d):k_0]\); the forced constants attain it, so there are no additional constants.

## 4. Complete component and singleton boundaries

A disconnected support matrix is block diagonal after a simultaneous row and column permutation. Its polynomial is the product of the component polynomials. Components with at least two vertices have the group and irreducibility above.

For a singleton with diagonal entry \(c\), the polynomial is
\[
 X^d-z^b-c.
\]

If \(c\ne0\), the radicand \(z^b+c\) has simple nonzero zeros. A valuation at any such zero proves that its class has exact order \(d\) modulo \(d\)-th powers. The polynomial is irreducible, its geometric group is \(C_d\), its arithmetic group is
\[
 C_d\rtimes\operatorname{Gal}(k_0(\mu_d)/k_0),
\]
and its exact constants are \(k_0(\mu_d)\).

If \(c=0\), put \(h=\gcd(d,b)\). Over algebraically closed constants,
\[
 X^d-z^b
 =\prod_{\eta\in\mu_h}
   \left(X^{d/h}-\eta z^{b/h}\right).
\]
Each factor is irreducible because \(\gcd(d/h,b/h)=1\). They share one splitting field, of geometric group \(C_{d/h}\). The group is not a product of one cyclic group per factor.

The exact arithmetic constants of this full binomial are \(k_0(\mu_d)\). Label its \(d\) roots by \(j\in\mathbb Z/d\). Its arithmetic actions are
\[
 j\longmapsto uj+e\pmod d,\qquad
 e\equiv0\pmod h,\qquad
 u\in\operatorname{Gal}(k_0(\mu_d)/k_0).
\]
Here \(u\) denotes the induced cyclotomic exponent. To obtain this labeling, choose \(\beta\) with \(\beta^{d/h}=z^{b/h}\); the roots are \(\zeta_d^j\beta\). The relation imposes the displayed congruence, and the residual radical degree \(d/h\) attains the upper bound.

Over algebraically closed constants, independent component parameter sets give the direct product of component groups. Arithmetically, all components share one cyclotomic action on \(k_0(\mu_d)\). If \(N=0\), the determinant is \(1\), the splitting field is \(k_0\), and the group is trivial.

## 5. Relation to rational composition and source conventions

The [rational-composition chapter](graph-schrodinger-rational-groups.html) replaces \(X^d\) by an arbitrary fixed reduced rational map, expresses the answer in terms of its monodromy, and treats the additional singleton pullback boundary.

The matrix-with-independent-diagonal convention is used in R. Bacher, *Counting Invertible Schrödinger Operators over Finite Fields for Trees, Cycles and Complete Graphs*, Electronic Journal of Combinatorics 22(4) (2015), P4.40, [author version](https://arxiv.org/abs/1408.6943). Its finite-field enumeration results are not being used as characteristic-zero group theorems. The Galois argument here is supplied in full, using [Kummer theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Symbolic checks of the two-vertex determinant and double-root Jacobian, and three exact low-degree arithmetic specializations, accompany the proof as diagnostics. The conclusion for every matrix size and exponent follows from Sections 2–4.
