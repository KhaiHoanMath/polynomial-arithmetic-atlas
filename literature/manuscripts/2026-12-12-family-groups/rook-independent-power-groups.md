# Rook polynomials with independent cell activities

Let \(B\) be any finite board, meaning a set of allowed row-column cells. Give each cell \(e\) an independent activity \(z_e\) and a positive exponent \(a_e\). A rook placement is a set of allowed cells with no shared row or column. Its weighted generating polynomial is
\[
 \mathcal R_{B,\mathbf a}(T)
 =\sum_{S\ \mathrm{rook\ placement}}
       \left(\prod_{e\in S}z_e^{a_e}\right)T^{|S|}.
\]
Let \(\nu\) be the maximum number of rooks. We classify \(\mathcal R_{B,\mathbf a}(X^d)\) for every \(d\ge1\).

The board's row-column graph has one vertex for each row and each column, and one edge for each allowed cell. A rook placement is a matching in that bipartite graph. Its edge-containing connected components are the relevant components; unused rows and columns contribute nothing.

<span id="rook-independent-power-groups-theorem"></span>

## 1. Complete geometric classification

Assume first that the row-column graph is connected after unused vertices are removed and has at least two cells. If there are at least two maximum rook placements, put \(h=1\). If \(S_0\) is the unique maximum placement, put
\[
 h=\gcd\bigl(d,(a_e)_{e\in S_0}\bigr).
\]
Then \(\mathcal R_{B,\mathbf a}(X^d)\) is irreducible of degree \(d\nu\), with exact geometric group
\[
 \boxed{
 G(d,h,\nu)=
 \left\{(\mathbf b,\sigma)\in(\mathbb Z/d)^\nu\rtimes S_\nu:
       \sum_i b_i\equiv0\pmod h\right\}.
 }
\]
Its order is \(d^\nu\nu!/h\). At \(h=1\), it is the full \(C_d\wr S_\nu\).

### Proof

Let \(H\) be the line graph of the row-column graph. Its vertices are cells; adjacency means sharing a row or column. It is connected with at least two vertices, and its independent sets are exactly the rook placements. Thus
\[
 \mathcal R_{B,\mathbf a}(X^d)
  =\sum_{S\ \mathrm{independent\ in}\ H}
       \left(\prod_{e\in S}z_e^{a_e}\right)X^{d|S|}.
\]
Apply the [complete weighted-independence theorem](weighted-independence-complete-groups.html) with every spectral weight equal to \(d\). Its degree is \(D=d\nu\), its weight gcd is \(g=d\), and its maximum-weight sets are the maximum rook placements. The theorem gives exactly the displayed group and irreducibility.

Equivalently, use the monic reciprocal core
\[
 J_B(Y)=Y^\nu\mathcal R_{B,\mathbf a}(1/Y).
\]
The roots of \(J_B(X^d)\) and \(\mathcal R_{B,\mathbf a}(X^d)\) are inverse to one another, so their splitting fields and permutation actions agree. The folded symmetric-group and maximum-matching norm proof in the [matching chapter](matching-independent-power-groups.html), with the unsigned norm sign retained, gives the same conclusion.

## 2. Exact arithmetic constants and action

The unsigned normalization must retain its norm sign. Set
\[
 M=
 \begin{cases}
 d,&\nu\ \text{even},\\
 \operatorname{lcm}(d,2h),&\nu\ \text{odd}.
 \end{cases}
\]
Over a characteristic-zero field \(k_0\), the exact constants are \(k_0(\mu_M)\).

