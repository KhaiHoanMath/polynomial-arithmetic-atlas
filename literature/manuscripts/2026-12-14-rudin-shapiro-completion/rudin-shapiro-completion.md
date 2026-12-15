# Main theorem and proof strategy {#rudin-shapiro-theorem}

## Abstract

We determine the factorization over \(\mathbb Q\) of every polynomial in the two classical Rudin–Shapiro sequences. At even levels the polynomials are irreducible. At odd levels each has its familiar linear factor and one irreducible complementary factor. The proof combines an integral autocorrelation rigidity theorem with a comparison of two explicitly determined \(2\)-adic Newton polygons. The rigidity argument is uniform: four coefficient equations and an elementary property of the binary coefficient sequence exclude every nontrivial change of signs. A divided-difference estimate then separates the root valuations of the polynomial from those of its reciprocal projection. Every argument needed for the complete result is included below. Exact finite checks accompany the proof as reproducible verification of the identities, not as a substitute for the infinite argument.

The reciprocal-gcd theorem also answers the unit-circle zero question posed as Problem 2.13 by Erdélyi [E20]: there are no unit-circle zeros at even levels, and exactly the forced simple zero at odd levels. A binary support argument using Hasse derivatives then gives complete factorization under every monomial substitution \(X\mapsto X^r\), for all \(r\ge1\). More generally, every nonreciprocal irreducible factor of any Littlewood polynomial of length a power of two remains irreducible under all such substitutions. This extends the support-descent approach of Filaseta's theorem for Newman polynomials [F99] to this class of signed-coefficient polynomials. The same method extends to coefficients in the group of \(p^s\)-th roots of unity, over \(\mathbb Q(\zeta_{p^s})\), at every length \(p^k\); both preservation of non-Hermitian-reciprocal irreducibility and preservation of Hermitian reciprocity hold under all input powers. A further trace argument proves that every nonreciprocal rational factor in the dyadic Littlewood class remains irreducible over every totally real number field after every input power. In particular the Rudin–Shapiro residuals are irreducible over the field of all totally real algebraic numbers; Corollary W5 also factors their forced cyclotomic parts completely over that field.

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

Moreover, for every \(k\ge2\) and every integer \(r\ge1\), both \(F_k(X^r)\) and \(G_k(X^r)\) are irreducible over \(\mathbb Q\). The complete factorizations of \(P_k(X^r)\) and \(Q_k(X^r)\) consist of these residuals together with the explicit cyclotomic factorizations of \((X^r+1)^{\epsilon_k}\) and \((X^r-1)^{\epsilon_k}\), respectively. All factors occur with multiplicity one. The complete rational formulas, including \(k=0,1\), are given in Theorem D3. The residual irreducibility remains true over \(\mathbb Q^{\mathrm{tr}}\), the field of all totally real algebraic numbers, by Theorem W4. Corollary W5 gives the complete factorization over that field as well.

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
The same formula holds over \(\mathbb Q\). Every reciprocal factor must divide this gcd, so the two statements together give the base factorization in Theorem M. The input-power assertion follows from the general factor theorem D2 and is stated explicitly in Theorem D3.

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

The all-level local polygons were already established in the atlas. Their complete proof is reproduced here to make the argument self-contained. The uniform sign-product rigidity argument and the reciprocal projection comparison supply the two additional steps for the base family. Neither invokes the desired irreducibility statement or a lower-level irreducibility hypothesis. For input powers, the binary support lemma, integer autocorrelation descent, and an exact count of reciprocal-factor choices prove the stronger theorem for all dyadic-length Littlewood polynomials. Its probabilistic corollary combines this deterministic result with [BSHKP25]; no new all-degree random-polynomial irreducibility theorem is asserted.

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

# Every monomial input power {#rudin-shapiro-dyadic}

The complete factorization persists under every substitution \(X\mapsto X^r\), with \(r\ge1\). The proof comes from a general theorem about Littlewood polynomials whose length is a power of two. Every nonreciprocal irreducible factor of such a polynomial remains irreducible under every monomial substitution. No finite computation enters the proof.

There is a classical precedent for this argument. Filaseta [F99, Theorem 3] proved that every irreducible nonreciprocal Newman polynomial remains irreducible under all monomial substitutions. His proof uses integer autocorrelation mates, their coefficient norms, and positivity to descend their supports. The binary argument below supplies support descent for dyadic-length Littlewood polynomials, whose coefficients may have either sign.

For a polynomial \(A\) with nonzero constant coefficient, write
\[
A^*(X)=X^{\deg A}A(X^{-1}).
\]
For a monic integral polynomial with constant coefficient \(\pm1\), write
\[
\tau(A)=A^*/A(0).
\]
Thus \(\tau\) is a multiplicative involution preserving monicity. An irreducible polynomial is called reciprocal precisely when its monic associate satisfies \(\tau(A)=A\). A nonconstant polynomial \(A\in\mathbb Q[X]\) is **strongly irreducible** if \(A(X^r)\) is irreducible over \(\mathbb Q\) for every integer \(r\ge1\).

## Autocorrelation under every input power {#rudin-shapiro-input-powers}

