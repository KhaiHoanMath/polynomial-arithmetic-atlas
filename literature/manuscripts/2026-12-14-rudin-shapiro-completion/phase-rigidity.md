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
