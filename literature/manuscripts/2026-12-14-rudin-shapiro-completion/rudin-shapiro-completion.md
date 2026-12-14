# Main theorem and proof strategy {#rudin-shapiro-theorem}

## Abstract

We determine the factorization over \(\mathbb Q\) of every polynomial in the two classical Rudin–Shapiro sequences. At even levels the polynomials are irreducible. At odd levels each has its familiar linear factor and one irreducible complementary factor. The proof combines an integral autocorrelation rigidity theorem with a comparison of two explicitly determined \(2\)-adic Newton polygons. The rigidity argument is uniform: four coefficient equations and an elementary property of the binary coefficient sequence exclude every nontrivial change of signs. A divided-difference estimate then separates the root valuations of the polynomial from those of its reciprocal projection. Every argument needed for the complete result is included below. Exact finite checks accompany the proof as reproducible verification of the identities, not as a substitute for the infinite argument.

The reciprocal-gcd theorem also answers the unit-circle zero question posed as Problem 2.13 by Erdélyi [E20]: there are no unit-circle zeros at even levels, and exactly the forced simple zero at odd levels. A further dilation argument gives complete factorization in every dyadic input tower.

## The complete family

Define
\[
P_0(X)=Q_0(X)=1,\qquad
P_{k+1}(X)=P_k(X)+X^{2^k}Q_k(X),\qquad
Q_{k+1}(X)=P_k(X)-X^{2^k}Q_k(X).
\tag{M1}
\]
For \(k\ge0\), put \(\epsilon_k=0\) when \(k\) is even and \(\epsilon_k=1\) when \(k\) is odd. Set
\[
F_k(X)=\frac{P_k(X)}{(X+1)^{\epsilon_k}},\qquad
G_k(X)=\frac{Q_k(X)}{(X-1)^{\epsilon_k}}.
\tag{M2}
\]

**Theorem M (complete rational factorization).** The quotients in (M2) belong to \(\mathbb Z[X]\). For every \(k\ge2\), both \(F_k\) and \(G_k\) are irreducible over \(\mathbb Q\). Their common degree is
\[
d_k=2^k-1-\epsilon_k.
\tag{M3}
\]
For odd \(k\), the removed linear factor is simple. Thus (M2) is the complete factorization, up to nonzero rational constants. At \(k=0\) both polynomials are units, and at \(k=1\) they are \(1+X\) and \(1-X\).

No restriction on the size of \(k\) occurs. In particular, the theorem completes the entire original catalogue record `rudinshapiro-polynomials`, whose previous rational irreducibility certificates stopped at level \(10\). It does not determine the Galois group at every level; that separate column retains its earlier stated range.

For example,
\[
P_2(X)=1+X+X^2-X^3,
\qquad
P_3(X)=(X+1)\bigl((X^3-X^2+X)^2+1\bigr).
\tag{M4}
\]
The cubic and the sextic displayed in (M4) are irreducible, as are the degree \(15\), \(30\), \(63\), \(126\), and all subsequent residual polynomials.

## Two uniform ingredients

For a polynomial \(A\) of degree \(d\) with nonzero constant coefficient, write
\[
A^*(X)=X^dA(1/X)
\tag{M5}
\]
for its ordinary reversal. The proof establishes the following statements independently.

**Integral autocorrelation rigidity.** If \(H\in\mathbb Z[X]\) has degree \(2^k-1\) and
\[
HH^*=P_kP_k^*,
\tag{M6}
\]
then \(H\) is one of \(P_k,-P_k,P_k^*,-P_k^*\). Reversal of rational factors consequently shows that \(P_k\), for \(k\ge2\), has exactly one nonreciprocal irreducible factor, with multiplicity one.

**Exact reciprocal gcd.** With monic greatest common divisors,
\[
\gcd_{\mathbb Q_2[X]}(P_k,P_k^*)=
\begin{cases}
1,&k\text{ even},\\
X+1,&k\text{ odd}.
\end{cases}
\tag{M7}
\]
The same formula holds over \(\mathbb Q\). Every reciprocal factor must divide this gcd, so the two statements together give Theorem M.

The reciprocal-gcd proof includes the full local factorization pattern. At level \(2m\), the irreducible factor degrees over \(\mathbb Q_2\) are
\[
3,12,\ldots,3\cdot4^{m-1}.
\tag{M8}
\]
At level \(2m+1\), the residual factor degrees over \(\mathbb Q_2\) are
\[
6,24,\ldots,6\cdot4^{m-1}.
\tag{M9}
\]
These local patterns alone allow proper sums of degrees. It is the additional autocorrelation rigidity and reciprocal separation that establish rational irreducibility.

## Relation to the literature and scope of the note

The recurrence, binary coefficient formula, and reciprocal relation are classical; see Brillhart–Carlitz [BC70] and Brillhart [B73]. Brillhart–Lomont–Morton [BLM76] studied cyclotomic properties and recurrence relations at roots of unity. The autocorrelation coefficients have an extensive analytic literature; [ACDES19] gives a modern treatment. The present proof concerns uniqueness from the entire finite autocorrelation and rational factorization. We do not infer a global factorization theorem from numerical data or claim historical priority merely from a literature search.

Parity and reflection arguments have classical antecedents in Golay-pair theory; see Borwein–Ferguson [BF04], Proposition 2.1, which credits Golay. Saffari–Shapiro [SS03] announced a stronger classification of binary complementary sequences, but explicitly deferred its proof. Xue–Wang [XW23] later proved the corresponding array classification while still describing the sequence classification as open. Our argument proves the required uniqueness directly for the fixed Rudin–Shapiro sequence and does not invoke the global sequence-classification assertion. Multivariate irreducibility before a monomial substitution would not, by itself, prove the univariate rational irreducibility needed here.

The all-level local polygons were already established in the atlas. Their complete proof is reproduced here to make the argument self-contained. The two additional steps in this note are the uniform sign-product rigidity argument and the reciprocal projection comparison. Neither invokes the desired irreducibility statement or a lower-level irreducibility hypothesis.

