# Three infinite irreducibility families for ordinary Eulerian polynomials

Let
\[
A_n(Z)=\sum_{\sigma\in S_n}Z^{\operatorname{des}(\sigma)},\qquad
R_n(Z)=
\begin{cases}
A_n(Z),&n\text{ odd},\\
A_n(Z)/(Z+1),&n\text{ even}.
\end{cases}
\]
For every odd prime \(p\), the polynomials \(R_p,R_{p+1},R_{2p-1}\) are irreducible over \(\mathbb Q\).

**Proof.** The standard generating identity is
\[
\frac{A_n(Z)}{(1-Z)^{n+1}}=\sum_{j\ge0}(j+1)^nZ^j.
\]
For \(n\ge1\), Fermat's congruence applies also when \(p\mid j+1\), and gives
\[
A_{n+p-1}(Z)\equiv(1-Z)^{p-1}A_n(Z)\pmod p.
\]
Since \(A_1=1\) and \(A_2=Z+1\), this implies
\[
A_p\equiv(1-Z)^{p-1},\quad
A_{p+1}\equiv(Z+1)(1-Z)^{p-1},\quad
A_{2p-1}\equiv(1-Z)^{2p-2}\pmod p.
\]
Reciprocity supplies the exact factor \(Z+1\) in even index; division is valid in \(\mathbb Z[Z]\) and commutes with reduction because the divisor is monic. Each translated residual \(R_n(X+1)\), for \(n=p,p+1,2p-1\), is therefore monic and congruent to its leading monomial modulo \(p\). Its constant term is respectively
\[
p!,\qquad (p+1)!/2,\qquad (2p-1)!,
\]
each of \(p\)-adic valuation exactly one. Eisenstein's criterion proves the assertion. \(\square\)

This also proves that the splitting group contains a cycle of the full residual degree: the Eisenstein extension at \(p\) is totally ramified and tame, because the degrees are \(p-1,p-1,2p-2\). It does **not** by itself identify the full group \(C_2\wr S_{\deg R_n/2}\).

The first family is contained in Sharma–Straus, Theorem 6 with \(r=1\), *Canadian Mathematical Bulletin* **17** (1974), 265–273, DOI [10.4153/CMB-1974-052-x](https://doi.org/10.4153/CMB-1974-052-x), [primary PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C8F1019355B9DAEDF0FC0F60677DEAC7/S0008439500070818a.pdf/div-class-title-on-the-irreducibility-of-a-class-of-euler-frobenius-polynomials-div.pdf). Heidrich's factorization paper is a further historical reference: *Journal of Number Theory* **18** (1984), 157–168, DOI [10.1016/0022-314X(84)90050-7](https://doi.org/10.1016/0022-314X(84)90050-7). The proof above is supplied in full and makes no priority claim.

For the Fubini polynomial
\[
F_n(X)=\sum_{k=0}^n k!{n\brace k}X^k
=X(1+X)^{n-1}A_n\!\left(\frac{X}{1+X}\right),
\]
the invertible rational substitution transfers the same three irreducibility families after removing \(X\) and, in even index, \(2X+1\).
