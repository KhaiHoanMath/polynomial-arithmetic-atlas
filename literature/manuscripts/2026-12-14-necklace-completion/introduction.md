## Complete statement {#necklace-2pq-theorem}

Let \(p>q\ge5\) be distinct odd primes. We use the integral normalization of the necklace polynomial

\[
 P_n(X)=\sum_{d\mid n}\mu(d)X^{n/d}.
\]

In the present family this is

\[
 P_{2pq}(X)=X^{2pq}-X^{pq}-X^{2p}-X^{2q}+X^p+X^q+X^2-X.
\tag{M1}
\]

Set

\[
 C_{2pq}(X)=\operatorname{lcm}\bigl(X^{p-1}-1,X^{q-1}-1,\Phi_6(X)\bigr),
 \qquad \Phi_6(X)=X^2-X+1,
\tag{M2}
\]

where the least common multiple is monic, and put

\[
 R_{2pq}(X)=\frac{P_{2pq}(X)}{X C_{2pq}(X)}.
\tag{M3}
\]

**Main theorem.** For every pair of distinct odd primes \(p>q\ge5\) and every positive integer \(s\), the polynomial

\[
 \boxed{R_{2pq}(X^s)\text{ is irreducible over }\mathbb Q.}
\tag{M4}
\]

Moreover, \(C_{2pq}\) is exactly the complete cyclotomic part of \(P_{2pq}\), every cyclotomic factor occurs once, and \(P_{2pq}\) is squarefree. The polynomial \(R_{2pq}\) has odd degree and constant coefficient \(1\). With

\[
 \mathcal C_{p,q}=\{m:m\mid p-1\text{ or }m\mid q-1\}\cup\{6\},
\tag{M5}
\]

the complete irreducible factorization after any positive power substitution is

\[
 P_{2pq}(X^s)
 =X^s R_{2pq}(X^s)
   \prod_{m\in\mathcal C_{p,q}}
   \prod_{\substack{d\mid ms\\ d/\gcd(d,s)=m}}\Phi_d(X).
\tag{M6}
\]

Every nonzero factor in (M6) occurs once. The zero root has multiplicity \(s\). Both the cyclotomic orders and the remaining irreducible factor are specified explicitly. More concretely, put

\[
 g=\gcd(p-1,q-1),\qquad
 \delta=\begin{cases}1,&p\equiv q\equiv2\pmod3,\\0,&\text{otherwise}.\end{cases}
\]

Then

\[
 C_{2pq}(X)=\frac{(X^{p-1}-1)(X^{q-1}-1)}{X^g-1}\,\Phi_6(X)^\delta,
\tag{M7}
\]

and

\[
 \deg R_{2pq}=2pq-p-q+1+g-2\delta.
\tag{M8}
\]

Thus the theorem classifies the complete factorization for every parameter pair; no factorization oracle or unresolved residual is hidden in its statement.

**Exact atlas scope.** This settles the entire existing record “Necklace at twice a product of two odd primes,” whose parameters are \(p>q\ge5\), including every power substitution. Previously that record proved the assertion only for \(q\in\{5,7,11\}\) or \(p>64q\). The new proof retains the original coefficient field and parameter range. It does not determine the Galois group at every pair, and it does not settle the larger conjecture for arbitrary squarefree necklace indices.

**Corollary for nonsquarefree indices.** If \(\operatorname{rad}(n)=2pq\) with \(p>q\ge5\), then

\[
 P_n(X)=P_{2pq}\bigl(X^{n/(2pq)}\bigr),
\]

so (M6) gives its complete rational factorization as well. This identity follows directly from the defining Möbius sum: only squarefree divisors contribute. Scaling from \(P_n\) to the usual necklace polynomial \(P_n/n\) does not alter irreducible factors.

The proof consists of uniform arguments and explicitly bounded exact computations. It does not extrapolate from a list of tested primes. All finite proof inputs, including complete modular factor coefficients, are supplied with reproducible checkers in the accompanying repository; the certificate appendix gives the exact location and commands.

## How the infinite parameter range is closed {#necklace-2pq-ranges}

The following table describes a partition of the full parameter range. A support is *collision-free* when its 28 positive pairwise differences are distinct.

| Parameter range | Seed irreducibility | Every positive substitution power |
|:---|:---|:---|
| \(q\ge131\) | Uniform Laurent lift | The same uniform lift |
| \(q<131\), collision-free support | Eight-mark reconstruction | Reconstruction after dilation |
| \(67\le q<131\), support collision | Refined uniform Laurent lift | Capelli and a recorded noncube witness |
| \(5\le q<67\), support collision | Complete modular certificates for 35 pairs | Capelli and a recorded noncube witness |

Every \(p>4q\) has collision-free support. Hence the last two rows contain only finitely many pairs: exactly 18 and 35, respectively. The 53 noncube witnesses all use rational primes at most \(103\). Reciprocal noncyclotomic factors are independently excluded for all parameters by two eliminations, a quantitative house bound and the complete 4,554-case modular gcd list.

The next sections prove each entry of this table. The final section assembles them without a remaining parameter restriction.