**Acknowledgement.** This work was prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences. The research and verification were assisted by AI. The included proof and exact checks are available for mathematical scrutiny; this note does not represent a Lean formalization or an external human peer review.

# Integral autocorrelation rigidity {#rudin-shapiro-rigidity}

We first prove the uniform rigidity statement independently of any rational irreducibility assertion or reciprocal-gcd calculation.

## Definitions and statement

Let
\[
P_0=Q_0=1,\qquad
P_{k+1}(X)=P_k(X)+X^{2^k}Q_k(X),\qquad
Q_{k+1}(X)=P_k(X)-X^{2^k}Q_k(X).
\]
For a polynomial \(F\) of degree \(d\) with nonzero constant term, its ordinary reversal is \(F^*(X)=X^dF(1/X)\). In particular,
\[
Q_k(X)=(-1)^kX^{2^k-1}P_k(-1/X),\qquad
P_k^*(X)=(-1)^{k+1}Q_k(-X)\quad(k\ge1).
\]
Write \(a_j\in\{1,-1\}\) for the infinite Rudin–Shapiro coefficients, so that
\[
P_k(X)=\sum_{j=0}^{2^k-1}a_jX^j,\qquad
a_0=1,\quad a_{2j}=a_j,\quad a_{2j+1}=(-1)^j a_j.
\tag{R1}
\]
Equivalently, \(a_j=(-1)^{v(j)}\), where \(v(j)\) counts overlapping adjacent pairs \(11\) in the binary expansion of \(j\).

These formulas follow directly from the defining recurrence. The coefficients of \(Q_k\) agree with those of \(P_k\) in the first half and have the opposite sign in the second half. Therefore the coefficient at \(2^k+j\) in \(P_{k+1}\) is \((-1)^{\lfloor j/2^{k-1}\rfloor}a_j\). Prefixing the binary expansion of \(j\) by \(1\) introduces exactly the corresponding adjacent pair, proving the binary formula by induction. Appending a final \(0\) or \(1\) then gives (R1). The signed reciprocal identity is likewise a direct induction from the defining recurrence, beginning with \(k=0,1\).

**Theorem R1 (integral autocorrelation rigidity).** Let \(k\ge0\), put \(D=2^k-1\), and let \(G\in\mathbb Z[X]\) have degree \(D\). If
\[
G(X)G^*(X)=P_k(X)P_k^*(X),
\tag{R2}
\]
then \(G\in\{P_k,-P_k,P_k^*,-P_k^*\}\).

Thus every integer polynomial with the same finite autocorrelation as \(P_k\) differs only by overall sign and reversal.

**Corollary R2.** For every \(k\ge2\), \(P_k\) has exactly one nonreciprocal irreducible factor over \(\mathbb Q\), and that factor has multiplicity one. All its other irreducible factors are reciprocal. The same assertion holds for \(Q_k\).

Here an irreducible polynomial is reciprocal when its reversal is a nonzero scalar multiple of itself. The corollary alone does not identify or exclude remaining reciprocal factors.

## Rigidity for the product with sign substitution

**Lemma R3.** Let \(m\ge0\), \(L=2^m\), and \(H=P_m\). Suppose
\[
U(X)=\sum_{j=0}^{L-1}u_jX^j,\qquad u_j\in\{1,-1\},\quad u_0=1,
\]
and
\[
U(X)U(-X)=H(X)H(-X).
\tag{R3}
\]
Then \(U=H\) or \(U=H(-X)\).

### Initial coefficients and small lengths

For \(L=1\), the statement is immediate. For \(L\ge2\), replacement of \(U(X)\) by \(U(-X)\) permits normalization \(u_1=1\). We prove \(U=H\) under this normalization.

Suppose first that \(L\ge16\). The coefficients of degrees \(2,4,6\) in (R3), in order, give
\[
2u_2-1=1,\qquad
2u_4-2u_3+1=5,\qquad
2u_6-2u_5+1=-3.
\]
Therefore \((u_0,\ldots,u_6)=(1,1,1,-1,1,1,-1)\). The coefficient of degree \(8\) gives \(u_8=u_7\), and that of degree \(10\) gives
\[
u_{10}-u_9+2u_7=2.
\]
If \(u_7=-1\), this forces \(u_{10}-u_9=4\), impossible for signs. Hence \(u_7=u_8=1\). Any first discrepancy has index at least \(9\).

For \(L=2\), normalization determines the polynomial. For \(L=4\), degree \(2\) gives \(u_2=1\), and degree \(4\), with \(u_4=0\), gives \(-2u_3+1=3\), hence \(u_3=-1\). For \(L=8\), the degree \(2,4,6\) calculations above remain valid; degree \(8\), now with \(u_8=0\), gives \(-2u_7+1=-1\), hence \(u_7=1\). This settles the shorter lengths.

### An exact local property of the Rudin–Shapiro coefficients

For the rest of this lemma, \(L\ge16\). Extend the finite coefficients of \(H\) by zero for indices at least \(L\). If \(r\) is odd and
\[
a_r=a_{r+1}=a_{r+2}=-a_{r+3}=b\in\{1,-1\},
\tag{R4}
\]
then
\[
r\equiv11\pmod {16},\qquad
(a_{r+4},a_{r+5},a_{r+6},a_{r+7})=(b,cb,cb,cb)
\tag{R5}
\]
for some \(c\in\{-1,0,1\}\). The zero case occurs only at \(r=L-5\).

To prove this, write \(r=2n+1\). Equality of \(a_{r+1}\) and \(a_{r+2}\), using (R1), makes \(n\) odd. Write \(n=2t+1\). The equality \(a_{r+3}=-a_{r+1}\) makes \(t\) even. Writing \(t=2s\) gives \(r=8s+3\). Now
\[
a_{8s+3}=-a_s,\qquad a_{8s+4}=(-1)^s a_s.
\]
Their equality makes \(s\) odd, and hence \(r\equiv11\pmod {16}\). Furthermore,
\[
a_{8s+7}=(-1)^s a_s=-a_s=b,
\qquad
a_{8s+8}=a_{8s+9}=a_{8s+10}=a_{s+1}.
\]
This proves (R5) when the indices are below \(L\). Since \(16\mid L\), the largest possible index congruent to \(11\) is \(L-5\); there the first displayed coefficient is still \(b\), while the last three are all zero. This proves the finite version as well.