**Binary support lemma.** Let \(N=2^k\ge2\), \(D=N-1\), and \(r\ge1\). Suppose that a polynomial \(g\in\mathbb F_2[X]\), with nonzero constant coefficient, satisfies
\[
gg^*=(X^r+1)^{2D},\qquad \operatorname{wt}(g)\le N,
\tag{D1}
\]
where weight denotes the number of nonzero coefficients. Then
\[
g=(X^r+1)^D=1+X^r+\cdots+X^{rD}.
\tag{D2}
\]

### Proof of the binary support lemma

Assume first that \(r\) is odd. The multiplicity of \(1\) in \(gg^*\) is \(2D\), since \(X^r+1\) has a simple root at \(1\). Reversal preserves this multiplicity, so the multiplicity of \(1\) in \(g\) is exactly \(D\). Consequently the remainder of \(g\) modulo
\[
X^N+1=(X+1)^N
\]
is exactly
\[
(X+1)^{N-1}=1+X+\cdots+X^{N-1}.
\tag{D3}
\]
Reduction modulo \(X^N+1\) cannot increase weight. The remainder has weight \(N\), whereas \(g\) has weight at most \(N\). Hence \(g\) has exactly \(N\) monomials, and their exponents \(n_0,\ldots,n_{N-1}\) form a complete residue system modulo \(N\).

Every nonzero root of \(g\) has multiplicity at most \(D\). To see this, suppose that \(\zeta\ne0\) had multiplicity at least \(N\). The first \(N\) Hasse derivatives would give
\[
\sum_{j=0}^{N-1}\binom{n_j}{i}\zeta^{n_j-i}=0
\qquad(0\le i<N).
\tag{D4}
\]
Multiplication of row \(i\) by \(\zeta^i\) changes the coefficient matrix to
\[
\left(\binom{n_j}{i}\right)_{0\le i,j<N}
\operatorname{diag}(\zeta^{n_0},\ldots,\zeta^{n_{N-1}}).
\]
In characteristic two, the coefficients \(\binom{n_j}{i}\), for \(i<N\), depend only on \(n_j\bmod N\). This follows directly from
\((1+T)^N=1+T^N\), or from Lucas's theorem. After permuting columns, the first matrix is the Pascal matrix \((\binom ji)_{0\le i,j<N}\), which is upper triangular with diagonal entries one. Both matrices are invertible. Thus (D4) would assert that an invertible matrix annihilates the nonzero all-one column vector, a contradiction.

For every root \(\zeta\) of \(X^r+1\), equation (D1) now says that the multiplicities of \(\zeta\) in \(g\) and \(g^*\) add to \(2D\). Both are at most \(D\), the second because it equals the multiplicity of \(\zeta^{-1}\) in \(g\). Both are therefore \(D\). There are no other roots, by (D1). This proves (D2) for odd \(r\).

For general \(r\), write \(r=2^a m\), with \(m\) odd, and put \(b=2^a\). The multiplicity of \(1\) in \(g\) is \(bD\). Its remainder modulo
\[
X^{bN}+1=(X+1)^{bN}
\]
is consequently of the form
\[
\bigl(1+X^b+\cdots+X^{bD}\bigr)B(X),
\qquad 0\ne B\in\mathbb F_2[X],\quad \deg B<b.
\tag{D5}
\]
The displayed blocks have disjoint supports, so this remainder has weight \(N\operatorname{wt}(B)\). Therefore \(B\) is a monomial and both \(g\) and its remainder have weight exactly \(N\). Equality of weights shows that reduction caused no collisions or cancellations. In particular the constant monomial of \(g\) survives as a constant monomial in the remainder. Hence \(B=1\).

It follows further that every exponent in the support of \(g\) is congruent modulo \(bN\) to a multiple of \(b\), and hence is itself divisible by \(b\). Write \(g(X)=h(X^b)\). Substitution in (D1), and injectivity of the substitution homomorphism, give
\[
hh^*=(X^m+1)^{2D},\qquad \operatorname{wt}(h)=N.
\]
The odd case applies to \(h\), proving (D2) in full. \(\square\)

**Theorem D1 (integer autocorrelation descent).**

Let
\[
f(X)=\sum_{j=0}^{N-1}\varepsilon_jX^j,\qquad
\varepsilon_j\in\{-1,1\},\quad N=2^k,\quad k\ge0,
\]
and let \(r\ge1\). Every \(G\in\mathbb Z[X]\) satisfying
\[
GG^*=f(X^r)f^*(X^r)
\tag{D6}
\]
has the form
\[
G(X)=H(X^r),\qquad HH^*=ff^*.
\tag{D7}
\]
Moreover \(H\) is itself a Littlewood polynomial of length \(N\).

**Proof.** The case \(N=1\) is immediate. Suppose \(N\ge2\), and put \(D=N-1\). The constant term in (D6) gives \(G(0)\operatorname{lc}(G)=\pm1\), so both coefficients are \(\pm1\). Degree comparison gives \(\deg G=rD\). The central coefficient in (D6) gives
\[
\sum_i G_i^2=N.
\tag{D8}
\]
Reduction modulo two therefore gives a polynomial \(g\) of weight at most \(N\), with constant and leading coefficient one, and
\[
gg^*=
\bigl(1+X^r+\cdots+X^{rD}\bigr)^2
=(X^r+1)^{2D}.
\]
The binary lemma forces exactly the \(N\) coefficients at exponents \(0,r,\ldots,rD\) to be odd. By (D8), each is \(\pm1\), and all other coefficients vanish. This gives (D7); cancelling the injective substitution proves \(HH^*=ff^*\).

