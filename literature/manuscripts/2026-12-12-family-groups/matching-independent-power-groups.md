# Matching residuals with arbitrary independent weight powers

Let \(G\) be a finite loopless graph; parallel edges are allowed and have separate independent weights \(w_e\). Let \(N=|V(G)|\), let \(\nu=\nu(G)\) be its matching number, and fix \(a_e,d\ge1\). Define
\[
 \mu_{G,\mathbf a}(X)
  =\sum_{M\ \mathrm{matching}}(-1)^{|M|}
       \left(\prod_{e\in M}w_e^{a_e}\right)X^{N-2|M|}.
\]
The zero root is removed exactly by
\[
 R_{G,\mathbf a}(X)=\mu_{G,\mathbf a}(X)/X^{N-2\nu}.
\]
This chapter determines every factor and Galois group of \(R_{G,\mathbf a}(X^d)\). The full matching polynomial has the additional fixed factor \(X^{d(N-2\nu)}\).

<span id="matching-independent-power-groups-theorem"></span>

## 1. Exact connected-family classification

Assume \(G\) is connected with at least two edges, and put \(m=2d\). If \(G\) has at least two maximum matchings, set \(h=1\). If its maximum matching \(M_0\) is unique, set
\[
 h=\gcd\bigl(m,(a_e)_{e\in M_0}\bigr).
\]
Then \(R_{G,\mathbf a}(X^d)\) is irreducible of degree \(m\nu\), with exact geometric group
\[
 \boxed{
 G(m,h,\nu)=
 \left\{(\mathbf b,\sigma)\in(\mathbb Z/m)^\nu\rtimes S_\nu:
     \sum_i b_i\equiv0\pmod h\right\}.
 }
\]
Its order is \(m^\nu\nu!/h\). The natural action is on \(\nu\) blocks of \(m\) roots. In particular, the group is the full \(C_m\wr S_\nu\) unless a unique maximum matching and a common divisor of the relevant exponents impose the stated norm relation.

Over a characteristic-zero field \(k_0\), the exact arithmetic constants are \(k_0(\mu_m)\), and the arithmetic group is
\[
 G(m,h,\nu)\rtimes\operatorname{Gal}(k_0(\mu_m)/k_0).
\]
The cyclotomic quotient multiplies every rotation coordinate by the same exponent. At \(d=1\), no cyclotomic enlargement occurs over \(\mathbb Q\).

## 2. Proof of the geometric group

First use independent unspecialized edge activities \(t_e\), and write \(m_j(\mathbf t)\) for the sum of their products over \(j\)-edge matchings. The folded monic polynomial is
\[
 f(Y)=\sum_{j=0}^{\nu}(-1)^j m_j(\mathbf t)Y^{\nu-j}.
\]
Its root norm is the maximum-matching enumerator
\[
 P(\mathbf t)=m_\nu(\mathbf t).
\]

### 2.1. The folded group is \(S_\nu\)

The line graph of a connected graph with at least two edges is connected, including when the original graph has parallel edges. Its independent sets are precisely the original graph's matchings.

For any connected simple graph \(H\), its multivariate independence polynomial
\[
 I_H(\mathbf t)=\sum_{S\ \mathrm{independent}}\prod_{v\in S}t_v
\]
is irreducible. A multiaffine factorization partitions the variables between the factors. Normalizing their constant terms to one, every singleton coefficient is one; a crossing edge would therefore incorrectly acquire a nonzero mixed coefficient. Connectivity rules out the factorization.

The Laurent substitution \(t_v\mapsto t_vT\) transports this irreducibility to \(I_H(t_vT)\) over the parameter field; its constant term one prevents a lost monomial factor. Reciprocation gives irreducibility of
\[
 J_H(Y)=\sum_{S\ \mathrm{independent}}t_S Y^{\alpha(H)-|S|}.
\]
Induct on the number of vertices. Choose a vertex whose deletion stays connected. Its deletion independence number is \(\alpha(H)\) or \(\alpha(H)-1\). Setting its activity to zero gives respectively \(J_{H-v}(Y)\) or \(YJ_{H-v}(Y)\), a separable specialization. Induction gives \(S_{\alpha(H)}\), or a subgroup \(S_{\alpha(H)-1}\) fixing the additional zero root. In the latter case, transitivity and orbit-stabilizer force \(S_{\alpha(H)}\). The degree-one case is immediate.

Apply this to the line graph and change \(t_e\) to \(-t_e\). Thus \(f\) has group \(S_\nu\).

### 2.2. The norm and discriminant meet the exact-power criterion

The polynomial \(P\) is nonconstant, homogeneous, and multiaffine, so it is squarefree. Let \(\Delta=\operatorname{disc}_Y f\).