### Elimination of the first discrepancy

Suppose \(U\ne H\), and let \(r\) be their first differing coefficient. We have \(r\ge9\). Comparing degree \(r\) in (R3) shows that \(r\) is odd, since an even first discrepancy contributes \(2(u_r-a_r)\ne0\).

Write
\[
U(X)=H(X)+2X^rD(X),\qquad D(X)=\sum_{j\ge0}d_jX^j.
\]
Then \(d_0=-a_r\), and
\[
d_j\in\{0,-a_{r+j}\}\quad(j\ge0),
\tag{R6}
\]
including the zero-extended tail. Since \(r\) is odd, (R3) becomes
\[
H(-X)D(X)-H(X)D(-X)-2X^rD(X)D(-X)=0.
\tag{R7}
\]
At degrees \(1,3,5,7\), the last term is absent because \(r\ge9\). Multiply \(D\) and its permitted coefficient block in (R6) by the common sign \(a_r\); these four linear equations are homogeneous, so we may use the normalization \(a_r=1\), \(d_0=-1\). The coefficients of \(H\) at degrees zero through seven are \((1,1,1,-1,1,1,-1,1)\).

The degree-one equation gives \(d_1=-1\), forcing \(a_{r+1}=1\). The degree-three equation is \(d_3=d_2+2\). Since each \(d_j\) is zero or a sign, this forces \(d_2=-1\), \(d_3=1\), and therefore \(a_{r+2}=1\), \(a_{r+3}=-1\). Property (R5) now gives the normalized block
\[
(a_r,\ldots,a_{r+7})=(1,1,1,-1,1,c,c,c),\qquad c\in\{-1,0,1\}.
\]
The degree-five equation is \(d_5=d_4\). For \(c=-1\) or \(c=0\), the restrictions \(d_4\in\{0,-1\}\), \(d_5\in\{0,-c\}\) force \(d_4=d_5=0\). For \(c=1\), either both are zero or both are \(-1\).

Finally, the degree-seven equation is
\[
d_7=d_6-d_5-d_4-4.
\tag{R8}
\]
For \(c=-1\), its right side is \(-4\) or \(-3\), whereas \(d_7\in\{0,1\}\). For \(c=0\), it is \(-4\), whereas \(d_7=0\). For \(c=1\), it is at most \(-2\), whereas \(d_7\in\{0,-1\}\). Every case is impossible. This proves Lemma R3.

## Integral autocorrelation forces binary coefficients

Assume (R2). Constant coefficients give \(G(0)\operatorname{lc}(G)=\operatorname{lc}(P_k)\in\{1,-1\}\), so both endpoint coefficients of \(G\) are signs. Modulo two,
\[
P_k\equiv1+X+\cdots+X^D=(X+1)^D.
\]
Equation (R2) therefore implies that every irreducible factor of \(G\bmod2\) is \(X+1\). Since its degree is \(D\),
\[
G\equiv(X+1)^D\equiv1+X+\cdots+X^D\pmod2.
\]
All coefficients of \(G\) are odd. The coefficient of degree \(D\) in (R2) gives
\[
\sum_{j=0}^Dg_j^2=\sum_{j=0}^Da_j^2=D+1.
\]
Exactly \(D+1\) odd squares occur, so each is one. Thus \(G\) is Littlewood. An overall sign permits \(g_0=1\).

## Mirror relation and reduction to half the length

The cases \(k=0,1\) are immediate. For \(k\ge2\), set \(L=2^{k-1}\), \(D=2L-1\), and \(s=a_D=(-1)^{k-1}\). Binary complementation gives
\[
a_{D-i}=s(-1)^ia_i\qquad(0\le i<L).
\tag{R9}
\]
Indeed, if the binary digits of \(i\) are \(b_0,\ldots,b_{k-1}\), its top digit is zero. Modulo two, the adjacent-pair count in its complement differs by \((k-1)+b_0+b_{k-1}\equiv k-1+i\), proving (R9).

Put \(V=(G-P_k)/2\in\mathbb Z[X]\), and reverse \(V\) in the fixed degree \(D\): \(V^{\langle D\rangle}=X^DV(1/X)\), whether or not this is its actual degree. Subtracting \(P_kP_k^*\) from (R2), dividing by two, and reducing modulo two gives
\[
P_kV^{\langle D\rangle}+P_k^*V\equiv0\pmod2.
\]
Since \(P_k\equiv P_k^*\equiv(X+1)^D\) and \(\mathbb F_2[X]\) is an integral domain, \(V\equiv V^{\langle D\rangle}\pmod2\). The coefficient of \(V\) at \(i\) is odd precisely when \(g_i=-a_i\). Thus the sign-change set is symmetric under \(i\mapsto D-i\). Combining this with (R9) yields
\[
g_{D-i}=s(-1)^ig_i\quad(0\le i<L).
\]
Consequently some Littlewood polynomial \(A\) of degree \(L-1\), with constant term one, satisfies
\[
G(X)=A(X)+sX^DA(-1/X).
\tag{R10}
\]
For \(P_k\), the same expression uses \(H=P_{k-1}\).

Direct expansion gives
\[
\begin{aligned}
GG^*={}&X^D\bigl(A(X)A(1/X)+A(-X)A(-1/X)\bigr)\\
&+sA(X)A(-X)+sX^{2D}A(1/X)A(-1/X).
\end{aligned}
\tag{R11}
\]
The first line contains only odd exponents. The last two terms have only even exponents, supported respectively in \([0,2L-2]\) and \([2L,4L-2]\). Comparing even coefficients in the first interval with the corresponding expansion for \(P_kP_k^*\) gives \(A(X)A(-X)=H(X)H(-X)\). Lemma R3 gives \(A=H\) or \(A=H(-X)\). Substitution into (R10) gives \(G=P_k\) or \(G=sP_k^*\). Restoring the overall sign proves Theorem R1.

