# Independent audit: the fixed-prime Littlewood asymptotic

14 December 2026. Sections 7–9 of `arithmetic/kac_littlewood_complete_probability_proof.md` are correct, using their preceding all-orders comparison (K3). No enumeration was used, and no correction is required.

## Characteristic two and disjointness

For even \(n\), put \(t=n+1\), which is odd. Every reduction is
\[
 S_t(X)=(X^t-1)/(X-1)\in\mathbb F_2[X].
\]
The derivative of \(X^t-1\) is \(X^{t-1}\), so \(S_t\) is squarefree, and \(S_t(1)=1\). If \(d\) is odd, factorization of \(X^d-1\), together with its squarefreeness, proves that the roots of \(\overline\Phi_d\) have exact multiplicative order \(d\). For \(m=2^ad\),
\[
 \overline\Phi_m=\overline\Phi_d\quad(a=0,1),\qquad
 \overline\Phi_m=\overline\Phi_d^{2^{a-1}}\quad(a\ge2).
\]
Consequently an integer cyclotomic factor must have order \(d\) or \(2d\), where \(d>1\) is an odd divisor of \(t\). Monicity ensures that reduction never loses degree. If both partner factors occurred, their product would divide the polynomial over \(\mathbb Z[X]\), and its reduction would be \(\overline\Phi_d^2\), impossible. This also excludes every repeated cyclotomic factor.

## Exact probability, lattice, and Gaussian constant

For an odd prime \(p\mid t\), write \(q=t/p\). There are exactly \(q\) coefficients in each residue class modulo \(p\). Their sums must all agree for \(\Phi_p\) to divide the polynomial. Thus
\[
 a_{p,q}=2^{-pq}\sum_{j=0}^q\binom qj^p.
\]
The substitution \(X\mapsto-X\) preserves the coefficient law and exchanges the two disjoint partner events, so their union has probability \(2a_{p,q}\).

For \(r=p-1\), this is the return probability after \(q\) iid steps of
\[
 Z=(B_1-B_p,\ldots,B_r-B_p),
\]
with independent fair Bernoulli variables. The support contains \(0,e_1,\ldots,e_r\). Its lattice is exactly \(\mathbb Z^r\), of covolume one, and its characteristic function has modulus one only at the origin modulo \(2\pi\mathbb Z^r\). There is no additional parity factor when \(q\) is odd.

Complementing every Bernoulli variable sends \(Z\) to \(-Z\). Hence the law is symmetric, and
\[
 \Sigma=(I_r+J_r)/4,\qquad \det\Sigma=p/4^{p-1},\qquad
 \log\psi(\theta)=-\tfrac12\theta^T\Sigma\theta+O_p(\|\theta\|^4).
\]
On a sufficiently small fixed neighborhood, both exponents have a negative quadratic upper bound. The difference between \(\psi(\theta)^q\) and its Gaussian approximation is therefore at most
\[
 C_pq\|\theta\|^4e^{-c_pq\|\theta\|^2}.
\]
Its integral in \(r\) dimensions is \(O_p(q^{-r/2-1})\). The complementary torus region and omitted Gaussian tail are exponentially small. Fourier inversion gives
\[
 a_{p,q}=\frac1{(2\pi q)^{r/2}\sqrt{\det\Sigma}}
              +O_p(q^{-r/2-1})
 =\frac1{\sqrt p}\left(\frac2{\pi q}\right)^{(p-1)/2}
              +O_p(q^{-(p+1)/2}).
\]
The claimed relative error \(O_p(q^{-1})\) and the degree-two constant both follow exactly.

## Exhaustion below the threshold

Suppose \(p\) is the least prime divisor of \(t\). Another allowed prime order is at least \(p+2\), so its totient is at least \(p+1\). A prime-power order of exponent at least two has totient at least \(p(p-1)\). An order with at least two distinct prime factors has totient at least \((p-1)^2\). Both bounds are at least \(p+1\) for \(p\ge3\). Thus \(p\) and \(2p\) are the only allowed orders of degree less than \(p+1\).

Apply (K3) with the fixed threshold \(R=p+1\) and substitute \(q=(n+1)/p\). This proves
\[
 \mathbb P(L_n\text{ reducible})=
 \frac2{\sqrt p}\left(\frac{2p}{\pi(n+1)}\right)^{(p-1)/2}
 +O_p(n^{-(p+1)/2}).
\]
The statement is correctly restricted to fixed \(p\). At the initial whole-degree case \(n=p-1\), the relevant cyclotomic polynomial is not a proper factor; this is explicitly excluded from the asymptotic interpretation in the source note. Its fixed-threshold hierarchy also correctly avoids any uniform assertion when the threshold grows with \(n\).