Conversely, every base mate \(H\) gives a mate \(H(X^r)\). Thus substitution is a bijection between integer autocorrelation mates, and also between monic integer autocorrelation mates. \(\square\)

## Strong irreducibility of individual factors {#rudin-shapiro-strong-factors}

Let \(f\in\mathbb Z[X]\) be monic with constant coefficient \(\pm1\). Factor it over \(\mathbb Q\) into monic integral irreducibles; all their constant coefficients are \(\pm1\). For every two-element orbit \(\mathcal O=\{A,\tau(A)\}\) represented among these factors, let
\[
e_{\mathcal O}=v_A(f)+v_{\tau(A)}(f)>0.
\]
Then the number of monic integral polynomials \(H\) satisfying \(HH^*=ff^*\) is
\[
M(f)=\prod_{\mathcal O}(e_{\mathcal O}+1).
\tag{D9}
\]
One-element reciprocal orbits make no contribution to this product.

For a two-element orbit, the multiplicities in \(H\) may be \(j,e_{\mathcal O}-j\), for any \(0\le j\le e_{\mathcal O}\). For a one-element orbit, the multiplicity in \(H\) is forced to equal that in \(f\). These choices exhaust unique factorization. The constants cause no sign restriction: \(A(0)=\tau(A)(0)\in\{\pm1\}\), so every choice has the same constant term as \(f\). Thus each solution of \(H\tau(H)=f\tau(f)\) also satisfies the original identity \(HH^*=ff^*\). This proves (D9).

**Theorem D2 (strong factors of dyadic-length Littlewood polynomials).** Let \(f\) be a Littlewood polynomial of length \(2^k\), with \(k\ge0\). Then:

1. Every nonreciprocal irreducible factor \(A\) of \(f\) is strongly irreducible: \(A(X^r)\) is irreducible over \(\mathbb Q\) for every integer \(r\ge1\).
2. If \(C\) is a reciprocal irreducible factor of \(f\), then every irreducible factor of \(C(X^r)\) is reciprocal, for every integer \(r\ge1\).

**Proof.** Multiply \(f\) by \(-1\) if necessary to make it monic. This has no effect on its autocorrelation or factors. Fix \(r\). Distinct irreducible base factors remain coprime after substitution: a common zero \(\beta\) would make \(\beta^r\) a common zero of the two base factors. Each substituted irreducible base factor is square-free, because the original factor is separable and none of its roots is zero.

For a nonreciprocal orbit \(\mathcal O=\{A,\tau(A)\}\), factor
\[
A(X^r)=B_1\cdots B_t.
\]
No \(B_i\) is reciprocal, and no two \(B_i\) are reciprocal to one another. Otherwise one would obtain a common factor of \(A(X^r)\) and \(\tau(A)(X^r)\), contradicting their coprimality. Thus this base orbit gives exactly \(t\) distinct two-element reciprocal orbits after substitution, each of total multiplicity \(e_{\mathcal O}\). Its contribution to (D9) becomes \((e_{\mathcal O}+1)^t\).

For a reciprocal base factor \(C\), its substituted factors form reciprocal orbits. Each new two-element orbit contributes \(2v_C(f)+1>1\) to (D9); each one-element orbit contributes one. None overlaps a factor arising from another base irreducible.

Autocorrelation descent gives
\[
M(f(X^r))=M(f).
\]
The count on the left is the count on the right multiplied by
\[
\prod_{\mathcal O}(e_{\mathcal O}+1)^{t_{\mathcal O}-1}
\prod_{C}\bigl(2v_C(f)+1\bigr)^{u_C},
\tag{D10}
\]
where \(u_C\) is the number of new two-element orbits arising from \(C(X^r)\). Every factor in (D10) is a positive integer, and each base is greater than one. Equality forces all \(t_{\mathcal O}=1\) and all \(u_C=0\). These are precisely the two conclusions. \(\square\)

## Complete Rudin–Shapiro factorizations {#rudin-shapiro-full-dilations}

Retain the recurrences
\[
P_0=Q_0=1,\qquad
P_{k+1}=P_k+X^{2^k}Q_k,\qquad
Q_{k+1}=P_k-X^{2^k}Q_k.
\]
Put \(\epsilon_k=0\) for even \(k\) and \(\epsilon_k=1\) for odd \(k\), and retain
\[
F_k=\frac{P_k}{(X+1)^{\epsilon_k}},\qquad
G_k=\frac{Q_k}{(X-1)^{\epsilon_k}}.
\tag{D11}
\]
The preceding base factorization proof shows that, for \(k\ge2\), both residuals are nonreciprocal irreducible factors of Littlewood polynomials of length \(2^k\). Theorem D2 applies to each of them.

For \(r\ge1\), define the explicit cyclotomic products
\[
C_r^+(X)=\prod_{\substack{d\mid2r\\d\nmid r}}\Phi_d(X)=X^r+1,
\qquad
C_r^-(X)=\prod_{d\mid r}\Phi_d(X)=X^r-1.
\tag{D12}
\]