No coordinate \(t_e\) divides \(\Delta\). Deleting one edge lowers the matching number by at most one. Specialize to a maximum matching in \(G-e\), set all other activities to zero, and give its retained edges distinct nonzero values. The resulting \(f\) is a product of distinct linear factors, with at most one additional factor \(Y\). It is separable on \(t_e=0\).

Also \(\gcd(P,\Delta)=1\). To prove this for each irreducible factor \(Q\mid P\), fix a maximum matching \(M\) and set all activities outside \(M\) to zero. Then
\[
 P\big|_M=\prod_{e\in M}t_e.
\]
Every irreducible factor of the homogeneous \(P\) is homogeneous. Since their product restricts to a nonzero monomial, each restricted factor is a nonzero monomial of positive degree. Choose an edge in the support of \(Q|_M\), set its activity to zero, and keep the other retained activities distinct and nonzero. At this point \(Q=0\), while
\[
 f(Y)=Y\prod_{\substack{e\in M\\t_e\ne0}}(Y-t_e)
\]
is separable. Therefore \(Q\nmid\Delta\).

All hypotheses of the [squarefree norm-and-discriminant criterion](torus-power-galois-criteria.html) are now verified. The norm is a monomial exactly when there is a unique maximum matching. Applying the criterion to \(f(X^m,\mathbf w^{\mathbf a})\) gives precisely \(G(m,h,\nu)\).

For \(\nu\ge2\), opposite rotations in two blocks and the top \(S_\nu\) make the action transitive even when \(h=m\). If \(\nu=1\) and the connected graph has at least two edges, all its distinct edges are maximum matchings, so \(h=1\). This proves irreducibility in the entire stated connected scope.

## 3. Arithmetic signs and constants

The norm of the folded roots has positive coefficient one:
\[
 \prod_i\lambda_i=P(\mathbf w^{\mathbf a}).
\]
If the maximum matching is unique, choose \(m\)-th roots \(\alpha_i^m=\lambda_i\) so that
\[
 \left(\prod_i\alpha_i\right)^{m/h}
       =\prod_{e\in M_0}w_e^{a_e/h}.
\]
This is possible by multiplying one root representative by an \(m\)-th root of unity. Every arithmetic automorphism must preserve the right side, imposing \(\sum_i b_i=0\pmod h\). In the nonunique case \(h=1\), so there is no restriction.

The full splitting field contains \(\mu_m\), and the geometric group has already been proved. The natural root-label upper bound is exactly the displayed semidirect product, whose order is the geometric order times \([k_0(\mu_m):k_0]\). The forced constants attain that bound. This proves both the arithmetic group and the absence of any further algebraic constants.

The positive norm here is specific to the signed matching normalization. The [unsigned rook family](rook-independent-power-groups.html) has a different parity-dependent arithmetic constant formula.

## 4. Disconnected graphs, single edges, and zero roots

For a disconnected graph, the matching polynomial factors over the edge-containing components. A one-edge component contributes
\[
 X^m-w^a.
\]
Writing \(h=\gcd(m,a)\), its complete geometric factorization is
\[
 \prod_{\eta\in\mu_h}
   \left(X^{m/h}-\eta w^{a/h}\right).
\]
Each factor is irreducible; the full splitting field has geometric group \(C_{m/h}\), with all factors sharing that field. Its exact arithmetic constants are \(k_0(\mu_m)\), and its actions on all \(m\) roots are
\[
 j\longmapsto uj+e\pmod m,\qquad e\equiv0\pmod h,
\]
with one cyclotomic exponent \(u\).

The geometric group of the full residual is the product of the component groups, because the edge-variable sets are independent. Arithmetically, there is one common action on \(k_0(\mu_m)\) across all nonconstant components. Isolated vertices add only the zero factor; they do not enlarge the splitting field.

Since maximum-matching monomials are distinct, the residual has nonzero constant term in the coefficient field. Thus the zero multiplicity of the full polynomial is exactly \(d(N-2\nu)\). If there are no edges, the residual is \(1\), the full polynomial is \(X^{dN}\), and the Galois group is trivial.

## 5. References and related family

The line-graph correspondence and standard multivariate conventions appear in Jonathan Leake and Nick Ryder, *Generalizations of the Matching Polynomial to the Multivariate Independence Polynomial*, Algebraic Combinatorics 2 (2019), 781–802, [DOI 10.5802/alco.63](https://doi.org/10.5802/alco.63), [primary text](https://www.numdam.org/article/ALCO_2019__2_5_781_0.pdf). That paper is not being cited as proving these exact Galois groups. The group proof and all exponent boundaries are supplied above, using [Kummer theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

The [weighted-independence chapter](weighted-independence-complete-groups.html) proves the broader graph theorem with unequal positive spectral weights. The [rook chapter](rook-independent-power-groups.html) treats independent cell activities in their natural unsigned normalization.
