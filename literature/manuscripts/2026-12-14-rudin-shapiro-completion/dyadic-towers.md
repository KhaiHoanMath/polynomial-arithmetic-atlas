# Every dyadic input tower {#rudin-shapiro-dyadic}

The preceding proof also gives a complete factorization after every dyadic input substitution. This is an additional result beyond the original catalogue scope. No computation enters its proof.

Write \(F^*(X)=X^{\deg F}F(1/X)\). Call \(F\in\mathbb Z[X]\) integer phase
rigid if every integer polynomial \(G\) of the same degree satisfying
\(GG^*=FF^*\) is one of \(F,-F,F^*,-F^*\).

## Dilation lemma

**Lemma D1 (dilation of autocorrelation rigidity).** Let \(D=2^k-1\), \(k\ge0\), and suppose every coefficient of
\(F\in\mathbb Z[X]\), of degree \(D\), is a sign. If \(F\) is integer phase
rigid, then \(F(X^{2^j})\) is integer phase rigid for every \(j\ge0\).

**Proof.** Put \(r=2^j\) and suppose \(GG^*=F(X^r)F^*(X^r)\), with
\(\deg G=rD\). The constant coefficient of this identity is a sign, so the
constant and leading coefficients of \(G\) are signs. Reduction modulo two
preserves its degree and gives
\[
\overline G\,\overline G^*=(1+X^r+\cdots+X^{rD})^2=(X+1)^{2rD}.
\]
Unique factorization in \(\mathbb F_2[X]\) and the degree force
\[
\overline G=(X+1)^{rD}=1+X^r+\cdots+X^{rD}.
\]
The middle coefficient of the original identity says \(\sum_i g_i^2=D+1\).
The \(D+1\) odd coefficients at \(0,r,\ldots,rD\) already contribute at
least \(D+1\). Hence each is a sign and every other coefficient is zero.
Thus \(G(X)=H(X^r)\), where \(H\) is Littlewood of degree \(D\). Injectivity
of substitution gives \(HH^*=FF^*\), and phase rigidity finishes. \(\square\)

The hypothesis \(D=2^k-1\) is used essentially. The lemma does not assert
the same conclusion for arbitrary odd input powers.

## Both Rudin–Shapiro recurrences

Let
\[
P_0=Q_0=1,\quad P_{k+1}=P_k+X^{2^k}Q_k,\quad
Q_{k+1}=P_k-X^{2^k}Q_k.
\]
Theorem R1 and (C21) establish phase rigidity of both sequences,
and their monic reciprocal gcds are
\[
\gcd(P_k,P_k^*)=\begin{cases}1&k\text{ even},\\X+1&k\text{ odd},\end{cases}
\quad
\gcd(Q_k,Q_k^*)=\begin{cases}1&k\text{ even},\\X-1&k\text{ odd}.\end{cases}
\tag{D1}
\]
The odd linear factors are simple. Phase rigidity transfers from \(P_k\)
to \(Q_k\) using \(Q_k=(-1)^{k+1}P_k^*(-X)\): reversal and sign preserve the
identity, and \((F(-X))^*=(-1)^{\deg F}F^*(-X)\) supplies the same scalar
on both sides for sign substitution. Apply the dilation lemma separately
to \(P_k\) and \(Q_k\). No replacement of \(-X^r\) by \((-X)^r\) is used.

Reversal commutes with composition. The monic gcd of \(A(X^r),B(X^r)\)
is the composition of the original monic gcd: divide by that gcd and
substitute into a Bézout identity for the coprime quotients. Thus (D1) gives
gcd \(1\) at even levels, gcd \(X^r+1\) for \(P_k(X^r)\) at odd levels,
and gcd \(X^r-1\) for \(Q_k(X^r)\) at odd levels.

For \(k\ge2\) the compositions are nonreciprocal. The factor-reversal
count in the phase proof therefore forces exactly one nonreciprocal
irreducible factor, of multiplicity one. The gcds identify all other
factors, and yield the following complete classification.

**Theorem D2 (complete dyadic towers).** For every \(j\ge0\), put \(r=2^j\).

* If \(k\ge2\) is even, \(P_k(X^r)\) and \(Q_k(X^r)\) are irreducible over
  \(\mathbb Q\).
* If \(k\ge3\) is odd, put \(R_{P,k}=P_k/(X+1)\),
  \(R_{Q,k}=Q_k/(X-1)\). Both \(R_{P,k}(X^r)\) and \(R_{Q,k}(X^r)\) are
  irreducible over \(\mathbb Q\), and the complete factorizations are
  \[
  P_k(X^r)=\Phi_{2^{j+1}}(X)R_{P,k}(X^r),\qquad
  Q_k(X^r)=\left(\prod_{i=0}^{j}\Phi_{2^i}(X)\right)R_{Q,k}(X^r).
  \]
* At \(k=1\), \(P_1(X^r)=\Phi_{2^{j+1}}(X)\) and
  \(Q_1(X^r)=-\prod_{i=0}^{j}\Phi_{2^i}(X)\).
* At \(k=0\), both polynomials are the unit \(1\).

Here \(\Phi_{2^0}=\Phi_1=X-1\). Every displayed nonunit factor has
multiplicity one. The residuals do not share roots with the forced factors:
at such a root they take their nonzero base residual values at \(-1\), or
at \(1\), respectively. An overall sign of a displayed irreducible factor
is immaterial. \(\square\)
