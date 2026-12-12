# q-Bateman Fourier-coordinate polynomials: every power and its full group

<span id="q-bateman-fourier-power-groups-theorem"></span>

## Definition and complete theorem

Use the standard basic hypergeometric convention and
\((z;q)_j=\prod_{r=0}^{j-1}(1-zq^r)\). Define
\[
E_n(Y;1,q)={}_3\phi_2(q^{-n},q^{n+1},Y;q,q;q,q^n).
\]
The displayed deformation parameters are algebraically independent.
For every \(n,d\ge1\), \(E_n(X^d;1,q)\) is irreducible over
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

## The Newton-coordinate family: two differences generate one

Write

\[
E_n(Y;1,q)=\sum_{j=0}^n c_{n,j}(q)Y^j.
\]

At q=0 its ordinary coefficient valuations are exactly

\[
v_0(c_{n,0})=1,\qquad v_0(c_{n,1})=0,
\qquad v_0(c_{n,j})=j(j-1)\quad(2\leq j\leq n).
\tag{17}
\]

Here are details of the only possible cancellation. The coefficient formula (8) in the shared monodromy proof gives
\(v_0(b_{n,j})=j(j-1)/2\). The coefficient of \(Y^k\) in
\((Y;q)_j\), for j≥k, has order \(k(k-1)/2\), with nonzero
leading coefficient: the unique lowest product is
\(1\cdot q\cdots q^{k-1}\). For k≥1 the term j=k has strictly
smaller order than all j>k. This proves all positive-degree assertions
in (17), including the coefficient of Y, which has leading value one.
For the constant term, the j=0 and j=1 constant terms cancel. If n≥2,

\[
b_{n,1}=-1-3q+O(q^2),\quad
b_{n,2}=q+O(q^2),\quad
b_{n,j}=O(q^3)\ (j\geq3),
\]

so
\(c_{n,0}=-2q+O(q^2)\). For n=1 the exact formula is
\(c_{1,0}=-2q/(1-q)\), giving the same assertion. Thus (17) holds
for all n. In particular the constant coefficient is not identically
zero, so all roots are nonzero.

The consecutive Newton slopes in (17) are

\[
-1,2,4,\ldots,2(n-1).
\]

They strictly increase and have width one. By Local fact 1 every root
belongs to \(\mathbf C((q))\), and the normalized root valuation
vector in some order is

\[
w=(1,-2,-4,\ldots,-2(n-1)).
\tag{18}
\]

Suppose n≥3 and \(\prod_i\alpha_i^{e_i}\in L^{*d}\). Since the
base group is \(S_n\), all coordinate permutations of w occur.
For any positions i,j, exchange entries 1 and −2 in these positions
to get \(3(e_i-e_j)\equiv0\pmod d\). Exchange entries −2 and −4
to get \(2(e_i-e_j)\equiv0\pmod d\). Subtracting the second
congruence from the first gives \(e_i-e_j\equiv0\pmod d\).
Thus all exponents are one common e. The valuation (18) gives

\[
\bigl(1-n(n-1)\bigr)e\equiv0\pmod d.
\tag{19}
\]

At a primitive (n+1)-st root of unity, all positive-index Newton
coefficients have order one. Consequently the ordinary constant
coefficient is a unit, all positive-degree coefficients have positive
order, and the top coefficient has order exactly one. The reciprocal
is Eisenstein of degree n. As before the ramification index is exactly
n and every root has normalized valuation −1. Hence

\[
ne\equiv0\pmod d.
\tag{20}
\]

Adding (n−1) times (20) to (19) gives e=0 modulo d. [the valuation-lattice criterion](q-cyclotomic-monodromy.html#two-local-facts-and-a-kummer-criterion) proves
the full wreath product for n≥3 and every d.

For n=2, take q=i, a primitive fourth root. The exact expansion gives

\[
E_2(Y;1,i)=2-Y,
\tag{21}
\]

while its degree-two coefficient has a simple zero there, by [the coefficient identity (9)](q-cyclotomic-monodromy.html#exact-coefficients-and-the-base-symmetric-groups).
Thus one root specializes to 2 and the other has a simple pole. The
local splitting field is unramified; its normalized valuation vector
is (0,−1). Conjugation by \(S_2\) supplies (−1,0), and [the valuation-lattice criterion](q-cyclotomic-monodromy.html#two-local-facts-and-a-kummer-criterion)
again gives the entire wreath product.

For n=1,

\[
E_1(Y;1,q)=\frac{(1+q)Y-2q}{1-q}.
\tag{22}
\]

Its root \(2q/(1+q)\) has a simple zero at q=0. This gives \(C_d\)
for every d and completes the second Bateman family.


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