## The rational-factor consequence

The primitive integer irreducible factors of \(P_k\) have leading and constant coefficients equal to signs. Reversing any selection of these factors therefore gives an integral polynomial satisfying (R2).

Partition nonreciprocal irreducibles into unordered reversal classes \(\{f,f^*\}\), up to signs. If the total multiplicity in a class is \(e\), distributing its \(e\) factors between \(f\) and \(f^*\) gives \(e+1\) distinct products up to sign. Different classes contribute independently. Hence the number of distinct products obtainable in this way, up to sign, is
\[
\prod_{\text{nonreciprocal classes}}(e+1).
\]
For \(k\ge2\), \(P_k\) is not reciprocal: after normalization to constant term one, its reversal has coefficient \(-1\) at \(X\), while \(P_k\) has coefficient \(1\), by (R9). Theorem R1 makes the displayed product exactly two. Thus there is exactly one class and its total multiplicity is one. This proves Corollary R2. Reversal and sign substitution transfer it to \(Q_k\).

The reciprocal factors are determined in the following sections. In particular, the proof above is independent of that determination.

# Complete local Newton polygons {#rudin-shapiro-local}

We reproduce the all-level local argument. This section uses the defining recurrence and elementary properties of Newton polygons, but no global irreducibility result.

## Weighted Gauss valuations

Use the coordinate \(X=1+Y\). For \(t>0\), define
\[
w_t\left(\sum_j c_jY^j\right)
=\min_j\{v_2(c_j)+jt\},\qquad v_2(2)=1.
\tag{N1}
\]
As usual, \(v_2(0)=+\infty\). The function \(w_t\) is multiplicative and satisfies the ultrametric inequality; it extends to the rational function field by subtraction of valuations. Its value as a function of \(t\) is the lower envelope of the coefficient lines, equivalently the support function of the lower Newton polygon.

For \(0<t<1\), the involution \(X\mapsto-1/X\) sends
\[
Y\longmapsto-\frac{Y+2}{1+Y}.
\tag{N2}
\]
The image of \(Y\) has weight \(t\), and its denominator is a unit of weight zero. Substitution therefore cannot lower the weight of a polynomial. Applying the same argument to the inverse substitution proves equality. By the reciprocal identity for \(P_k,Q_k\),
\[
w_t(P_k(1+Y))=w_t(Q_k(1+Y))\qquad(0<t<1).
\tag{N3}
\]
At odd levels the factors \(X+1=Y+2\) and \(X-1=Y\) each have weight \(t\) on this interval.

Define
\[
h_m(t)=\min_{0\le j\le m}\{m-j+(4^j-1)t\},
\qquad b_m(t)=h_m(2t).
\tag{N4}
\]

**Theorem N (exact polygons).** For every \(m\ge0\),
\[
w_t(P_{2m}(1+Y))=h_m(t),\qquad
w_t\left(\frac{P_{2m+1}(1+Y)}{Y+2}\right)=b_m(t)
\quad(t>0).
\tag{N5}
\]
Consequently the complete lower Newton vertices are
\[
(4^j-1,m-j)\quad(0\le j\le m)
\tag{N6}
\]
in the even case, and
\[
(2(4^j-1),m-j)\quad(0\le j\le m)
\tag{N7}
\]
for the odd residual.

### Proof on the interval \(0<t<1\)

The initial case \(m=0\) is \(P_0=1\) and \(P_1/(X+1)=1\). Direct evaluation of the defining recurrence at \(X=\pm1\) gives
\[
P_{2m}(1)=P_{2m}(-1)=2^m,\qquad
P_{2m+1}(1)=2^{m+1},\qquad P_{2m+1}(-1)=0.
\tag{N8}
\]
Thus all the odd residuals used in the induction are integral polynomials.

The recurrence also gives the exact identity
\[
P_{k+2}=2P_k+(X^{2^{k+1}}-1)Q_{k+1}.
\tag{N9}
\]
If \(L\) is a positive power of two, every nonleading coefficient of \((1+Y)^L-1\) is even. It follows that
\[
w_t(X^L-1)=Lt\quad\left(0<t\le\frac1L\right),
\qquad
w_t(X^L-1)\ge1\quad\left(t\ge\frac1L\right).
\tag{N10}
\]
At \(t=1/L\), the leading monomial has weight one, whereas every other nonzero term has greater weight, so the first equality includes that endpoint.

Suppose the assertions are known through \(P_{2m-1}\), and put \(M=4^{m-1}\). To obtain \(P_{2m}\), apply (N9) with exponent \(2M\). On \(0<t\le1/(2M)\), the last vertices of the earlier polygons are active. The two summands in (N9) have weights
\[
1+(M-1)t,\qquad (4M-1)t.
\tag{N11}
\]
Their weights agree only at \(t=1/(3M)\). Away from that point the smaller weight determines the sum. On \(1/(2M)\le t<1\), the second summand has weight at least
\[
1+t+h_{m-1}(2t)>1+h_{m-1}(t),
\tag{N12}
\]
because \(h_{m-1}\) is nondecreasing. The first summand therefore determines the weight on that remaining interval. Together these comparisons give \(h_m(t)\). Equality at the isolated switch follows by continuity of the two piecewise linear functions.

Next apply (N9) to obtain \(P_{2m+1}\), with exponent \(4M\), and divide by \(X+1\). The two summands have weights
\[
1+b_{m-1}(t),\qquad w_t(X^{4M}-1)-t+h_m(t).
\tag{N13}
\]
On \(0<t\le1/(4M)\), their weights are respectively
\[
1+2(M-1)t,\qquad(8M-2)t,
\tag{N14}
\]
which agree only at \(t=1/(6M)\). On \(1/(4M)\le t<1\), the second weight is at least \(1-t+h_m(t)\), and
\[
h_m(t)>t+h_{m-1}(2t).
\tag{N15}
\]
For completeness, compare the \(j=0\) line \(m\) on the left with \(t+m-1\) on the right; the difference is \(1-t>0\). For \(j\ge1\), compare the \(j\)-th line on the left with the \((j-1)\)-st line on the right; the difference is \(2\cdot4^{j-1}t>0\). Each line on the left therefore exceeds the minimum on the right, which proves (N15). The first summand in (N13) determines the weight on the remaining interval. The resulting envelope is \(b_m(t)\), again including its switch by continuity. This finishes the simultaneous induction on \(0<t<1\).