**Theorem D3 (complete factorization for every level and input power).** For every pair of integers \(k\ge2\) and \(r\ge1\), the polynomials \(F_k(X^r)\) and \(G_k(X^r)\) are irreducible over \(\mathbb Q\). The complete factorizations, up to signs of irreducible factors, are
\[
P_k(X^r)=\bigl(C_r^+(X)\bigr)^{\epsilon_k}F_k(X^r),
\qquad
Q_k(X^r)=\bigl(C_r^-(X)\bigr)^{\epsilon_k}G_k(X^r).
\tag{D13}
\]
Every cyclotomic factor present in (D13) and every residual factor occurs with multiplicity one. At the remaining levels,
\[
P_1(X^r)=C_r^+(X),\qquad Q_1(X^r)=-C_r^-(X),
\qquad P_0(X^r)=Q_0(X^r)=1.
\tag{D14}
\]

**Proof.** Strong irreducibility follows from Theorem D2 and the base factorization. The identities follow from (D11)–(D12). The roots of \(X^r\pm1\) are simple in characteristic zero. When \(k\) is odd, the first residual takes the nonzero value \(F_k(-1)\) at every root of \(X^r+1\); the second takes the nonzero value \(G_k(1)\) at every root of \(X^r-1\). These base values are nonzero because the forced base linear factors are simple. Thus the cyclotomic and residual factors are disjoint. The residuals remain nonreciprocal under substitution, so an irreducible residual cannot itself be cyclotomic. The formulas at \(k=0,1\) follow directly from the recurrence. \(\square\)

For \(r=2^j\), (D12) specializes to
\[
C_{2^j}^+=\Phi_{2^{j+1}},\qquad
C_{2^j}^-=\prod_{i=0}^{j}\Phi_{2^i},
\tag{D15}
\]
recovering every dyadic tower, with \(\Phi_{2^0}=\Phi_1=X-1\). Theorem D3 includes every odd exponent and every product of odd and even exponents.

The reciprocal gcds have equally explicit forms for all \(r\):
\[
\gcd(P_k(X^r),P_k^*(X^r))=(X^r+1)^{\epsilon_k},
\qquad
\gcd(Q_k(X^r),Q_k^*(X^r))=(X^r-1)^{\epsilon_k}.
\tag{D16}
\]
Here gcds are monic. Reversal commutes with substitution, and a Bézout identity for the coprime base quotients remains a Bézout identity after substitution. Thus (D16) follows directly from the base reciprocal gcds, without a separate cyclotomic-root argument.

## A probabilistic corollary {#rudin-shapiro-littlewood-probability}

For \(k\ge2\), an irreducible Littlewood polynomial of degree \(2^k-1\) is necessarily nonreciprocal: a reciprocal polynomial of odd degree has a root at \(1\) or \(-1\). By Theorem D2, irreducibility and strong irreducibility are therefore equivalent in this class.

Bary-Soroker, Hokken, Kozma, and Poonen [BSHKP25, Theorem 1.2] prove that for \(n=2^k-1\), a uniformly sampled Littlewood polynomial is irreducible with probability at least \(1-n^{-c}\), for an absolute constant \(c>0\). Combining their theorem with the equivalence just proved gives
\[
\mathbb P\!\left(f(X^r)\text{ is irreducible over }\mathbb Q
                \text{ for every integer }r\ge1\right)
\ge1-(2^k-1)^{-c}.
\tag{D17}
\]
The quantifier over \(r\) is simultaneous. This is a consequence of the cited random-polynomial theorem and the deterministic factor theorem above, in the stated dyadic sequence of degrees.

## Why the length hypothesis matters {#littlewood-length-boundary}

The hypothesis that the length is a power of two cannot be deleted from Theorem D2. Set
\[
A=X^3-2X^2+X-1,\qquad B=X^3+X^2-1.
\]
Their product is the length-seven Littlewood polynomial
\[
F=AB=X^6-X^5-X^4-X^3+X^2-X+1.
\tag{D18}
\]
The rational-root test proves that \(A\) is irreducible, and its coefficients show that it is nonreciprocal. Nevertheless
\[
A(X^2)=(X^3-X-1)(X^3-X+1).
\tag{D19}
\]
Thus an individual nonreciprocal irreducible factor of a Littlewood polynomial of unrestricted length need not be strongly irreducible.

There is also an exact failure of autocorrelation descent. Put \(U=X^3-X-1\) and \(V=X^3-X+1\). Reversing \(V\) in \(F(X^2)=UVB(X^2)\) gives
\[
G=UV^*B(X^2)=1+X-X^2-X^3-X^6-X^{11}+X^{12}.
\tag{D20}
\]
Then \(GG^*=F(X^2)F^*(X^2)\) and \(\sum_iG_i^2=7\), but \(G\notin\mathbb Z[X^2]\). All these identities follow by multiplication. This example concerns a factor of a reducible Littlewood polynomial; it does not disprove strong irreducibility of every irreducible whole Littlewood polynomial of arbitrary length.

# Prime-power phase alphabets {#prime-power-phase-alphabets}

The support argument extends to a prime-power alphabet over its cyclotomic field. The length and alphabet use the same prime, but their exponents are independent. The resulting theorem concerns every non-Hermitian-reciprocal irreducible factor; it does not assert that every polynomial in the alphabet is irreducible.

## A weight theorem in prime characteristic {#prime-characteristic-weight}

For a polynomial with nonzero constant term, continue to write \(g^*(X)=X^{\deg g}g(X^{-1})\). Weight means the number of nonzero coefficients.

