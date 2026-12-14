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
