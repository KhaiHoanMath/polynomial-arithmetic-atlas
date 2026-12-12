# Multivariate Tutte polynomials: all activity powers and spectral maps

Let \(M\) be a finite matroid of rank \(r\), with independent activities \(z_e\). Use the normalized multivariate Tutte polynomial
\[
 \widehat Z_M(q,\mathbf v)
 =\sum_{A\subseteq E}q^{\,r-r_M(A)}\prod_{e\in A}v_e.
\]
The distinction between connectedness of the matroid and connectedness of a graph presenting its cycle matroid is essential. Graph bridges and matroid direct sums are handled by the component factorization below.

<span id="multivariate-tutte-power-groups-theorem"></span>

## 1. Every activity power and every \(q\)-power

Assume \(M\) is connected and \(|E|\ge2\). Then \(r\ge1\), and \(M\) has neither loops nor coloops. For arbitrary \(d,a_e\ge1\),
\[
 P(X)=\widehat Z_M(X^d,(z_e^{a_e})_{e\in E})
\]
is irreducible of degree \(dr\) over \(\mathbb C(\mathbf z)\), with exact geometric group
\[
 \boxed{\operatorname{Gal}(P/\mathbb C(\mathbf z))=C_d\wr S_r.}
\]
Rank one is included: the group is \(C_d\), and the polynomial remains irreducible for every activity-power vector.

Over any characteristic-zero constant field \(k_0\), its exact arithmetic constants are \(k_0(\mu_d)\), and its arithmetic group is
\[
 C_d^r\rtimes
 \left(S_r\times\operatorname{Gal}(k_0(\mu_d)/k_0)\right).
\]
The cyclotomic action is common to all \(r\) blocks.

### Proof

