# A further geometric criterion for multiple Hermite polynomials

**Khai-Hoan Nguyen-Dang — proof supplement, 6 December 2026.**

This supplement extends the geometric part of the multiple-Hermite note. It is a deduction proved here; no historical priority claim is made. All centers are independent variables, and all multi-index entries are positive integers. Write
\[
H_{\boldsymbol n}(X;\boldsymbol a)
 =\exp(-D^2/4)\prod_{j=1}^r(X-a_j)^{n_j},
\qquad N=\sum_jn_j,
\]
with \(r\ge2\). The main note proves that its arithmetic group is \(S_N\) whenever \(N\) is odd.

## The criterion

**Theorem.** Suppose \(N\ge3\) is odd. Choose a nonempty proper subset of the multi-index entries and let their sum be \(m\); put \(n=N-m\). If
\[
 C_{m,n}
 =\frac{N!\,\lfloor m/2\rfloor!\,\lfloor n/2\rfloor!}
 {\lfloor N/2\rfloor!\,m!\,n!}
 \tag{1}
\]
is not a square in \(\mathbb Q\), then the geometric group of
\(H_{\boldsymbol n}\) is \(S_N\). Hence the arithmetic and geometric groups coincide.

In particular, if some entry equals two and the odd total degree \(N\) is not a square, both groups are \(S_N\): in this case \(C_{2,N-2}=N\). The theorem is sufficient, not necessary. If (1) is a square, this criterion alone gives no conclusion about the geometric group.

**Proof.** Write \(h_s=\exp(-D^2/4)X^s\), and let \(d_s=\operatorname{disc}(h_s)\), with \(d_1=1\). The classical Hermite identities
\[
 h_s'=s h_{s-1},\qquad
 h_s=Xh_{s-1}-\frac{s-1}{2}h_{s-2}
\]
give, by induction on the resultant,
\[
 d_s=2^{-s(s-1)/2}\prod_{j=1}^s j^j,
 \qquad
 [d_s]=\left[\frac{s!}{\lfloor s/2\rfloor!}\right]
 \quad\text{in }\mathbb Q^*/\mathbb Q^{*2}.
 \tag{2}
\]
For the first identity, use
\(\operatorname{Res}(h_s,h_{s-1})
 =(-(s-1)/2)^{s-1}\operatorname{Res}(h_{s-1},h_{s-2})\)
and \(h_s'=s h_{s-1}\). For the squareclass identity, only odd indices in the product \(\prod j^j\) contribute.

Specialize the centers in the chosen subset to zero and every remaining center to \(u\). The resulting polynomial is
\[
 P_{m,n}(X,u)=\exp(-D^2/4)X^m(X-u)^n.
\]
Let \(D_{m,n}(u)=\operatorname{disc}_X P_{m,n}(X,u)\). Then
\[
 D_{m,n}(0)=d_N,
 \qquad \deg D_{m,n}=2mn,
 \qquad \operatorname{lc}_u D_{m,n}=d_m d_n.
 \tag{3}
\]
To verify the assertions at infinity, work with the local parameter \(v=1/u\). Near the first cluster,
\((-u)^{-n}P_{m,n}(X,u)\) tends coefficientwise to \(h_m(X)\); near the second,
\(u^{-m}P_{m,n}(u+Y,u)\) tends to \(h_n(Y)\). Both limiting polynomials have simple roots. Hensel lifting therefore gives \(m\) roots \(\xi_i+O(v)\) and \(n\) roots \(u+\eta_j+O(v)\), where the \(\xi_i\) and \(\eta_j\) are the roots of \(h_m\) and \(h_n\). In the product of squared root differences, the within-cluster factors tend to \(d_m d_n\), while the \(mn\) cross-cluster factors contribute \(u^{2mn}\). This proves (3).

Let \(\mathscr D(\boldsymbol a)=\operatorname{disc}_XH_{\boldsymbol n}\). If the geometric group were contained in \(A_N\), this polynomial would be a square in \(\overline{\mathbb Q}(\boldsymbol a)\). Every absolute irreducible factor would then have even exponent. Since characteristic zero makes the absolute factors of a rational irreducible polynomial distinct, every irreducible factor over \(\mathbb Q\) also has even exponent. Unique factorization would give
\(\mathscr D=cQ(\boldsymbol a)^2\) for some \(c\in\mathbb Q^*\) and \(Q\in\mathbb Q[\boldsymbol a]\). The specialization above is nonzero because its value at \(u=0\) is \(d_N\ne0\). Thus (3) would imply
\[
 \frac{d_N}{d_m d_n}
 =\left(\frac{Q(0)}{\operatorname{lc}Q}\right)^2
 \in\mathbb Q^{*2},
\]
where \(Q\) now denotes the specialized one-variable polynomial. By (2), this ratio has squareclass \([C_{m,n}]\), contradicting the hypothesis.

The geometric group is normal in the arithmetic group \(S_N\). For odd \(N\ge5\), every proper normal subgroup of \(S_N\) is contained in \(A_N\); for \(N=3\), the proper normal subgroups are \(1\) and \(A_3\). The geometric group is therefore \(S_N\). \(\square\)

## Examples and limits

For multi-indices \((2,3)\), \((2,5)\), and \((3,4)\), formula (1) gives \(5\), \(7\), and \(35/3\), respectively. Thus the geometric groups are \(S_5\), \(S_7\), and \(S_7\). Any larger multi-index admitting one of these subset-sum partitions has the same conclusion in the corresponding total degree.

For \((2,7)\), the criterion gives \(C_{2,7}=9\), a square. This is a limitation of the criterion and is not a claim that the group is smaller than \(S_9\).

## References and provenance

The multiple-Hermite definition is the one in W. Van Assche and E. Coussement, *Some classical multiple orthogonal polynomials*, J. Comput. Appl. Math. **127** (2001), 317–347, §3.4, [DOI: 10.1016/S0377-0427(00)00503-3](https://doi.org/10.1016/S0377-0427(00)00503-3), [author preprint](https://arxiv.org/pdf/math/0103131). The Hermite recurrence and derivative identities are classical; see [NIST DLMF §18.9](https://dlmf.nist.gov/18.9), Table 18.9.1 and (18.9.25), with the monic normalization \(h_s=2^{-s}H_s\). The discriminant formula in (2) is also the classical Hermite specialization of the discriminant formulas discussed by M. Sawa and Y. Uchida, *Discriminants of classical quasi-orthogonal polynomials, with combinatorial and statistical applications*, J. Math. Soc. Japan **71** (2019), 831–860, [Theorem 3.8](https://doi.org/10.2969/jmsj/79877987). The new deduction recorded in this supplement is criterion (1) for the independent-center family; a complete historical priority claim has not been established.