### Recovering every root and the complete local factorization

Near \(t=0\), the envelopes in (N5) are given by their leading terms, of degrees \(4^m-1\) and \(2(4^m-1)\). For \(t<1\) sufficiently close to one, each envelope is the constant \(m\), attained uniquely by its constant coefficient. Indeed a term of positive degree cannot have a constant affine weight on an interval. Once the constant coefficient is uniquely lowest, increasing \(t\) preserves that property. This proves (N5) for all \(t>0\) and shows that (N6)–(N7) account for the entire polygons.

Each side has height one. In the even case its width is \(3\cdot4^j\); in the odd residual its width is \(6\cdot4^j\). Newton's theorem gives exactly that number of roots of valuation
\[
v_2(\alpha-1)=\frac1{3\cdot4^j}
\quad\hbox{or}\quad
v_2(\alpha-1)=\frac1{6\cdot4^j},
\qquad 0\le j<m,
\tag{N16}
\]
respectively. A root of valuation \(1/d\) generates a finite extension of \(\mathbb Q_2\) with ramification index divisible by \(d\); hence its minimal polynomial has degree at least \(d\). All conjugates have the same valuation. Since the side supplies only \(d\) roots counting multiplicity, it is exactly one irreducible degree-\(d\) factor, occurring once. This proves the complete local factor-degree assertions (M8)–(M9), including separability.

At \(Y=-2\), the odd residual has its uniquely lowest constant term: the preceding argument applies at weight one. It therefore does not vanish there. The removed root \(X=-1\) is simple, and its valuation after shifting is \(v_2(-1-1)=1\). This also verifies directly that no root was lost when dividing by \(X+1\). The reciprocal relation transfers every corresponding conclusion to \(Q_k\).

# A general reciprocal comparison and its application {#rudin-shapiro-reciprocal}

The exact local polygons now allow us to determine every reciprocal factor. We first prove a comparison lemma for arbitrary integral \(2\)-adic polynomials.

## The divided-difference comparison

**Lemma C1.** Let \(f\in\mathbb Z_2[X]\) be nonzero, let \(d=\deg f\), and let \(L\ge2d\) be odd. For \(s\in\{1,-1\}\), put
\[
T_s(X)=\frac{f(X^2)+sX^L f(X^{-2})}{X+s}.
\tag{C1}
\]
Then \(T_s\in\mathbb Z_2[X]\), and for every \(0<t<1\),
\[
\boxed{\quad w_t(T_s(1+Y))=w_{2t}(f(1+Y)).\quad}
\tag{C2}
\]

**Proof.** The numerator of (C1) is a polynomial because \(L\ge2d\). At \(X=-s\), one has \(X^2=1\) and \(sX^L=-1\), so the numerator vanishes. Division by the monic linear polynomial \(X+s\) is integral.

Work with \(x=1+Y\), \(U=x^2\), and \(V=x^{-2}\). Inverse powers of \(x\) have integral power-series coefficients and weight zero. For positive \(t\), the weights of their coefficients tend to infinity with the degree, so the minimum defining their weight is attained. We have
\[
U-1=2Y+Y^2,\qquad
V-1=-2Y+3Y^2-4Y^3+\cdots.
\tag{C3}
\]
For \(0<t<1\), the unique lowest-weight monomials are \(Y^2\) and \(3Y^2\), respectively, both of weight \(2t\). Write
\[
f(1+Z)=\sum_{j=0}^d b_jZ^j,\qquad
r=\min_j\{v_2(b_j)+2jt\}.
\tag{C4}
\]
The lowest monomials contributed by distinct indices have distinct degrees \(2j\). Thus even when weights tie, cancellation cannot remove all lowest terms, and
\[
w_t(f(U))=w_t(f(V))=r.
\tag{C5}
\]

The divided difference is
\[
D(U,V)=\frac{f(U)-f(V)}{U-V}
=\sum_{j\ge1}b_j\sum_{i=0}^{j-1}(U-1)^i(V-1)^{j-1-i}.
\tag{C6}
\]
Every term has weight at least \(r-2t\), whence \(w_t(D(U,V))\ge r-2t\), with the convention that the weight is infinite if the divided difference is zero.

Split the quotient as
\[
T_s(x)
=f(U)\frac{1+sx^L}{x+s}
-sx^L\frac{U-V}{x+s}D(U,V).
\tag{C7}
\]
The first quotient in (C7) is an integral polynomial whose value at \(x=1\) is odd: it is \(1\) for \(s=1\), and \(-L\) for \(s=-1\). Its weight is therefore zero. The first summand in (C7) has weight exactly \(r\).

On the other hand,
\[
U-V=\frac{(x-1)(x+1)(x^2+1)}{x^2}.
\tag{C8}
\]
On \(0<t<1\), both \(x-1\) and \(x+1\) have weight \(t\), and
\[
w_t(x^2+1)=w_t(2+2Y+Y^2)=\min(1,2t).
\tag{C9}
\]
This equality also holds at \(t=1/2\): the two lowest terms are distinct monomials. Hence the second summand in (C7) has weight at least
\[
(r-2t)+t+\min(1,2t)
=r+\min(t,1-t)>r.
\tag{C10}
\]
The first summand strictly determines the weight of the sum, proving (C2). \(\square\)

The strict positive gain in (C10) is the central point. The comparison holds for every polynomial \(f\) in the stated range and does not require any irreducibility assumption.

## The reciprocal projection of \(P_k\)

For \(k\ge1\), set
\[
N_k=2^k-1,\qquad s_k=(-1)^{k-1},\qquad
S_k=\frac{P_k+s_kP_k^*}{2}.
\tag{C11}
\]
The signed reciprocal identity gives \(s_kP_k^*(X)=Q_k(-X)\), so \(S_k=(P_k+Q_k(-X))/2\) has integer coefficients.

