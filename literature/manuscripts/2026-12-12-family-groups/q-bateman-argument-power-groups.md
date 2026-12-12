# q-Bateman ₂φ₂ polynomials: every power and its full group

<span id="q-bateman-argument-power-groups-theorem"></span>

## Definition and complete theorem

Use the standard basic hypergeometric convention and
\((z;q)_j=\prod_{r=0}^{j-1}(1-zq^r)\). Define
\[
Z_n(Z;q)={}_2\phi_2(q^{-n},q^{n+1};q,q;q,q^nZ).
\]
The displayed deformation parameters are algebraically independent.
For every \(n,d\ge1\), \(Z_n(X^d;q)\) is irreducible over
\(\mathbb C(q)\). Its geometric group is
\[
C_d^n\rtimes S_n=C_d\wr S_n.
\]
Over the corresponding rational function field with constant field
\(\mathbb Q\), its arithmetic group is
\[
C_d^n\rtimes\bigl(S_n\times(\mathbb Z/d\mathbb Z)^\times\bigr),
\]
acting by \((i,j)\mapsto(\sigma(i),hj+b_i)\) on its \(nd\) roots.
The exact constant field is \(\mathbb Q(\zeta_d)\).
Degree-zero members are units. Fixed numerical \(q\), including roots
of unity and the classical limit \(q=1\), are outside this generic theorem.

The [cyclotomic monodromy proof](q-cyclotomic-monodromy.html)
gives the coefficient identities (7)–(10), the full base group \(S_n\),
the two local facts, and the valuation-lattice criterion used below.
Its four fixed discriminant identities are displayed and reproduced
by exact arithmetic.

## The argument-coordinate family: a consecutive valuation vector

Let \(\alpha_1,\ldots,\alpha_n\) be the roots of \(Z_n\), and L its
splitting field. Its constant coefficient is one, so none is zero.

At q=∞ use t=1/q. The coefficient formula (7) in the shared monodromy proof gives

\[
v_\infty(a_{n,j})
=\frac{j(j+3-4n)}2.
\tag{12}
\]

Indeed this is minus the difference between the numerator and denominator
degrees in q. Consecutive coefficient points have slope
\(j+1-2n\), for j=1,…,n. These strictly increase, so all are edges
of the lower Newton polygon, each of width one. By Local fact 1 all
roots are in \(\mathbf C((1/q))\). In some order their **normalized**
valuations are

\[
n-1,n,n+1,\ldots,2n-2.
\tag{13}
\]

Assume n≥2 and suppose
\(\prod_i\alpha_i^{e_i}\in L^{*d}\). All permutations of (13) are
valuation vectors. Subtract two vectors differing by exchanging
consecutive entries in positions i,j. This gives
\(e_i-e_j\equiv0\pmod d\). Hence

\[
e_1\equiv\cdots\equiv e_n\equiv e\pmod d.
\tag{14}
\]

At a primitive (n+1)-st root of unity, [the coefficient identity (9)](q-cyclotomic-monodromy.html#exact-coefficients-and-the-base-symmetric-groups) with k=1 says that every
positive-degree coefficient has order one and the constant is one.
The reciprocal polynomial is Eisenstein of degree n. By Local fact 2
the local splitting field has ramification index **exactly n**, and
every \(\alpha_i\) has normalized valuation −1. Thus

\[
ne\equiv0\pmod d.
\tag{15}
\]

At a primitive (n+2)-nd root, [the coefficient identity (9)](q-cyclotomic-monodromy.html#exact-coefficients-and-the-base-symmetric-groups) with k=2 gives the reduced polynomial
\(1+\bar a_{n,1}Z\), whose one root is finite, nonzero and simple.
The other n−1 roots are the infinity cluster. Local fact 2 gives
ramification index **exactly n−1**; the normalized root valuations
are zero for the finite root and −1 for all other roots. Therefore

\[
(n-1)e\equiv0\pmod d.
\tag{16}
\]

Subtracting (16) from (15) gives e=0 modulo d. [the valuation-lattice criterion](q-cyclotomic-monodromy.html#two-local-facts-and-a-kummer-criterion) proves the
entire wreath product for every n≥2,d≥1.

For n=1,

\[
Z_1(Z;q)=1+\frac{1+q}{1-q}Z,
\]

whose root \((q-1)/(q+1)\) has a simple zero at q=1. The one-variable
version of [the valuation-lattice criterion](q-cyclotomic-monodromy.html#two-local-facts-and-a-kummer-criterion) gives \(C_d\). This completes the first family.


## Arithmetic groups and the exact constant fields

Let K be either \(\mathbf Q(q)\) or \(\mathbf Q(A,q)\), and M the
splitting field of one of the degree-nd polynomials. Because all d
roots of each nonzero \(\alpha_i\) occur, their ratios put
\(\mu_d\) inside M. Any arithmetic automorphism acts on labeled
roots \(x_i\zeta_d^j\) by

\[
(i,j)\longmapsto(\sigma(i),\ uj+b_i),
\qquad
\sigma\in S_n,\ b_i\in\mathbf Z/d\mathbf Z,
\ u\in(\mathbf Z/d\mathbf Z)^\times.
\tag{23}
\]

Thus its group is contained in the arithmetic group displayed in the theorem, of order
\(d^n n!\varphi(d)\). The geometric subgroup already has order
\(d^n n!\), and the constant subfield \(\mathbf Q(\zeta_d)\)
forces index at least \(\varphi(d)\). Both bounds are equal, proving
that the arithmetic group is exactly the group in the theorem and that no additional
algebraic constants occur. This includes d=1 and n=1 with their usual
trivial-factor conventions. ∎


## Sources and attribution

- H. S. Cohl, R. S. Costas-Santos, T. V. Wakhare, *Some generating
  functions for q-polynomials*, Symmetry **10** (2018), 758. Section 3
  gives the families; equation (3) gives the terminating Pochhammer
  identity used here. DOI: <https://doi.org/10.3390/sym10120758>.
  Author/institution copy:
  <https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923914>.
- G. A. Jones, *Primitive permutation groups containing a cycle*,
  Bulletin of the Australian Mathematical Society **89** (2014),
  159–165, Theorem 1.2 and Corollary 1.3:
  <https://arxiv.org/abs/1209.5169>.
- J. S. Milne, *Fields and Galois Theory*, Theorem 5.30 and Remark
  5.32 for the Kummer pairing:
  <https://www.jmilne.org/math/CourseNotes/FT.pdf>.
