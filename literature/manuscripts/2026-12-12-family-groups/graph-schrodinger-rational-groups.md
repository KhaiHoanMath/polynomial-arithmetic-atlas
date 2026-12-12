# Graph Schrödinger polynomials under rational spectral maps

Let \(C\) be algebraically closed of characteristic zero. Fix a symmetric matrix \(A\in M_N(C)\), a reduced nonconstant rational map
\[
 h(X)=U(X)/V(X),\qquad m=\max(\deg U,\deg V),
\]
and independent potentials \(z_1,\ldots,z_N\). Write
\[
 H=\operatorname{Gal}(U(X)-YV(X)/C(Y))\le S_m
\]
for the geometric monodromy of the fixed rational map. Its natural action is transitive.

<span id="graph-schrodinger-rational-groups-theorem"></span>

## 1. Complete connected-family statement

If the support of \(A\) is connected and \(N\ge2\), then for every \(b_1,\ldots,b_N\ge1\),
\[
 P(X)=V(X)^N
       \det\!\left(h(X)I-A-\operatorname{diag}(z_1^{b_1},\ldots,z_N^{b_N})\right)
\]
is irreducible of exact degree \(Nm\), with exact geometric group
\[
 \boxed{\operatorname{Gal}(P/C(\mathbf z))=H\wr S_N.}
\]
When all potential exponents are one, this statement also holds for \(N=1\). For arbitrary disconnected support with unpowered potentials, the connected-component polynomials are exactly the irreducible factors, with product geometric group.

The input \(H\) is the monodromy of the chosen map \(h\); the theorem determines the graph composition in terms of that group. For \(h=X^d\), it gives the explicit \(C_d\wr S_N\) classification in the [power chapter](graph-schrodinger-power-groups.html). Singleton components with additional potential powers have the complete separate criterion in Section 4.

There are no roots introduced by clearing denominators. At a zero of \(V\), the cleared determinant equals \(U^N\ne0\). Its leading coefficient can vanish identically only if the fixed value \(h(\infty)\), when finite, were identically an eigenvalue of the independent-potential matrix; the determinant's top potential monomial rules this out. Thus the degree is precisely \(Nm\).

## 2. Proof of the full wreath product

First use unpowered potentials \(\mathbf t\). Put
\[
 f(Y,\mathbf t)=\det(YI-A-\operatorname{diag}\mathbf t).
\]
The [graph power proof](graph-schrodinger-power-groups.html) proves that its group is \(S_N\).

### 2.1. A common translation separates the branch sets

Write \(t_N=s\) and \(t_i=s+u_i\) for \(i<N\). The eigenvalues become \(s+\theta_i\), where \(\theta_1,\ldots,\theta_N\) are the eigenvalues of
\[
 A+\operatorname{diag}(u_1,\ldots,u_{N-1},0).
\]
Let \(\Omega\) be an algebraic closure of their splitting field over \(C(\mathbf u)\). Each polynomial
\[
 U(X)-(s+\theta_i)V(X)
\]
has group \(H\) over \(\Omega(s)\). Its finite branch values in the \(s\)-line are \(c-\theta_i\), with \(c\) a finite branch value of \(h\).

No difference \(\theta_i-\theta_j\), \(i\ne j\), is constant. To prove this without assuming a global labeling, specialize \(u_j=c_jT\), where the \(c_1,\ldots,c_{N-1},c_N=0\) are distinct. At infinity the eigenvalues have distinct leading terms \(c_jT\). Thus, for every fixed nonzero constant \(c\), the resultant of the centered characteristic polynomial with its translate by \(c\) is nonzero; for \(c=0\), separability suffices. A constant difference in the generic splitting field would force that resultant to vanish identically.

Consequently the \(N\) finite branch sets are pairwise disjoint. Their Galois splitting extensions over \(\Omega(s)\) are linearly disjoint: the intersection of one with the compositum of the others can ramify only at infinity. A nontrivial finite cover of a projective line in characteristic zero cannot have at most one branch point. Indeed, for degree \(e>1\), Riemann–Hurwitz gives
\[
 2g-2=-2e+\sum_P(e_P-1)\le -2e+(e-1)=-e-1<-2,
\]
a contradiction.

The compositum therefore has group \(H^N\). It provides the entire block kernel inside the original generic group. The quotient on the \(N\) eigenvalues is \(S_N\), and the natural upper bound is \(H\wr S_N\). Hence equality holds.

### 2.2. All potential powers preserve the cover

The splitting cover is unramified at every coordinate divisor \(t_i=0\). Its possible finite divisorial branch or degree-loss loci are contained in:

* the folded discriminant \(\Delta(\mathbf t)=0\);
* \(f(c,\mathbf t)=0\), for finite branch values \(c\) of \(h\);
* \(f(h(\infty),\mathbf t)=0\), if \(h(\infty)\) is finite.

The first polynomial has no coordinate factor, by simultaneous-translation invariance. Each \(f(c,\mathbf t)\) is a translate of the irreducible connected determinant; since \(N\ge2\), it cannot be a coordinate polynomial. Thus the generic point of any coordinate divisor still gives a polynomial of degree \(Nm\) with distinct roots. Its splitting cover is unramified there.

The [coordinate-power ramification lemma](torus-power-galois-criteria.html) now preserves the entire wreath product after every \(t_i=z_i^{b_i}\). This proves the theorem.