**Lemma W1.** Let \(E\) be any field of characteristic \(p>0\), let \(N=p^k\), \(D=N-1\), and let \(r\ge1\). Suppose
\[
g\in E[X],\qquad \deg g=rD,\qquad g(0)\ne0,\qquad
gg^*=(X^r-1)^{2D},\qquad \operatorname{wt}(g)\le N.
\tag{W1}
\]
Then
\[
g=c\sum_{j=0}^{D}X^{rj}=c(X^r-1)^D,
\qquad c^2=1.
\tag{W2}
\]

**Proof.** If \(N=1\), the assertion is immediate. Otherwise write \(r=qm\), where \(q=p^a\) and \(p\nmid m\). Reversal preserves the multiplicity of the root \(1\); (W1) therefore gives that multiplicity as exactly \(qD\) in \(g\). Since \(qN\) is a power of \(p\), the nonzero remainder \(R\) of \(g\) modulo \(X^{qN}-1=(X-1)^{qN}\) has the form
\[
R=(X-1)^{qD}B
 =\left(\sum_{j=0}^{D}X^{qj}\right)B,
\qquad 0\ne B\in E[X],\quad \deg B<q.
\tag{W3}
\]
The identity for the geometric sum follows from
\((X-1)^{N-1}=(X^N-1)/(X-1)\) in characteristic \(p\).
The translates of \(B\) in (W3) have disjoint supports, so
\[
N\operatorname{wt}(B)=\operatorname{wt}(R)
\le\operatorname{wt}(g)\le N.
\]
It follows that \(B=cX^b\), with \(0\le b<q\), and that both weights equal \(N\). Equality of the weights before and after reduction means there was exactly one original term in every occupied residue class modulo \(qN\). As the constant term of \(g\) is nonzero, this gives \(b=0\). Thus every exponent of \(g\) is divisible by \(q\), and
\[
g(X)=w(X^q),\qquad
ww^*=(X^m-1)^{2D}.
\tag{W4}
\]
The \(N\) exponents in the support of \(w\) occupy each residue class modulo \(N\) exactly once.

Every nonzero root of \(w\) has multiplicity at most \(D\). Indeed, label its support exponents \(n_j\) so that \(n_j\equiv j\pmod N\), and its nonzero coefficients \(a_j\). A root \(z\ne0\) of multiplicity at least \(N\) would satisfy
\[
\sum_{j=0}^{N-1}\binom{n_j}{i}a_jz^{n_j-i}=0
\qquad (0\le i<N).
\tag{W5}
\]
These are the first \(N\) Hasse derivative equations. The coefficient of \(T^i\), for \(i<N\), in \((1+T)^{n_j}\) depends only on \(n_j\bmod N\), since \((1+T)^N=1+T^N\). Hence \(\binom{n_j}{i}=\binom ji\) in \(E\). Multiplying row \(i\) of (W5) by \(z^i\) gives the invertible upper triangular Pascal matrix applied to the nonzero vector \((a_jz^{n_j})_j\), a contradiction.

Since \(X^m-1\) is separable, (W4) says that the multiplicities at each pair \(z,z^{-1}\) add to \(2D\). Each is at most \(D\), so both equal \(D\). All roots are among these roots of unity, by (W4). Consequently \(w=c(X^m-1)^D\). Its reciprocal equals itself up to the same scalar: for odd \(p\), \(D\) is even; for \(p=2\), signs coincide. Comparison in (W4) gives \(c^2=1\), proving (W2). \(\square\)

The Hasse derivative interpretation of repeated-root multiplicities is classical; see [CMSS91, Section II]. Here the precise support conclusion also uses the reciprocal-product identity and the equality case of the weight bound. Mere divisibility by a power of \(X^r-1\) is insufficient.

## Integral Hermitian autocorrelation descent {#cyclotomic-phase-descent}

Let \(s\ge1\), put \(K=\mathbb Q(\zeta_{p^s})\), and write \(\mathcal O_K=\mathbb Z[\zeta_{p^s}]\). For a polynomial with nonzero endpoints define
\[
H^\dagger(X)=X^{\deg H}\overline{H(X^{-1})},
\]
where the bar denotes complex conjugation. Let \(\mu_{p^s}\) be the group of \(p^s\)-th roots of unity in \(K\).

**Theorem W2 (descent over a cyclotomic field).** Let \(N=p^k\), with \(k\ge0\), and
\[
F(X)=\sum_{j=0}^{N-1}\epsilon_jX^j,
\qquad \epsilon_j\in\mu_{p^s}.
\]
For every \(r\ge1\), each \(G\in\mathcal O_K[X]\) satisfying
\[
GG^\dagger=F(X^r)F^\dagger(X^r)
\tag{W6}
\]
has the form \(G(X)=H(X^r)\), where
\(HH^\dagger=FF^\dagger\). Every coefficient of \(H\) is a root of unity. Thus substitution induces a bijection of the integral Hermitian autocorrelation mates at the two lengths.

**Proof.** The constant coefficient of (W6) is a root of unity. The constant and leading coefficients of \(G\) are therefore units in \(\mathcal O_K\); in particular \(\deg G=r(N-1)\). Its central coefficient gives
\[
\sum_i g_i\overline{g_i}=N.
\tag{W7}
\]
For any nonzero \(a\in\mathcal O_K\), put \(d=[K:\mathbb Q]\). Every embedding of this abelian extension commutes with complex conjugation. The arithmetic-geometric mean inequality gives
\[
\frac{1}{d}\operatorname{Tr}_{K/\mathbb Q}(a\bar a)
 =\frac{1}{d}\sum_{\sigma:K\hookrightarrow\mathbb C}|\sigma(a)|^2
 \ge |N_{K/\mathbb Q}(a)|^{2/d}\ge1.
\tag{W8}
\]
Taking the trace of (W7) proves that \(G\) has at most \(N\) nonzero coefficients.