[Bohn–Cameron–Müller, Theorem 1](https://arxiv.org/pdf/1006.3869v4), gives \(S_r\) for \(\widehat Z_M(q,\mathbf v)\) over any constant field. Its normalization is exactly the one displayed here. We use that theorem and its first deletion–contraction proof; no inference from algebraic independence of the coefficients alone is needed.

Choose a basis \(B\) of \(M\), and specialize all activities outside \(B\) to zero. Then
\[
 \widehat Z_M(q,\mathbf v)\big|_{\mathbf v_{E\setminus B}=0}
    =\prod_{e\in B}(q+v_e).
\]
After \(q=X^d\), the factors are \(X^d+v_e\). Their radicands are independent parameters, so their joint geometric group is \(C_d^r\). The specialization is separable and retains degree \(dr\). Thus it embeds this entire group into the generic Kummer kernel: the folded roots \(-v_e\) are rational and distinct in the specialized field. The generic quotient is \(S_r\), and the natural upper bound is \(C_d\wr S_r\). This proves equality before activity powers.

For each \(e\in E\), there is a basis avoiding \(e\), because \(e\) is not a coloop. Specializing on \(v_e=0\) and then to such a basis again gives the separable product
\[
 \prod_{b\in B}(X^d+v_b).
\]
Hence no \(v_e\) divides the discriminant of the composite. Its leading coefficient is one because there are no loops. Its splitting cover is therefore unramified at every activity coordinate divisor.

The [coordinate-power ramification lemma](torus-power-galois-criteria.html) preserves the full wreath group after every \(v_e=z_e^{a_e}\). The group is transitive, proving irreducibility. Ratios of roots in a block force \(\mu_d\); the full geometric group and the natural arithmetic upper bound then give the stated arithmetic group and exact constants.

## 2. Every fixed rational \(q\)-map

Let \(h=U/V\in\mathbb C(X)\) be reduced and nonconstant, with
\[
 m=\max(\deg U,\deg V),\qquad
 H=\operatorname{Gal}(U(X)-YV(X)/\mathbb C(Y)).
\]
For the same connected matroid and arbitrary positive activity exponents,
\[
 V(X)^r\,\widehat Z_M\!\left(h(X),(z_e^{a_e})_{e\in E}\right)
\]
is irreducible of exact degree \(mr\), with group
\[
 \boxed{H\wr S_r.}
\]
This expresses the composition group in terms of the chosen rational map's own monodromy. In particular it specializes to the explicit cyclic wreath group of Section 1.

### Proof

At a basis specialization the polynomial becomes
\[
 \prod_{e\in B}\bigl(U(X)+v_eV(X)\bigr).
\]
Each factor is the inverse-image polynomial of the same rational map over an independent parameter, so the joint geometric splitting group is \(H^r\). It has degree \(mr\), and its factors have no common roots: a shared root would force \(U=V=0\), or equality of two independent activities. The leading coefficients are nonzero generically. The specialization therefore embeds \(H^r\) into the generic block kernel.

The quotient on the \(q\)-roots is \(S_r\). The natural upper bound is \(H\wr S_r\), so equality follows. For each coordinate \(v_e=0\), a basis avoiding \(e\) again proves preservation of degree and separability at its generic point. The entire splitting cover is unramified there, and the coordinate-power lemma applies.

At zeros of \(V\), the cleared polynomial has value \(U^r\ne0\), because the polynomial in \(q\) is monic. Thus clearing the denominator introduces no roots. The basis specialization also proves that the generic degree is exactly \(mr\).

If \(h\) is defined over \(k_0\), let \(\Gamma\) be its arithmetic monodromy, \(k_h\) its exact constant field, and \(\pi:\Gamma\to Q=\operatorname{Gal}(k_h/k_0)\) the constant restriction. The exact arithmetic group is
\[
 \left\{(\gamma_1,\ldots,\gamma_r;\sigma)\in\Gamma^r\rtimes S_r:
       \pi(\gamma_1)=\cdots=\pi(\gamma_r)\right\},
\]
with constants \(k_h\). The proof is the geometric-order and forced-constants comparison in the [graph rational-composition chapter](graph-schrodinger-rational-groups.html). No splitting of the arithmetic constant-field exact sequence is assumed.

## 3. Every matroid: direct sums, loops, and coloops

If \(M=\bigoplus_j M_j\), ranks add and subsets split, giving the exact polynomial identity
\[
 \widehat Z_M(q,\mathbf v)
   =\prod_j\widehat Z_{M_j}(q,\mathbf v_{E_j}).
\]
Apply the connected theorem to each component of size at least two.

A singleton loop has rank zero and contributes \(1+z_e^{a_e}\). This is a nonzero element of the coefficient field and hence a unit as a polynomial in \(X\). It supplies no root or Galois factor.

A singleton coloop contributes \(X^d+z^a\). Put \(h=\gcd(d,a)\). Over algebraically closed constants,
\[
 X^d+z^a
   =\prod_{\eta^h=-1}
      \left(X^{d/h}-\eta z^{a/h}\right).
\]
All factors are irreducible, and the splitting field of the complete polynomial has group \(C_{d/h}\). These factors share one cyclic splitting field.

The sign matters arithmetically. Set
\[
 M_0=\operatorname{lcm}(d,2h).
\]
The exact constant field is \(k_0(\mu_{M_0})\). On labels \(j\in\mathbb Z/d\), the arithmetic actions are
\[
 j\longmapsto uj+e\pmod d,\qquad
 e\equiv(u-1)/2\pmod h,
\]
where \(u\) is induced by \(\operatorname{Gal}(k_0(\mu_{M_0})/k_0)\). Since \(2h\mid M_0\), the residue \((u-1)/2\pmod h\) is well defined.

Choose \(\beta^d=-z^a\) with
\[
 \beta^{d/h}z^{-a/h}=\zeta_{2h}.
\]
This forces \(\mu_{M_0}\) and gives the displayed action constraint. The geometric radical degree is \(d/h\), and the root-label upper bound is attained. For example, \(X^2+z^2\) has trivial geometric group but constants \(k_0(i)\).

For a rational \(q\)-map, a coloop contributes \(U+z^aV\). Its complete geometric group and factor degrees follow from Section 4 of the graph rational-composition chapter with \(c=0\); the harmless scalar minus sign in \(Y=-z^a\) is absorbed over algebraically closed constants. Explicitly, use the maximal cyclic quotient of \(H\) unramified outside \(\{0,\infty\}\), take its intersection with the degree-\(a\) power cover, and retain the resulting kernel in \(H\). No general arithmetic coloop formula beyond the power-map case is asserted here.

Over algebraically closed constants, the group of all nonconstant components is their direct product. Over \(k_0\), their exact cyclotomic constant fields combine into \(k_0(\mu_M)\), where \(M\) is the least common multiple of their conductors. The component arithmetic actions must have the same restriction to that field. The group order is the product of the geometric component orders times \([k_0(\mu_M):k_0]\). If every component is a loop, the splitting field is \(k_0\) and the group is trivial.

## 4. Scope and published input

The activities are independent throughout. Ordinary two-variable Tutte polynomials, which identify all activities, form a different specialization problem.

The principal published input is Adam Bohn, Peter J. Cameron and Peter Müller, *Galois groups of multivariate Tutte polynomials*, Journal of Algebraic Combinatorics 36 (2012), 223–230, DOI [10.1007/s10801-011-0332-2](https://doi.org/10.1007/s10801-011-0332-2), [author version](https://arxiv.org/pdf/1006.3869v4). Theorem 1 supplies the baseline \(S_r\), Lemma 3 irreducibility, and Proposition 4 the separable-specialization principle. The coordinate-power and rational-map extensions are proved above. The relevant Kummer correspondence is in [Milne, Theorem 5.30](https://www.jmilne.org/math/CourseNotes/FT.pdf).
