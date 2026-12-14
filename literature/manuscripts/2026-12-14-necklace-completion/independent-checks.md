## Independent arithmetic formula and squarefreeness check {#necklace-2pq-independent-checks}

### An explicit finite arithmetic rule

Write the eight terms of (M1) as \(\sum_{i=1}^8\epsilon_iX^{e_i}\), where

\[
\begin{array}{c|rrrrrrrr}
e_i&1&2&q&2q&p&2p&pq&2pq\\
\epsilon_i&-1&1&1&-1&1&-1&-1&1.
\end{array}
\]

For a positive integer \(m\), put

\[
 c_m(t)=\sum_{d\mid\gcd(m,t)}d\,\mu(m/d),\qquad
 T_m=8\varphi(m)+2\sum_{i<j}\epsilon_i\epsilon_j c_m(e_i-e_j).
\tag{A5}
\]

Define the finite candidate set and its selected subset by

\[
 \mathcal D_{p,q}=
 \bigcup_{i<j}\{m\ge1:m\mid210|e_i-e_j|\},
 \qquad
 \mathcal C_{p,q}=\{m\in\mathcal D_{p,q}:T_m=0\}.
\tag{A6}
\]

Then the complete cyclotomic part is

\[
 C_{2pq}(X)=\prod_{m\in\mathcal C_{p,q}}\Phi_m(X).
\tag{A7}
\]

**Proof that the candidate list is exhaustive.** Mann's theorem says that in a minimal vanishing rational linear relation among \(k\) roots of unity, the order of the quotient of any two roots divides the product of primes at most \(k\). If \(P_{2pq}(\zeta_m)=0\), take a minimal nonempty vanishing subrelation among its eight terms. It has at least two terms. For two distinct exponents in it, the order

\[
 \frac{m}{\gcd(m,e_i-e_j)}
\]

divides \(2\cdot3\cdot5\cdot7=210\). Consequently \(m\mid210(e_i-e_j)\), proving \(m\in\mathcal D_{p,q}\). We use the statement of Mann's theorem recorded in the introduction of Evertse's paper on short sums of roots of unity; no assertion about a theorem number in the unread original text is needed.

**Proof that the selection rule is exact.** If \(\zeta_m\) is a primitive \(m\)-th root of unity, elementary inclusion and exclusion gives

\[
 \sum_{u\in(\mathbb Z/m\mathbb Z)^\times}\zeta_m^{ut}=c_m(t).
\]

Expanding the square therefore gives the exact nonnegative integer identity

\[
 T_m=\sum_{u\in(\mathbb Z/m\mathbb Z)^\times}
       \left|P_{2pq}(\zeta_m^u)\right|^2.
\tag{A8}
\]

It vanishes precisely when every summand vanishes, equivalently when \(\Phi_m\mid P_{2pq}\). This proves (A7) once squarefreeness is established. The checker `cyclotomic.py` implements (A5)–(A6) using only exact integers; it performs no polynomial factorization.

### Squarefreeness and parity

Except at \((p,q)=(7,5)\), we have

\[
 2pq>pq+3p+3q+3,
 \qquad\text{equivalently}\qquad (p-3)(q-3)>12.
\tag{A9}
\]

On \(|X|=1\), the leading term \(2pqX^{2pq-1}\) of \(P'_{2pq}\) therefore strictly dominates the sum of the absolute values of all its other terms. Rouché's theorem places every root of \(P'_{2pq}\) strictly inside the unit disk. Every nonzero root of \(P_{2pq}\) is an algebraic unit, since \(P_{2pq}/X\) is monic integral with constant coefficient \(-1\). If such a root were multiple, every conjugate would also be a root of \(P'_{2pq}\), and the absolute value of its norm would be strictly less than one. This contradicts that it is a unit. The zero root is simple because \(P'_{2pq}(0)=-1\).

At the single exceptional pair, exact Euclidean division over \(\mathbb F_{11}\) gives

\[
 \gcd\bigl(P_{70}\bmod11,P'_{70}\bmod11\bigr)=1.
\]

The degree of \(P_{70}\) is preserved modulo \(11\), so this proves squarefreeness over \(\mathbb Q\). The computation is replayed in `verify_boundaries.py`.

Both \(1\) and \(-1\) are roots, with

\[
 P'_{2pq}(1)=(p-1)(q-1),\qquad
 P'_{2pq}(-1)=-3(p-1)(q-1).
\tag{A10}
\]

Thus \(\Phi_1\) and \(\Phi_2\) occur once. Every other cyclotomic polynomial has even degree and constant coefficient \(1\). It follows that \(C_{2pq}\) has even degree and constant coefficient \(-1\), whereas \(R_{2pq}\) has odd degree and constant coefficient \(1\). Its nonconstancy will also follow from the factor-reversal argument above.

Finally, a root of unity of order \(d\) becomes a root of order \(d/\gcd(d,s)\) upon raising to the \(s\)-th power. This proves

\[
 \Phi_m(X^s)=\prod_{\substack{d\mid ms\\d/\gcd(d,s)=m}}\Phi_d(X).
\tag{A11}
\]

No factor in this product is repeated in characteristic zero, and the order \(m\) is uniquely determined by \(d\). Consequently different outer factors in (M6) do not overlap.