The prime ideal \(\mathfrak p=(1-\zeta_{p^s})\) has residue field \(\mathbb F_p\). All coefficients of \(F\) reduce to one. Conjugation induces the identity on this residue field. Since the endpoints of \(G\) are units, reduction preserves both degree and nonzero constant term. Its reduction \(g\) therefore satisfies (W1). Lemma W1 shows that it has exactly the \(N\) nonzero coefficients at positions \(0,r,\ldots,r(N-1)\). These already exhaust the bound on the number of nonzero coefficients of \(G\). Thus \(G=H(X^r)\); injectivity of substitution proves the required identity for \(H\).

There are exactly \(N\) terms in (W7), so equality holds in (W8) for each coefficient. Every conjugate of each coefficient has modulus one. Such an algebraic integer is a root of unity: the monic polynomials whose roots are the conjugates of its successive powers have integral coefficients, bounded degree, and bounded coefficients. Only finitely many such polynomials exist, so the powers belong to a finite set of roots and two powers coincide. This also supplies a direct proof of the needed form of Kronecker's theorem.

Conversely, a mate \(H\) gives the mate \(H(X^r)\), and substitution is injective. This proves the bijection. \(\square\)

For odd \(p\), the roots of unity in \(K\) are \(\mu_{2p^s}\). The common reduction \(c\), with \(c^2=1\), implies that all coefficients of a mate lie in the same coset \(\mu_{p^s}\) or \(-\mu_{p^s}\). For \(p=2\), all roots of unity in \(K\) already lie in \(\mu_{2^s}\). In particular the theorem applies to the Gaussian alphabet \(\{1,-1,i,-i\}\), at every power-of-two length. The prime-power cyclotomic ring and residue-field facts used here are standard; see [M20, the cyclotomic extensions chapter].

## Strong factors over the coefficient field {#cyclotomic-phase-strong-factors}

An irreducible \(A\in K[X]\) is **Hermitian reciprocal** if \(A^\dagger\) is a nonzero scalar multiple of \(A\).

**Theorem W3.** For every \(F\) in Theorem W2, each non-Hermitian-reciprocal irreducible factor \(A\) of \(F\) has \(A(X^r)\) irreducible over \(K\) for every integer \(r\ge1\). If an irreducible factor \(C\) of \(F\) is Hermitian reciprocal, then every irreducible factor of \(C(X^r)\) is Hermitian reciprocal, for every \(r\ge1\).

**Proof.** Normalize \(F\) to be monic by multiplying by a root of unity, and take \(A\) monic. All monic factors belong to \(\mathcal O_K[X]\): their coefficients are integral over \(\mathcal O_K\) and lie in \(K\), and \(\mathcal O_K\) is integrally closed. Their constant terms are units, since their product is the unit constant term of \(F\).

Suppose \(A(X^r)=UV\) is a proper factorization with \(U,V\) monic. These factors, and \(F(X^r)/V\), are integral. Reversing \(V\) gives
\[
G=\frac{F(X^r)}{V}\,V^\dagger,
\qquad GG^\dagger=F(X^r)F^\dagger(X^r).
\]
By Theorem W2, \(G=H(X^r)\), so
\[
\frac{V^\dagger}{V}=\frac{H(X^r)}{F(X^r)}\in K(X^r).
\tag{W9}
\]
As \(A\) is irreducible and not Hermitian reciprocal, \(A\) and \(A^\dagger\) are coprime. A Bézout identity remains an identity after substitution. Since \(V\mid A(X^r)\) and \(V^\dagger\mid A^\dagger(X^r)\), the fraction on the left of (W9) is reduced.

Write \(H(T)/F(T)=b(T)/c(T)\) in lowest terms. The same Bézout argument shows that \(b(X^r)\) and \(c(X^r)\) remain coprime. Uniqueness of a reduced fraction in \(K(X)\) forces \(V\) to be a scalar multiple of \(c(X^r)\). The divisibility \(c(X^r)\mid A(X^r)\) descends to \(c\mid A\): divide \(A\) by \(c\) in \(K[T]\) and substitute; a nonzero remainder would still have degree less than \(c(X^r)\). But the proper factor \(V\) gives \(0<\deg c<\deg A\), contradicting irreducibility.

For the second assertion, suppose a monic non-Hermitian-reciprocal irreducible factor \(V\) divides \(C(X^r)\). Then \(V\) and \(V^\dagger\) are coprime. The same reversal and reduced-denominator argument gives \(V=u\,c(X^r)\), with \(u\in K^\times\) and \(c\mid C\). Irreducibility of \(C\) forces \(c\) to be proportional to \(C\), so \(V\) is proportional to \(C(X^r)\), which is Hermitian reciprocal. This contradiction proves the second assertion. \(\square\)

No unique factorization property of \(\mathcal O_K\) is assumed. Factorization and reduced fractions are used only in the polynomial ring over the field \(K\). These statements give a general preservation theorem; the base factorization of an arbitrary polynomial in the indicated alphabet remains a separate problem.