For \(N=1\) with \(b_1=1\), the parameter change \(Y=c+z_1\) directly gives group \(H\). For disconnected support, independent parameter sets give the product geometric group of its components.

## 3. Exact arithmetic group for connected nonsingleton components

Assume \(A,U,V\) are defined over a characteristic-zero field \(k_0\). Let \(M_h\) be the splitting field of \(U(X)-YV(X)\) over \(k_0(Y)\), and let
\[
 k_h=M_h\cap\overline{k_0},\quad
 \Gamma=\operatorname{Gal}(M_h/k_0(Y)),\quad
 Q=\operatorname{Gal}(k_h/k_0).
\]
The restriction map \(\pi:\Gamma\to Q\) has kernel \(H\). The arithmetic graph-composition group is exactly
\[
 \boxed{
 \left\{(\gamma_1,\ldots,\gamma_N;\sigma)\in\Gamma^N\rtimes S_N:
       \pi(\gamma_1)=\cdots=\pi(\gamma_N)\right\}.
 }
\]
Its exact constants are \(k_h\), and its order is \(|H|^N N!|Q|\). This holds for all potential powers when \(N\ge2\), and for the unpowered singleton.

To prove it, choose compatible copies of the universal inverse-image splitting field over the eigenvalues. These contain \(k_h\). Any arithmetic automorphism permutes the eigenvalue blocks and acts on each copy through \(\Gamma\); its actions on their shared constants must agree. This gives precisely the displayed upper bound. The geometric theorem supplies \(|H|^N N!\) elements, and the forced constants supply the quotient of order \(|Q|\). The upper bound is attained, proving the formula and excluding extra constants.

There is no automatic semidirect-product splitting of \(1\to H\to\Gamma\to Q\to1\). The fiber-product description remains valid without such an assumption. For several connected components, retain one common action on \(k_h\), rather than repeating its arithmetic quotient independently.

## 4. Singleton components after arbitrary potential powers

For a singleton of diagonal entry \(c\), the polynomial is
\[
 U(X)-(c+z^b)V(X).
\]
Its group can be smaller than \(H\), even when all nontrivial support components retain their full wreath products.

Let \(J_c\triangleleft H\) be the normal subgroup generated by all branch inertia groups of the map \(h\) outside the two values \(\{c,\infty\}\). The quotient \(H/J_c\) is cyclic; write it as \(C_q\), allowing \(q=1\). Put
\[
 e=\gcd(q,b),\qquad
 H'=\ker\!\left(H\longrightarrow C_q\longrightarrow C_e\right).
\]
Then
\[
 \boxed{\operatorname{Gal}\bigl(U-(c+z^b)V\,/\,C(z)\bigr)=H'.}
\]
This is an exact permutation subgroup on the original \(m\) inverse images.

Let \(H_x\) be a point stabilizer in the transitive \(H\)-action. The number of irreducible factors is
\[
 \ell=[C_e:\operatorname{image}(H_x)],
\]
and every factor has degree \(m/\ell\). In particular the polynomial is irreducible exactly when \(\operatorname{image}(H_x)=C_e\).

### Proof

The quotient cover belonging to \(J_c\) can branch only over \(c,\infty\). A connected Galois cover of a projective line with at most two branch points is cyclic: Riemann–Hurwitz forces total ramification over both points and genus zero, and its function field is
\[
 C(Y)\bigl((Y-c)^{1/q}\bigr).
\]
The parameter extension \(Y-c=z^b\) is cyclic and unramified outside those same values. Its intersection with the original splitting field kills every branch inertia group outside them, so the intersection lies in this maximal cyclic quotient field. Kummer theory gives
\[
 C(Y)\bigl((Y-c)^{1/q}\bigr)\cap C(z)
   =C(Y)\bigl((Y-c)^{1/e}\bigr).
\]
The surviving group is \(H'\).

Because \(H'\) is normal, its orbits on \(H/H_x\) all have equal size. Their number is \([H:H'H_x]\), which is the displayed quotient index. This proves both factor count and degrees.

For example, \(h=X^m\) and \(c=0\) give \(q=m\), \(e=\gcd(m,b)\), group \(C_{m/e}\), and \(e\) binomial factors. If \(c\ne0\), the branch inertia at zero lies outside \(\{c,\infty\}\), so \(q=1\) and the group stays \(C_m\).

This section gives the complete geometric singleton boundary. For arbitrary \(h\), arithmetic singleton constants require the corresponding arithmetic intersection calculation; the arithmetic formula of Section 3 is not asserted for powered singletons. For power maps, their exact arithmetic classification is already in the graph power chapter.

## 5. Scope and references

The theorem covers every fixed rational spectral map on every connected symmetric support with independent potentials. It also gives all component factors, with powered singletons treated by Section 4. It does not identify \(H\) with \(S_m\) unless that is independently true for the chosen map.

The proof uses separable-cover monodromy, Riemann–Hurwitz, and [Kummer theory](https://www.jmilne.org/math/CourseNotes/FT.pdf). The independent-diagonal matrix convention follows the graph Schrödinger literature, for example [R. Bacher (2015)](https://arxiv.org/abs/1408.6943). The wreath-product and power-preservation arguments are given explicitly here.
