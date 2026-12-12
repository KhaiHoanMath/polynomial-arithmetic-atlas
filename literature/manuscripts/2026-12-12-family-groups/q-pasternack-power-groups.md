# q-Pasternack polynomials: every power and its full group

<span id="q-pasternack-power-groups-theorem"></span>

## Definition and complete theorem

Use the standard basic hypergeometric convention and
\((z;q)_j=\prod_{r=0}^{j-1}(1-zq^r)\). Define
\[
E_n(Y;A,q)={}_3\phi_2(q^{-n},q^{n+1},Y;q,Aq;q,q^n).
\]
The displayed deformation parameters are algebraically independent.
For every \(n,d\ge1\), \(E_n(X^d;A,q)\) is irreducible over
\(\mathbb C(A,q)\). Its geometric group is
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

## The free Pasternack parameter

Specialize A=1 in \(E_n(X^d;A,q)\). The denominators are units at
this parameter place, the degree nd is preserved, and the specialized
polynomial is separable by the [q-Bateman Fourier-coordinate theorem](q-bateman-fourier-power-groups.html). The specialized
splitting-field group embeds into the generic group: over the formal
neighborhood of A=1, Hensel lifting of the distinct specialized roots
gives an unramified splitting algebra with that residue group.

Every generic group is contained in \(C_d\wr S_n\), since it
permutes the n sets of d-th roots. The specialization already has
the entire group, so equality follows over \(\mathbf C(A,q)\).
This proves the full Pasternack statement without imposing any
numerical restriction on the independent parameter A.

For comparison, the valuations in the q-Bateman Fourier-coordinate proof can also be checked directly with
A free: only the constant leading term changes, to
\(-(1+A)q+O(q^2)\). Specialization avoids repeating the local-field
argument with a nonclosed residue constant field.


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