## Irreducibility over all totally real fields {#totally-real-strong-factors}

Let \(\mathbb Q^{\mathrm{tr}}\) denote the field of all totally real algebraic numbers inside a fixed algebraic closure of \(\mathbb Q\) in \(\mathbb C\). It consists of algebraic numbers all of whose rational conjugates are real. It is smaller than the field of all real algebraic numbers.

**Theorem W4.** Let \(f\in\mathbb Z[X]\) be a Littlewood polynomial of length \(2^k\). If \(A\in\mathbb Q[X]\) is a nonreciprocal irreducible factor of \(f\), then
\[
A(X^r)\text{ is irreducible over }\mathbb Q^{\mathrm{tr}}
\qquad\text{for every integer }r\ge1.
\tag{W10}
\]
Equivalently, it is irreducible over every totally real number field. In particular, its root field is linearly disjoint from every totally real number field over \(\mathbb Q\).

**Proof.** Fix a totally real number field \(L\) and use ordinary reversal. First we prove a stronger assertion about coefficients: every \(G\in\mathcal O_L[X]\) satisfying
\[
GG^*=f(X^r)f^*(X^r)
\tag{W11}
\]
is \(H(X^r)\) for a Littlewood polynomial \(H\in\mathbb Z[X]\).

The endpoints of \(G\) are units, and the central coefficient gives \(\sum_i g_i^2=2^k\). If \(d=[L:\mathbb Q]\), every nonzero \(a\in\mathcal O_L\) satisfies
\[
\frac{1}{d}\operatorname{Tr}_{L/\mathbb Q}(a^2)
=\frac{1}{d}\sum_{\sigma:L\hookrightarrow\mathbb R}\sigma(a)^2
\ge |N_{L/\mathbb Q}(a)|^{2/d}\ge1.
\tag{W12}
\]
Therefore \(G\) has at most \(2^k\) nonzero coefficients. Reduce at any prime of \(L\) above two. Its residue field may be larger than \(\mathbb F_2\), but Lemma W1 applies over every field of characteristic two. It forces precisely the support \(0,r,\ldots,r(2^k-1)\). All inequalities in (W12) must consequently be equalities for the surviving coefficients. Every real conjugate of each coefficient is then \(1\) or \(-1\); applying the identity embedding shows that the coefficient itself is \(1\) or \(-1\). Thus \(G=H(X^r)\) with \(H\in\mathbb Z[X]\), as asserted.

Normalize \(f\) and \(A\) to be monic, and suppose that a proper nonconstant monic factor \(V\in L[X]\) divides \(A(X^r)\). It is integral, and reversing it inside \(f(X^r)\) gives the mate
\[
G=\frac{f(X^r)}{V}V^*=H(X^r),\qquad H\in\mathbb Z[X].
\]
The rational polynomials \(A,A^*\) are coprime. Their Bézout identity persists after both scalar extension and substitution, so \(V,V^*\) are coprime in \(L[X]\). Write \(H(T)/f(T)=b(T)/c(T)\) in lowest terms over \(\mathbb Q\). The substituted fraction remains reduced even over \(L\). Comparing it with \(V^*/V\), uniqueness of reduced denominators gives
\[
V=u\,c(X^r),\qquad u\in L^\times,
\qquad c\in\mathbb Q[X].
\]
Polynomial division descends \(c(X^r)\mid A(X^r)\) to \(c\mid A\). Since \(V\) is proper and nonconstant, \(0<\deg c<\deg A\), contradicting the original irreducibility over \(\mathbb Q\). This proves irreducibility over every \(L\).

A factorization over \(\mathbb Q^{\mathrm{tr}}\) uses finitely many coefficients, which lie in one finite totally real field. Such a factorization is therefore impossible too. Finally, the unchanged degree of the minimal polynomial after any finite totally real scalar extension is precisely linear disjointness of its root field and that extension. This conclusion concerns the root field; it does not assert linear disjointness of the entire splitting field. \(\square\)

**Corollary W5 (complete Rudin–Shapiro factorization over the totally real field).** For every \(k\ge2\) and \(r\ge1\), both \(F_k(X^r)\) and \(G_k(X^r)\) are irreducible over \(\mathbb Q^{\mathrm{tr}}\). For even \(k\), these are the whole polynomials. For odd \(k\), their remaining factors over this field are exactly the linear and quadratic factors in
\[
\begin{aligned}
X^r+1
&=(X+1)^{\epsilon_r}
\prod_{j=0}^{\lfloor r/2\rfloor-1}
 \left(X^2-2\cos\frac{(2j+1)\pi}{r}\,X+1\right),\\
X^r-1
&=(X-1)(X+1)^{1-\epsilon_r}
\prod_{j=1}^{\lfloor(r-1)/2\rfloor}
 \left(X^2-2\cos\frac{2j\pi}{r}\,X+1\right),
\end{aligned}
\tag{W13}
\]
where \(\epsilon_r=r\bmod2\) and an empty product is one. At \(k=1\), these products alone give \(P_1(X^r)\) and \(-Q_1(X^r)\); at \(k=0\), both polynomials are units.