For \(k\ge3\), the coefficient recurrence and the mirror identity (R9) give
\[
S_k
=P_{k-2}(X^2)+X^{2^{k-1}+1}Q_{k-2}(-X^2)
=f(X^2)+s_kX^{N_k}f(X^{-2}),
\qquad f=P_{k-2}.
\tag{C12}
\]
Here are details of the projection identity. In the first half of the coefficient string, \(S_k\) retains the even positions and cancels the odd positions, because the signed reversed coefficient at position \(i\) is \((-1)^ia_i\). In the second half it retains precisely the odd positions. The first part is \(P_{k-2}(X^2)\). The second part is \(X^{2^{k-1}+1}Q_{k-2}(-X^2)\), by the same binary recurrence. Finally,
\[
Q_{k-2}(-X^2)=s_kX^{2(2^{k-2}-1)}P_{k-2}(X^{-2}),
\tag{C13}
\]
and the exponents sum to \(2^k-1\). At \(k=2\), the last expression in (C12) holds directly: \(S_2=1-X^3\) and \(f=P_0=1\).

The integer \(N_k\) is odd and at least \(2\deg f\). Apply Lemma C1 and use \(w_t(X+s_k)=t\) for \(0<t<1\). We obtain the exact identity
\[
\boxed{\quad
w_t(S_k(1+Y))
=t+w_{2t}(P_{k-2}(1+Y)),
\qquad k\ge2,\quad0<t<1.
\quad}
\tag{C14}
\]
Equivalently, after removing \(X-1\) for even \(k\), or \(X+1\) for odd \(k\), the lower Newton envelope of \(S_k\) is the preceding \(P\)-envelope with its argument multiplied by two.

## Disjoint root valuations

Put \(p_k(t)=w_t(P_k(1+Y))\). Theorem N and the linear factor at odd levels give
\[
p_{2m}(t)=h_m(t),\qquad
p_{2m+1}(t)=\min(t,1)+h_m(2t).
\tag{C15}
\]
Consequently (C14) reads
\[
\begin{aligned}
w_t(S_{2m}(1+Y))&=t+h_{m-1}(2t),\\
w_t(S_{2m+1}(1+Y))&=t+\min(2t,1)+h_{m-1}(4t),
\end{aligned}
\qquad0<t<1.
\tag{C16}
\]

For even \(k=2m\), all roots of \(P_k\) have shifted valuations
\[
\frac1{3\cdot4^j}\quad(0\le j<m).
\tag{C17}
\]
The only root valuations of \(S_k\) strictly between zero and one are
\[
\frac1{6\cdot4^j}\quad(0\le j<m-1).
\tag{C18}
\]
The set in (C18) is empty for \(m=1\). The two sets are disjoint, because equality would force an integer power of \(4\) to equal \(2\). Thus \(P_k\) and \(S_k\) have no common root.

For odd \(k=2m+1\ge3\), the root \(-1\) of \(P_k\) is simple and has shifted valuation one. Every other root has shifted valuation
\[
\frac1{6\cdot4^j}\quad(0\le j<m).
\tag{C19}
\]
The root valuations of \(S_k\) strictly between zero and one are
\[
\frac12,\qquad
\frac1{12\cdot4^j}\quad(0\le j<m-1).
\tag{C20}
\]
The sets in (C19) and (C20) are again disjoint. Every root of the residual \(P_k/(X+1)\) is accounted for in (C19), so it has no common root with \(S_k\).

In these comparisons, the root valuations are the breakpoints of the exact Gauss envelopes, or equivalently the negatives of the Newton slopes. Only values in \(0<t<1\) are needed: all roots of the even polynomial and of the odd residual lie in that range by Theorem N. The root \(-1\) at an odd level was treated separately. Thus no extension of (C14) to an endpoint is being assumed.

## Exact reciprocal gcd

Every common root of \(P_k\) and \(P_k^*\) is a root of \(S_k\). The preceding disjointness excludes all such roots for even \(k\) and all except the simple root \(-1\) for odd \(k\). The root \(-1\) is indeed common in the odd case. Therefore
\[
\boxed{
\gcd_{\mathbb Q_2[X]}(P_k,P_k^*)=
\begin{cases}
1,&k\ \text{even},\\
X+1,&k\ \text{odd},
\end{cases}}
\tag{C21}
\]
with monic gcds. The cases \(k=0,1\) are immediate. Extension of scalars preserves polynomial gcds, so the same formula holds over \(\mathbb Q\). Reversal and sign substitution give the corresponding statement for \(Q_k\), with \(X-1\) in odd levels.

# Completion of the rational factorization {#rudin-shapiro-completion}

We now combine the two arguments, with all parameter ranges unchanged.

**Proof of Theorem M.** For \(k\ge2\), Corollary R2 says that \(P_k\) has exactly one nonreciprocal irreducible rational factor and that it occurs once. Every other irreducible factor is reciprocal. A reciprocal irreducible factor of \(P_k\) divides \(P_k^*\), with the same multiplicity, and therefore divides the gcd in (C21).

When \(k\) is even, that gcd is \(1\). Hence the single nonreciprocal factor is all of \(P_k\), up to a constant, and \(P_k\) is irreducible.

When \(k\) is odd, the gcd is \(X+1\), with multiplicity one. Thus the complete factorization is
\[
P_k=(X+1)F_k,
\qquad F_k\ \text{irreducible over }\mathbb Q.
\tag{F1}
\]
The polynomial \(F_k\) has degree \(2^k-2\). The relation
\[
Q_k(X)=(-1)^kX^{2^k-1}P_k(-1/X)
\tag{F2}
\]
preserves irreducibility of nonconstant polynomials with nonzero constant coefficient. At odd levels it sends the factor \(X+1\) to a nonzero constant multiple of \(X-1\); it sends \(F_k\) to the degree-\(2^k-2\) residual of \(Q_k\). This proves the asserted factorization and irreducibility for \(Q_k\) as well. The cases \(k=0,1\) follow from the defining recurrence. \(\square\)