Write \(U_M\) for the subgroup of \((\mathbb Z/M)^\times\) induced by \(\operatorname{Gal}(k_0(\mu_M)/k_0)\). The full arithmetic group consists of
\[
 (\mathbf b,\sigma,u),\qquad
 \mathbf b\in(\mathbb Z/d)^\nu,\quad \sigma\in S_\nu,\quad u\in U_M,
\]
subject to
\[
 \sum_i b_i\equiv
 \begin{cases}
 0\pmod h,&\nu\ \text{even},\\
 (u-1)/2\pmod h,&\nu\ \text{odd}.
 \end{cases}
\]
Its action on labels \((i,j)\), \(1\le i\le\nu\), \(j\in\mathbb Z/d\), is
\[
 (i,j)\longmapsto(\sigma(i),b_i+uj\pmod d).
\]
Its order is
\[
 \frac{d^\nu\nu!}{h}[k_0(\mu_M):k_0].
\]
In the odd case \(2h\mid M\), so the residue \((u-1)/2\pmod h\) is well defined.

### Proof of the constant-field boundary

Let \(P=\sum_{S\ \mathrm{maximum}}z_S^{\mathbf a}\) be the leading coefficient of the rook polynomial. For the \(\nu\) folded roots \(\beta_i\),
\[
 \prod_i\beta_i=\frac{(-1)^\nu}{P}.
\]
There is a rational function \(B_0\) with \(B_0^h=P\): take \(B_0=P\) when \(h=1\), and \(B_0=\prod_{e\in S_0}z_e^{a_e/h}\) otherwise. Choose \(\alpha_i^d=\beta_i\). The quantity
\[
 \eta=\left(\prod_i\alpha_i\right)^{d/h}B_0
\]
satisfies \(\eta^h=(-1)^\nu\). Adjusting one representative by a \(d\)-th root of unity makes \(\eta=1\) if \(\nu\) is even and \(\eta=\zeta_{2h}\) if \(\nu\) is odd. Ratios of roots in a block also force \(\mu_d\), giving the displayed constants.

Applying an arithmetic automorphism to this relation gives the rotation-sum congruence. The known geometric order and the forced constants attain the natural root-label upper bound. Thus the displayed group is exact and there are no further constants. This is also the norm-sign proof in the weighted-independence chapter.

For example, a single cell with \(d=a=2\) gives \(1+z^2X^2\). Its geometric factors are linear, but its arithmetic constants are \(k_0(i)\). The positive-norm formula for signed matching residuals cannot replace this unsigned formula.

## 3. Single cells and disconnected boards

A one-cell component has polynomial \(1+z^aX^d\). With \(h=\gcd(d,a)\),
\[
 1+z^aX^d
   =\prod_{\eta^h=-1}
      \left(z^{a/h}X^{d/h}-\eta\right).
\]
Every factor is irreducible. The geometric group of their common splitting field is \(C_{d/h}\), rather than a product of \(h\) cyclic groups. The arithmetic formula of Section 2 applies with \(\nu=1\).

For an arbitrary board, every rook placement is a union of placements in its row-column components, so the polynomial is the product of their rook polynomials. Components of at least two cells are irreducible as in Section 1; one-cell components split as just displayed. These are all factors over algebraically closed constants.

The geometric group is the direct product of component groups. Arithmetically, take the least common multiple of the component conductors \(M_j\), and use one common cyclotomic action subject to each component's congruence. The order is the product of the geometric component orders times the degree of the common cyclotomic constant field.

An empty board contributes the unit \(1\), with trivial group. The constant term of every rook polynomial is one, so there is no zero-root factor.

## 4. Scope and references

This theorem treats independent cell activities. Equal-activity rectangular boards and their Laguerre transformations remain separate specialization families.

For the matching/line-graph correspondence and multivariate conventions, see [Jonathan Leake and Nick Ryder, *Generalizations of the Matching Polynomial to the Multivariate Independence Polynomial*, Algebraic Combinatorics 2 (2019), 781–802](https://www.numdam.org/article/ALCO_2019__2_5_781_0.pdf). The complete group argument used here is the weighted-independence proof, with [Kummer theory](https://www.jmilne.org/math/CourseNotes/FT.pdf) as its standard field-theoretic input.