**Proof.** Apply Theorem W4 to the nonreciprocal irreducible residuals already established in Theorem M. The displayed products group each nonreal root of unity with its complex conjugate. Their coefficients are totally real, since they are sums of inverse roots of unity. Every displayed angle is strictly between zero and \(\pi\), so each quadratic has negative discriminant at the identity embedding and is irreducible over the real field \(\mathbb Q^{\mathrm{tr}}\). These factors are simple and disjoint from the residuals, as proved for the rational factorization. This gives the complete factorization in this larger coefficient field. \(\square\)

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

## Every input exponent

The script *verify_binary_rigidity.py* enumerates all reciprocal-factor allocations in 54 explicit cases: lengths 2, 4, 8; dyadic exponent parts 1, 2, 4; and odd parts 1, 3, 7, 15, 23, 31. It checks all 232,510 allocations, with none skipped. FLINT discovers the factors over the field with two elements; an independent bit-arithmetic implementation verifies their irreducibility, their product, and every reciprocal-product identity. The expected grid is the unique solution of weight at most the length. In 36 cases the report records heavier alternatives, exhibiting the need to use the coefficient norm in the proof.

An additional characteristic-zero diagnostic factors both residual compositions at levels 2 through 5 and exponents 1, 2, 3, 5, 7, 9, 11, 15, 21, 23, 31: 88 cases. The saved report is replayed exactly by *verify_all.py*. Neither these factorizations nor the finite binary enumeration is a premise of Theorems D1--D3.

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
| Autocorrelation descent, Theorem D1 | Binary weight, a complete exponent residue system, and an invertible Hasse matrix | No |
| Strong irreducibility, Theorem D2 | Theorem D1 and exact reciprocal-orbit counting | No; applies to individual factors |
| Every Rudin–Shapiro input power, Theorem D3 | Theorem M and Theorem D2 | Only the already proved Theorem M |
| Cyclotomic phase descent, Theorem W2 | Lemma W1, a trace bound, and reduction at the prime above the alphabet prime | No |
| Strong cyclotomic factors, Theorem W3 | Theorem W2, factor reversal, and uniqueness of reduced fractions | No; applies to individual factors |
| Totally real extensions, Theorem W4 | Lemma W1 over the residue field, trace equality forcing rational signs, and reduced-denominator descent | No; uses only base irreducibility over the rationals |
| Full factorization over the totally real field, Corollary W5 | Theorem M, Theorem W4, and conjugate pairing of roots of unity | Only the already proved Theorem M |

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

**[F99]** Michael Filaseta, *On the factorization of polynomials with small Euclidean norm*, in *Number Theory in Progress*, volume 1, de Gruyter, Berlin, 1999, 143–163. DOI: [10.1515/9783110285581.143](https://doi.org/10.1515/9783110285581.143). [Author manuscript](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf).

Theorem 3, on manuscript page 4, proves strong irreducibility for irreducible nonreciprocal Newman polynomials. Lemma 3 and the proof of Theorem 3, on manuscript pages 11–12 and 18–19, were checked directly. They use coefficient norm, evaluation at one, positivity, and descent of support for integer autocorrelation mates. This is a substantive predecessor of the monomial-substitution argument here. The binary support lemma supplies the different support argument needed for dyadic-length Littlewood polynomials. The present factor theorem also treats individual nonreciprocal factors and repeated base factors through an exact count of mates.

**[BSHKP25]** Lior Bary-Soroker, David Hokken, Gady Kozma, and Bjorn Poonen, *Irreducibility of Littlewood polynomials of special degrees*, International Mathematics Research Notices **2025** (2025), no. 21, article rnaf326. DOI: [10.1093/imrn/rnaf326](https://doi.org/10.1093/imrn/rnaf326). [Author manuscript, dated 26 December 2023](https://math.mit.edu/~poonen/papers/littlewood.pdf).

Theorem 1.2 includes the degrees \(2^k-1\), where the probability of irreducibility is at least \(1-(2^k-1)^{-c}\) for an absolute \(c>0\). The four-page author manuscript was read in full; its dyadic proof uses a translated \(2\)-adic Newton polygon together with a prior random-polynomial factor-degree estimate. This published theorem supplies the probabilistic input to (D17). It does not state the deterministic monomial-substitution theorem D2.

The search and source audit distinguish classical structural identities, earlier atlas calculations, and the additional proofs given here. No assertion of priority is based on the absence of a search result.


**[CMSS91]** Guy Castagnoli, James L. Massey, Philipp A. Schoeller, and Niklaus von Seemann, *On repeated-root cyclic codes*, IEEE Transactions on Information Theory **37** (1991), no. 2, 337–342. [Institutional copy](https://www.isiweb.ee.ethz.ch/papers/arch/gcasta-mass-inspec-1991-1.pdf).

Section II gives the Hasse derivative test for repeated factors and the associated parity-check matrix. These are classical tools behind Lemma W1. Its reciprocal-product equality and exact support conclusion are proved directly here. No claim of historical priority is inferred from the present literature search.

**[M20]** James S. Milne, *Algebraic Number Theory*, version 3.08, 19 July 2020. [Author's course notes](https://www.jmilne.org/math/CourseNotes/ANT.pdf).

Chapter 6 supplies the standard ring-of-integers and ramification facts for prime-power cyclotomic fields used in Theorem W2. Chapter 7 supplies the unramified and Eisenstein extension facts used in the separate arithmetic supplement. The support and strong-factor arguments are given in full in this manuscript.