## Further exact consequences

**Corollary F1 (the only roots on the unit circle).** The polynomials \(P_{2m}\) and \(Q_{2m}\) have no complex root of absolute value one. At odd levels the only unit-circle roots are \(-1\) for \(P_{2m+1}\) and \(1\) for \(Q_{2m+1}\), each simple.

**Proof.** If a real-coefficient polynomial \(A\) vanishes at a complex number \(\alpha\) of absolute value one, it also vanishes at \(\overline\alpha=\alpha^{-1}\). Hence \(A^*(\alpha)=0\). Apply the exact reciprocal gcd. \(\square\)

This gives an affirmative answer to the question posed as Problem 2.13 in Erdélyi [E20]. It determines zeros on the unit circle; it makes no claim about the different questions in that paper concerning asymptotic proportions of zeros inside the disk.

**Corollary F2 (uniqueness from finite autocorrelation).** For every \(k\), the finite coefficient string of \(P_k\), and likewise that of \(Q_k\), is determined among integer strings of the same length by its entire aperiodic autocorrelation, up to simultaneous sign change and reversal.

**Proof.** The autocorrelation coefficients are the coefficients of \(P_kP_k^*\), shifted by its degree. Theorem R1 proves the assertion for \(P_k\). Reversal and \(X\mapsto-X\) transfer it to \(Q_k\). \(\square\)

**Corollary F3 (a general factor-reversal criterion).** Let \(A\in\mathbb Z[X]\) have leading and constant coefficients in \(\{1,-1\}\), and suppose that \(A\) is not reciprocal. Assume that every integer polynomial \(B\) of degree \(\deg A\) satisfying \(BB^*=AA^*\) lies in \(\{\pm A,\pm A^*\}\). Then \(A\) has exactly one nonreciprocal irreducible factor, occurring once, and
\[
\frac{A}{\gcd(A,A^*)}
\tag{F3}
\]
is irreducible over \(\mathbb Q\), up to a nonzero constant.

**Proof.** Apply the reversal-class counting argument in the proof of Corollary R2 to the irreducible factors of \(A\). Exactly one nonreciprocal reversal class occurs, with total multiplicity one. Every remaining factor is reciprocal and lies in the gcd with its entire multiplicity. \(\square\)

This separates two reusable tasks: prove uniqueness from an integral autocorrelation, and compute the reciprocal gcd. Lemma C1 gives a uniform way to carry out the second task for suitable recursive polynomials.

## What is, and is not, completed

The theorem covers every recurrence level in the original Rudin–Shapiro entry. There is no degree cutoff, unresolved exceptional index, density qualification, or hypothesis about a lower-level residual.

The proof determines all rational factors and every local factor degree over \(\mathbb Q_2\). The all-level Galois-group classification is a separate question. The previously recorded finite results, including the exceptional degree-six action at \(k=3\), are not enlarged by the present argument. The atlas accordingly changes this entry's factorization status to **Proved** while retaining its **Partial** Galois-group status.

Other Partial entries, including the terminating Bateman family, the unrestricted Stern families, and the Lanneau–Thiffeault family, are not completed by this note. Their original parameter scopes remain recorded separately.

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

# Exact verification and proof dependencies {#rudin-shapiro-verification}

The proof of Theorem M is entirely symbolic. It has no finite table of exceptional indices, no search-dependent step, and no assumed irreducibility certificate. The following exact checks expose sign errors, endpoint errors, and discrepancies between the formulas and the defined polynomial sequences.

## Autocorrelation and coefficient checks

The standard-library script *check_phase_rigidity.py* checks:

1. Every normalized Littlewood polynomial of lengths \(1,2,4,8,16\), against both product identities \(U(X)U(-X)=P_m(X)P_m(-X)\) and \(UU^*=P_mP_m^*\). In each case the complete set of solutions is exactly the set asserted by Lemma R3 or Theorem R1.
2. All occurrences of the local block used in (R4)–(R5) at levels \(4\) through \(12\), including the zero-extended endpoint \(r=L-5\): \(511\) blocks in total.
3. The four linearized coefficient equations at degrees \(1,3,5,7\), with all possible test values in \(\{-1,0,1\}\) for the remaining four coefficients.
4. The signed reciprocal, mirror, and binary coefficient identities through level \(10\).
5. The half-length autocorrelation expansion (R11) for every normalized sign string of lengths \(1,2,4,8\), and both signs in the mirror formula: \(278\) exact cases.

There are \(1,2,2,2,2\) normalized solutions to the sign-product equation at these five lengths, respectively; at length one the two stated descriptions coincide. For the autocorrelation equation the normalized solution counts are \(1,1,2,2,2\); at lengths one and two, normalized reversal gives no new polynomial.

## Newton-polygon and recurrence checks

The script *verify_rudin_newton.py*, using exact integer arithmetic in python-flint \(0.9.0\), computes the polynomials from the defining recurrence through level \(12\), of maximum degree \(4095\). It verifies the two-step recurrence (N9), the two equivalent projection identities, the full shifted lower Newton hulls of \(P_k\) and \(S_k\), the odd residual hulls, and simplicity of the removed linear roots. All root slopes are rational numbers computed exactly.

The set of common positive shifted root valuations is empty at even levels and is exactly \(\{1\}\) at odd levels. These tests agree with the uniform symbolic comparisons in (C17)–(C20).

The auxiliary full hull of \(S_k\), checked by this script, includes horizontal sides. The proof of reciprocal exclusion uses only its slopes with root valuation strictly between zero and one; it does not need a formula for its horizontal part.

## Logical order of the proof

| Result | Inputs | Global irreducibility assumed? |
| --- | --- | --- |
| Sign-product rigidity, Lemma R3 | Binary coefficient recurrence and four coefficient equations | No |
| Integral autocorrelation rigidity, Theorem R1 | Reduction modulo \(2\), reduction modulo \(4\), coefficient norm, Lemma R3 | No |
| Single nonreciprocal factor, Corollary R2 | Unique factorization over \(\mathbb Z\) and Theorem R1 | No |
| Complete local polygons, Theorem N | Defining recurrence and weighted Gauss valuations | No |
| General comparison, Lemma C1 | An integral divided-difference identity and a strict valuation gain | No |
| Reciprocal gcd, (C21) | Theorem N, Lemma C1, and the projection identity | No |
| Complete factorization, Theorem M | Corollary R2 and (C21) | No |

The written proofs were reviewed independently within the research process. The review recomputed all four local coefficient equations, checked the truncated endpoint, distinguished ordinary reversal from reversal in a fixed degree, and checked the strict positive gain at \(t=1/2\). These checks are evidence about the supplied argument, not a claim of external peer review or machine formalization.

The Markdown, LaTeX, and web editions are generated from the same complete source sections. The renderer checks equality of every mathematical expression in its original order and records the source hashes.

# References and source audit {#rudin-shapiro-references}

**[BC70]** John Brillhart and Leonard Carlitz, *Note on the Shapiro polynomials*, Proceedings of the American Mathematical Society **25** (1970), no. 1, 114–118. DOI: [10.1090/S0002-9939-1970-0260955-6](https://doi.org/10.1090/S0002-9939-1970-0260955-6). [Scanned article](https://oeis.org/A001782/a001782.pdf).

The article supplies the classical reciprocal identity and binary coefficient framework. The available primary excerpt and the identities reproduced in the appendix of [BLM76] were checked. Complete direct access to the 1970 text was not available in this audit. Every identity needed here is also verified directly from the recurrence.

**[B73]** John Brillhart, *On the Rudin–Shapiro polynomials*, Duke Mathematical Journal **40** (1973), no. 2, 335–353. DOI: [10.1215/S0012-7094-73-04028-3](https://doi.org/10.1215/S0012-7094-73-04028-3).

This is historical background for the recurrence and structural properties. No inaccessible theorem in this paper is used as a proof input here.

**[BLM76]** John Brillhart, John S. Lomont, and Patrick Morton, *Cyclotomic properties of the Rudin–Shapiro polynomials*, Journal für die reine und angewandte Mathematik **288** (1976), 37–65. DOI: [10.1515/crll.1976.288.37](https://doi.org/10.1515/crll.1976.288.37). [Digitized volume](https://gdz.sub.uni-goettingen.de/id/PPN243919689_0288).

The original article was checked from the digitized volume, including Theorem 4.2 and Corollary 4.3, which exclude other roots of unity. Its gcd consequences concerning \(P_k,Q_k\) and \(P_k(X),P_k(-X)\) are different from the reciprocal gcd determined here. The present proof does not assume a rational factorization theorem from this reference.

**[ACDES19]** Jean-Paul Allouche, Stephen Choi, Alain Denise, Tamás Erdélyi, and Bahman Saffari, *Bounds on autocorrelation coefficients of Rudin–Shapiro polynomials*, Analysis Mathematica **45** (2019), no. 4, 705–726. DOI: [10.1007/s10476-019-0003-4](https://doi.org/10.1007/s10476-019-0003-4). [Author-hosted article](https://www.sfu.ca/~schoia/paper/rudin1.pdf).

This source provides analytic context for finite autocorrelation. The recurrence and autocorrelation definition were checked in the primary text. Its quantitative estimates are not invoked in the proof of Theorem M.

**[Atlas-N]** Khai-Hoan Nguyen-Dang, *The complete local factor degrees at two*, in the Rudin–Shapiro section of the Polynomial Arithmetic Atlas, edition preceding the present completion. [Earlier proof chapter](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/euler.html#proof-euler--rudin-shapiro-polynomials).

The complete local-polygon proof is reproduced and checked in Theorem N above, so the present manuscript has no dependency on an evolving web proof.

**[E20]** Tamás Erdélyi, *On the oscillation of the modulus of the Rudin–Shapiro polynomials on the unit circle*, Mathematika **66** (2020), no. 1, 144–160. DOI: [10.1112/mtk.12004](https://doi.org/10.1112/mtk.12004). [Author version](https://people.tamu.edu/~terdelyi/papers-online/RS17_rev.pdf).

Problem 2.13 asks for the exact unit-circle zero sets now determined by Corollary F1. The problem statement was checked in the author version. Its nearby questions about zeros inside the unit disk are distinct and are not settled by the present result.

**[BF04]** Peter B. Borwein and Ronald A. Ferguson, *A complete description of Golay pairs for lengths up to 100*, Mathematics of Computation **73** (2004), no. 246, 967–985. DOI: [10.1090/S0025-5718-03-01576-X](https://doi.org/10.1090/S0025-5718-03-01576-X). [Institutional copy](https://www.norbertwiener.umd.edu/crowds/documents/borwein_ferguson.pdf).

Proposition 2.1 gives the classical modulo-four reflection constraint, credited there to Golay. The finite classification is not used as an input to the unbounded proof.

**[SS03]** Bahman Saffari and Harold S. Shapiro, *Complementary pairs of multilinear polynomials*, informal research report (2003), 17 pages. [KTH-hosted report](https://www.math.kth.se/math/forskningsrapporter/saffari.shapiro).

The report supplies multivariate irreducibility and uniqueness statements. Its Theorem 1.5 announces a stronger univariate folding classification; page 11 expressly defers its proof. That announcement is relevant historical context, not a proved premise of the present argument.

**[XW23]** Erzhong Xue and Zilong Wang, *The q-ary Golay arrays of size \(2\times2\times\cdots\times2\) are standard*, Designs, Codes and Cryptography **91** (2023), 2769–2778. DOI: [10.1007/s10623-023-01230-8](https://doi.org/10.1007/s10623-023-01230-8). [Primary preprint](https://arxiv.org/abs/2207.04374).

The published abstract explicitly distinguishes the open binary-sequence standardness question from the array classification proved in the paper. This prevents the 2003 announcement from being used here as an established proof of the global sequence statement.

The search and source audit distinguish classical structural identities, earlier atlas calculations, and the additional proofs given here. No assertion of priority is based on the absence of a search result.
