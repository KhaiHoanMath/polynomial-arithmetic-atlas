# The Iliev–Xu conjecture for bivariate Hahn polynomials

## Factorization for every admissible triple {#iliev-xu-hahn-irreducibility-theorem}

For a complex number \(a\) and a nonnegative integer \(j\), write \((a)_j=a(a+1)\cdots(a+j-1)\), with \((a)_0=1\). Let \(\ell_1,\ell_2,n\) be positive integers satisfying
\[
1\le n\le\min(\ell_1,\ell_2).
\]
Write \(N\) for the variable \(y\) of [Iliev and Xu, Conjecture 4.5, p. 19](https://arxiv.org/pdf/2012.12168#page=19). Their polynomial is
\[
\mathcal R_n(x;\ell_1,\ell_2,N)
=\sum_{j=0}^{n}
\frac{(-n)_j(n-\ell_1-\ell_2-1)_j}{(-\ell_1)_j\,j!}
(-x)_j(-N+j)_{n-j}.
\tag{1}
\]
Its denominators are nonzero under these hypotheses. It has total degree \(n\) and degree \(n\) in \(x\).

**Theorem 1.** If \(\ell_1\ne\ell_2\), then \(\mathcal R_n\) is irreducible in \(\mathbb C[x,N]\). If \(\ell_1=\ell_2=\ell\), then \(\mathcal R_n\) is irreducible in \(\mathbb C[x,N]\) for even \(n\). For odd \(n\ge3\) with equal parameters it is a nonzero constant times
\[
(N-2x)\,S_n(x,N),
\]
where \(S_n\) is absolutely irreducible of total degree \(n-1\). At \(n=1\) in the equal case the polynomial is \(2x-N\), with unit residual.

In particular, this proves the irreducibility assertion in Iliev–Xu, Conjecture 4.5 [IX], over the larger field \(\mathbb C\). The variable \(N\) remains an indeterminate. For instance, the fiber \(N=n-1\) splits completely. On the [diagonal boundary](iliev-xu-diagonal-hahn-complete-groups.html) \(\ell_1=\ell_2=n\), the group on the noncentral roots is also known exactly. Theorem 1 settles the factorization problem for all admissible triples.

The proof has two parts. A monotone-diagonal lemma gives a simple smallest real root for unequal parameters. A bipartite matrix lemma gives simple real squared roots for equal parameters. In both cases, one analytic branch passes through enough collinear points to force irreducibility.

The same arguments yield a larger symmetric family and [simultaneous power substitutions](#power-transfer).

**Theorem 2.** Fix \(n\ge2\) and a real number \(r\) satisfying either
\[
r>-1\qquad\text{or}\qquad r<\tfrac12-n.
\tag{2}
\]
Define \(h_0=1\), \(h_1=X\), and
\[
h_{j+1}(X,N)=Xh_j(X,N)-\beta_j(N)h_{j-1}(X,N),
\tag{3}
\]
where
\[
\begin{aligned}
\beta_1(N)&=\frac{N(N+2r+2)}{4(2r+3)},\\
\beta_j(N)&=\frac{j(j+2r)(N-j+1)(N+j+2r+1)}
 {4(2j+2r-1)(2j+2r+1)}\quad(2\le j<n).
\end{aligned}
\tag{4}
\]
Write \(n=2m+\epsilon\), \(\epsilon\in\{0,1\}\), and put
\[
R_{n,r}(X,N)=h_n(X,N)/X^\epsilon.
\]
Then \(R_{n,r}\) is absolutely irreducible. For all integers \(a,b\ge1\), and all \(A\in\mathbb C^\times\), \(B\in\mathbb C\),
\[
R_{n,r}(AX^a+B,n-1+Y^b)
\tag{5}
\]
is irreducible in \(\mathbb C[X,Y]\). Every dominant monomial substitution of the coordinates \((U,V)\) into
\[
R_{n,r}(AU+B,n-1+V)
\]
also preserves irreducibility in the Laurent polynomial ring.

For the unequal-parameter polynomial of Theorem 1, the corresponding statement with \(\mathcal R_n(AX^a+B;\ell_1,\ell_2,n-1+Y^b)\) holds for every \(n\ge2\). The degree-one boundary is treated at the end. The symmetric statement uses the **centered** coordinate \(X=x-N/2\).

## A line-intersection criterion {#line-criterion}

**Lemma 3.** Let \(F(X,T)\in\mathbb C[X,T]\) have total degree \(d>0\), and suppose a connected analytic branch of its zero set consists of simple roots in \(X\). Suppose that the closure of this branch contains \(d\) distinct points on a line \(X=aT+b\), while \(F(aT+b,T)\) is not the zero polynomial. Then \(F\) is irreducible.

**Proof.** Factor \(F\) into irreducibles. At a simple root in \(X\), exactly one irreducible factor vanishes, and it occurs with multiplicity one. The factor containing the branch is locally constant and hence constant along the connected branch. Denote it by \(P\). Continuity puts all \(d\) specified points on \(P=0\). If \(P\) is a proper factor, total degrees add in products, so \(\deg P\le d-1\). The polynomial \(P(aT+b,T)\) therefore has more distinct zeros than its degree and vanishes identically. The kernel of the substitution \(X\mapsto aT+b\) is \((X-aT-b)\). Hence this line divides \(P\), and then \(F\), contrary to the hypothesis. Thus \(P\) is all of \(F\), up to a constant. \(\square\)

## The smallest-real-root lemma {#pivot-lemma}

**Lemma 4.** Let \(J\) be a real tridiagonal matrix of size \(n\ge2\), with diagonal
\[
b_0<b_1\le\cdots\le b_{n-1}.
\]
Let \(\gamma_j\) be the product of its two off-diagonal entries linking positions \(j-1\) and \(j\). Assume, for some \(1\le q\le n-1\),
\[
\gamma_1,\ldots,\gamma_q>0,
\qquad \gamma_{q+1},\ldots,\gamma_{n-1}<0.
\tag{6}
\]
The negative tail may be empty. Then \(J\) has a simple smallest real eigenvalue \(\lambda_*<b_0\).

The conclusion concerns the smallest *real* eigenvalue. Nonreal eigenvalues are allowed.

**Proof.** Set \(d_j=b_j-b_0\), \(u_j=t+d_j\), and \(\lambda=b_0-t\), where \(t>0\). The backward pivots of \(J-\lambda I\) are
\[
p_{n-1}=u_{n-1},\qquad
p_j=u_j-\frac{\gamma_{j+1}}{p_{j+1}}.
\tag{7}
\]
Where all denominators are nonzero,
\[
\det(J-(b_0-t)I)=\prod_{j=0}^{n-1}p_j(t).
\tag{8}
\]

**The first zero reached from infinity.** This part uses only \(d_j>0\) for \(j\ge1\). The pivots with \(j\ge q\) are positive and finite on \(t\ge0\), by backward induction. All pivots are positive for large \(t\). Let \((\tau,\infty)\) be the component of their common positive domain containing all sufficiently large \(t\). On this interval (7) gives
\[
p_j>\frac{\gamma_j}{u_{j-1}}\qquad(1\le j\le q).
\]
In particular \(p_1>\gamma_1/t\). If \(q=1\), then \(p_1\) is a tail pivot and is bounded near zero. If \(q>1\), then \(p_1<u_1\). Either way \(\tau>0\). All pivots with \(j\ge1\) have positive finite limits at \(\tau\), by the lower bounds and backward substitution in (7). Thus \(p_0(\tau)=0\), since otherwise positivity would extend further to the left. No determinant zero occurs for \(t>\tau\).

**Simplicity.** For \(j\ge q\) the monotone diagonal gives
\[
-p_j<u_jp'_j\le p_j.
\tag{9}
\]
Indeed the last pivot is \(u_{n-1}\). If \(p=u+a/v\) with \(a>0\) and \(v\) the next pivot, the induction hypothesis gives
\[
u-\frac{au}{u_{\rm next}v}\le up'
\le u+\frac{au}{u_{\rm next}v}.
\tag{10}
\]
Use \(u\le u_{\rm next}\) and \(u>0\). At the first subtraction \(p=u-a/v\) we have at \(t=\tau\)
\[
p'=1+\frac{av'}{v^2}
>1-\frac{a}{u_{\rm next}v}
=1-\frac{u-p}{u_{\rm next}}\ge0.
\tag{11}
\]
Each earlier subtraction has derivative \(1+av'/v^2>1\). Thus \(p'_0(\tau)>0\) and (8) has a simple zero at \(\tau\). This gives the simple smallest real eigenvalue \(b_0-\tau\). \(\square\)

The [fixed real shape theorem](hahn-fixed-shape-irreducibility.html) uses the same boundary argument and a different derivative estimate when the diagonal ceases to be monotone.

## Unequal Iliev–Xu parameters {#unequal-shapes}

Assume first that \(n\ge2\) and \(\ell_1<\ell_2\), and put
\[
L=\ell_1+\ell_2,\qquad D=\ell_2-\ell_1>0.
\]
Multiplying (1) by the nonzero scalar \((-\ell_1)_n/(n-L-1)_n\) gives the monic Hahn polynomial \(H_n(x,N)\) with parameters
\[
\alpha=-\ell_1-1,\qquad \beta=-\ell_2-1.
\]
The [classical Hahn recurrence, DLMF 18.22.2–3](https://dlmf.nist.gov/18.22#i), applied by rational continuation of the terminating sum, makes \(H_n\) the characteristic polynomial of a tridiagonal matrix with diagonal \(b_j=A_j+C_j\) and adjacent products \(\gamma_j=A_{j-1}C_j\), where
\[
\begin{aligned}
A_j&=\frac{(j-L-1)(j-\ell_1)(N-j)}{(2j-L-1)(2j-L)},\\
C_j&=\frac{j(j+N-L-1)(j-\ell_2-1)}{(2j-L-2)(2j-L-1)}.
\end{aligned}
\tag{12}
\]
All denominators are nonzero for the indices used here, since \(L\ge2n+1\).

For \(0\le N\le n-1\) and \(1\le j\le n-1\), the factors in (12) give \(C_j>0\) and
\[
\operatorname{sgn}\gamma_j=\operatorname{sgn}(N-j+1).
\tag{13}
\]
Thus at a nonintegral \(N\), the adjacent products have a nonempty positive head and then a negative tail. Direct subtraction gives
\[
b_0=\frac{\ell_1N}{L},
\qquad
b_{j+1}-b_j
=-\frac{D(L+2)(L-2N)}{(2j-L)(2j-L-2)(2j-L+2)}>0.
\tag{14}
\]
Indeed all three denominator factors are negative and \(L-2N>0\). Lemma 4 supplies a simple smallest real root at every nonintegral cutoff in this interval.

### Integer cutoffs

At \(N=M\), \(0\le M<n-1\), the coefficient \(\gamma_{M+1}\) vanishes. The tridiagonal determinant factors into the grid polynomial
\[
\prod_{j=0}^{M}(x-j)
\tag{15}
\]
and a tail determinant. At \(M=n-1\) the grid polynomial is the entire degree-\(n\) polynomial. The grid identity follows directly from (1) in degree \(M+1\), where every term but the last vanishes. The recurrence then supplies the stated factorization in every higher degree.

All products in the tail are negative. A real diagonal similarity makes the tail off-diagonal part skew-symmetric, with adjacent entries \(\sqrt{-\gamma_j}\) and \(-\sqrt{-\gamma_j}\). Its diagonal entries are strictly positive, because (14) gives
\[
b_j>b_0=M\ell_1/L\ge0\qquad(j\ge M+1).
\]
For any complex eigenvector \(v\) with eigenvalue \(z\) of this tail,
\[
\Re z=\frac{v^*\operatorname{diag}(b_j)v}{v^*v}>0.
\tag{16}
\]
It follows that \(0\) is the simple smallest real root of \(H_n(x,M)\), for every \(M=0,\ldots,n-1\).

### Joining the branches

At any \(N_0\) in the interval, the simple smallest real root has a real analytic continuation near \(N_0\). The smallest real root at a nearby point is at most this continuation. It stays bounded because the polynomial is monic with continuous coefficients. Every limit along a sequence converging to \(N_0\) is a real root at \(N_0\), so must equal the smallest one there. The local uniqueness of the simple root now identifies the continuation with the smallest root throughout a neighborhood.

There is consequently one connected simple real-analytic root branch on \([0,n-1]\) passing through
\[
(x,N)=(0,M),\qquad M=0,1,\ldots,n-1.
\tag{17}
\]
But \(\mathcal R_n(0;\ell_1,\ell_2,N)=(-N)_n\) is not the zero polynomial. Lemma 3, with total degree \(n\), proves absolute irreducibility.

For \(\ell_1>\ell_2\), use the reflection identity immediately after Conjecture 4.5 in [IX],
\[
\mathcal R_n(x;\ell_1,\ell_2,N)
=(-1)^n\frac{(-\ell_2)_n}{(-\ell_1)_n}
\mathcal R_n(N-x;\ell_2,\ell_1,N).
\tag{18}
\]
The affine substitution preserves irreducibility. The case \(n=1\) is linear. This proves Theorem 1 for all unequal parameters.

## A bipartite lemma for the symmetric case {#folding-lemma}

**Lemma 5.** Suppose
\[
f_0=1,\quad f_1=X,\quad f_{j+1}=Xf_j-\gamma_jf_{j-1},
\]
where the real numbers \(\gamma_1,\ldots,\gamma_{n-1}\) are nonzero and their signs change at most once. Write \(n=2m+\epsilon\) and \(f_n=X^\epsilon F(X^2)\). Then \(F\) has \(m\) distinct real roots.

**Proof.** Let \(J\) be the zero-diagonal tridiagonal matrix with superdiagonal \(1\) and subdiagonal \(\gamma_1,\ldots,\gamma_{n-1}\). Its characteristic polynomial is \(f_n\). Order the odd positions first and the even positions second. Then
\[
J=\begin{pmatrix}0&B\\C&0\end{pmatrix},
\]
where \(B\) is lower bidiagonal with diagonal \(1\) and subdiagonal \(\gamma_2,\gamma_4,\ldots\), and \(C\) is upper bidiagonal with diagonal \(\gamma_1,\gamma_3,\ldots\) and superdiagonal \(1\).

Both \(BC\) and \(CB\) are tridiagonal with superdiagonal \(1\). Their subdiagonals are respectively
\[
\gamma_1\gamma_2,\gamma_3\gamma_4,\ldots,
\qquad
\gamma_2\gamma_3,\gamma_4\gamma_5,\ldots.
\]
If the sole sign change is between \(\gamma_s\) and \(\gamma_{s+1}\), choose \(BC\) when \(s\) is even and \(CB\) when \(s\) is odd. The chosen matrix has strictly positive subdiagonal. If there is no sign change, either choice works.

A positive diagonal similarity makes this matrix real symmetric with nonzero adjacent entries. Its eigenvalues are real and simple because an eigenvector is determined by its first coordinate, which cannot be zero, and symmetry identifies algebraic and geometric multiplicity. If \(p=\lceil n/2\rceil\), \(q=\lfloor n/2\rfloor\), the block determinant identities give
\[
\det(XI-J)=X^{p-q}\det(X^2I_q-CB),
\]
\[
\det(ZI_p-BC)=Z^{p-q}\det(ZI_q-CB).
\]
Thus the chosen characteristic polynomial is either \(F(Z)\) or, in odd degree, \(ZF(Z)\). In either case \(F\) has distinct real roots. \(\square\)

## All symmetric shapes in the two stated ranges {#centered-theorem}

The recurrence (3)--(4) is the centered monic Hahn recurrence. It is nonsingular in both ranges (2), after the displayed cancellation at \(j=1\). It gives parity, total degree \(n\), and the reflection
\[
h_n(X,-N-2r-2)=h_n(X,N).
\tag{19}
\]
Write \(h_n=X^\epsilon F_m(X^2,N)\).

For \(r>-1\), the sign of \(\beta_j(N)\) is the sign of \(N-j+1\) for every nonintegral \(N>0\). For \(r<\tfrac12-n\), the coefficient of \(N^2\) in each \(\beta_j\) is negative, while \(N+j+2r+1<0\) for \(0<N<n-1\) and \(1\le j\le n-1\). Hence the same sign rule holds on the interval needed here. Lemma 5 shows that the roots of \(F_m(Z,N)\) are all simple and real at every nonintegral \(N\in(0,n-1)\).

### The integer fibers and zero crossings {#primitive-zero}

At \(N=M\), \(0\le M\le n-1\), the grid identity from the terminating sum extends by rational continuation in \(r\). When \(M<n-1\) the coefficient \(\beta_{M+1}(M)\) vanishes, separating the grid and tail. In every case
\[
h_n(X,M)=\prod_{j=0}^{M}(X+M/2-j)\,T_{n-M-1}(X).
\tag{20}
\]
The tail recurrence has all coefficients strictly negative. Replacing \(X\) by \(iY\) turns it into a positive-coefficient symmetric recurrence. Consequently its roots are simple and purely imaginary. The grid and tail meet only at zero. They both contain zero exactly when \(n\) and \(M\) are even, when this zero is double before folding and simple after folding. In odd degree the one forced central zero is removed. Thus all folded roots are simple also at every integer cutoff.

At such a cutoff, precisely \(\lfloor(M+1)/2\rfloor\) folded roots are positive. For \(M\ge1\) the largest is \(M^2/4\). At \(M=0\) the largest is zero in even degree and negative in odd degree.

In even degree \(n=2m\),
\[
F_m(0,N)=(-1)^m\prod_{j=1}^{m}\beta_{2j-1}(N).
\tag{21}
\]
Its zeros in \([0,n-1]\) are exactly \(0,2,\ldots,n-2\), each simple. The other zeros are their reflected partners under \(N\mapsto-N-2r-2\). These lie below zero in the first range (2) and above \(n-1\) in the second.

In odd degree \(n=2m+1\), the sign of the constant term at an integer cutoff is \((-1)^{\lfloor(M+1)/2\rfloor}\). There is therefore a zero in every interval
\[
(0,1),(2,3),\ldots,(2m-2,2m-1).
\tag{22}
\]
Reflection (19) gives \(m\) further distinct zeros outside \([0,n-1]\). Indeed the zeros just found lie in \([0,n-2]\) and reflection takes this smaller interval below zero for \(r>-1\) and above \(n-1\) for \(r<1/2-n\). Since \(F_m(0,N)\) has degree at most \(2m\), these \(2m\) zeros exhaust its degree and are all simple. In either parity, at the first zero of \(F_m(0,N)\) exactly one folded root vanishes. Its order in the cutoff variable is one because all other folded roots are nonzero. This will supply the independent cyclic rotations in the [exact group theorem](centered-hahn-full-groups.html).

Let \(z_*(N)\) be the largest folded root. Simplicity lets it continue analytically through the entire interval. In even degree it is positive for \(0<N\le n-1\). Its only possible zero crossings are the even integers, and at every positive such integer a different positive grid root already exists. Its value at \(N=1\) is positive. In odd degree it is positive throughout \(1\le N\le n-1\). On each interval that could contain a crossing, there is at most one, whereas the largest root is positive at both ends; it cannot become nonpositive between them. The intervening intervals contain no crossing at all.

Therefore \(X_*(N)=\sqrt{z_*(N)}\) is a connected simple analytic branch of \(R_{n,r}=F_m(X^2,N)\) passing through
\[
(X,N)=(M/2,M),\qquad M=1,\ldots,n-1.
\tag{23}
\]
In even degree its closure also contains \((0,0)\).

### The endpoint restriction

The finite Hahn sum and the terminating Chu--Vandermonde identity give
\[
R_{n,r}(N/2,N)
=2^\epsilon E_n(r)\,
\frac{\prod_{j=0}^{n-1}(N-j)}{N^\epsilon},
\tag{24}
\]
where the canceled expression
\[
E_n(r)=2^{-n}\frac{(r+1)_m}{(r+m+\epsilon+1/2)_m}
\tag{25}
\]
equals \((r+1)_n/(n+2r+1)_n\) wherever the latter is defined. Formula (25) is nonzero in both ranges (2) because all its numerator and denominator factors are positive in the first range and negative in the second. The recurrence and rational continuation justify (24) also at removable singularities of the uncanceled expression.

The total degree of \(R_{n,r}\) is \(2m\). The branch (23) supplies \(2m\) distinct points on the line \(X=N/2\), counting the limiting point at zero in even degree. The line restriction (24) is nonzero. Lemma 3 proves Theorem 2's absolute irreducibility assertion.

### The equal Iliev–Xu case

Take \(r=-\ell-1\), where \(\ell\ge n\). This lies in the second range (2). The exact normalization is
\[
h_n(x-N/2,N)
=\frac{(-\ell)_n}{(n-2\ell-1)_n}
\mathcal R_n(x;\ell,\ell,N).
\tag{26}
\]
The scalar is nonzero. The parity factor \(X^\epsilon\) becomes a constant multiple of \((N-2x)^\epsilon\). The irreducibility just proved gives every equal-parameter case of Theorem 1, with the constant residual at \(n=1\) treated separately. Together with the unequal case, this completes the conjecture.

## All affine input powers, cutoff powers, and monomial maps {#power-transfer}

We give the transfer in detail, so the substitution results do not rely on an unstated composition theorem.

### A valuation-one pole

For the symmetric recurrence, let \(c_j\) be the coefficient of \(N^2\) in \(\beta_j\). The leading limits
\[
g_j(Z)=\lim_{N\to\infty}N^{-j}h_j(NZ,N)
\]
satisfy \(g_{j+1}=Zg_j-c_jg_{j-1}\). In the first range (2), all \(c_j>0\). In the second all \(c_j<0\). A real or imaginary change of variable therefore turns the limiting recurrence into a positive symmetric one. Its roots are simple. Parity gives exactly one zero in odd degree and none in even degree. Thus the residual leading polynomial has distinct nonzero roots.

For unequal Iliev–Xu parameters, the leading homogeneous polynomial of \(H_n(NZ,N)\) is a nonzero multiple of
\[
P_n^{(-\ell_1-1,-\ell_2-1)}(1-2Z).
\tag{27}
\]
Its degree is \(n\), and its endpoint values at \(Z=0,1\) are nonzero, since \((-\ell_i)_n\ne0\). Every other root is simple because the Jacobi differential equation is ordinary at any point different from \(0,1\), and zero value together with zero derivative would, by uniqueness of the linear differential equation, force the polynomial to vanish identically. Thus (27) also has distinct nonzero roots.

Let \(F(x,N)\) denote either irreducible residual and let \(\theta\) be one of its roots over \(\mathbb C(N)\). At \(t=1/N=0\), each nonzero simple root of the leading polynomial lifts uniquely to a series. The corresponding function-field place satisfies
\[
\theta=c/t+O(1),\qquad c\ne0.
\tag{28}
\]
In particular \(v((\theta-B)/A)=-1\) for every \(A\ne0\) and every \(B\). The reciprocal equation
\[
W^a-\frac{A}{\theta-B}
\]
is Eisenstein at that valuation. Hence adjoining an \(a\)-th root of \((\theta-B)/A\) has degree \(a\). Since \(\theta=AX^a+B\), the field degree tower proves that \(F(AX^a+B,N)\) is irreducible. Its leading coefficient in \(X\) is constant and nonzero, so Gauss's lemma gives irreducibility in \(\mathbb C[X,N]\).

### A uniformizer at the split fiber

At \(N=n-1\) the unequal monic polynomial has the distinct roots \(0,1,\ldots,n-1\). The symmetric residual has the distinct noncentral centered grid roots. In both cases, for \(n\ge2\), there are at least two residual roots. Choose a root \(\eta\ne B\) and a nonzero \(x_0\) with \(Ax_0^a+B=\eta\). The derivative in \(X\) of the composed polynomial is nonzero at \((x_0,n-1)\). Thus \(z=N-n+1\) is a uniformizer in the completed local ring of this irreducible curve.

The polynomial \(Y^b-z\) is Eisenstein over its function field. More explicitly, if
\[
D_0=\mathbb C[X,N]/(F(AX^a+B,N)),
\]
then \(D_0[Y]/(Y^b-z)\) is free over \(D_0\) and injects into its localization over the fraction field, which is a field. It is therefore a domain. Eliminating \(N\) proves irreducibility of
\[
F(AX^a+B,n-1+Y^b).
\tag{29}
\]

### Dominant monomial substitutions

Set \(f(U,V)=F(AU+B,n-1+V)\). We have proved that \(f(U^d,V^d)\) is irreducible for every \(d\ge1\), also in the Laurent ring. Let \(M\) be any integral \(2\times2\) matrix with nonzero determinant, and let \(\phi_M\) be its monomial map of the two-dimensional torus. The adjugate identity gives an integer matrix \(M'\) and an integer \(d>0\) with \(MM'=dI\). A factorization of \(f\circ\phi_M\) into Laurent nonunits would remain such a factorization after substitution by \(\phi_{M'}\), since an injective map on exponent vectors preserves the number of nonzero monomials. It would therefore factor \(f(U^d,V^d)\), a contradiction.

This proves every power and monomial assertion.

### Degree-one boundary

For \(n=1\), the unequal monic polynomial is
\[
H_1(x,N)=x-\frac{\ell_1}{\ell_1+\ell_2}N.
\]
After the two power substitutions it becomes
\[
AX^a+B-cY^b,\qquad c=\ell_1/(\ell_1+\ell_2)\ne0.
\]
If \(B\ne0\), it is irreducible. Over \(\mathbb C(Y)\) the right side \(cY^b-B\) has a simple zero, and Eisenstein at that zero gives degree \(a\). If \(B=0\), it has exactly \(g=\gcd(a,b)\) irreducible binomial factors, obtained by taking \(g\)-th roots of the nonzero coefficient. Each factor is irreducible because its two exponents are coprime. This explains why the simultaneous-power theorem was stated for \(n\ge2\).

## The diagonal boundary under both powers {#diagonal-powers}

For \(\ell_1=\ell_2=n\ge2\), put \(m=\lfloor n/2\rfloor\) and
\(r=-n-1\). The [diagonal group theorem](iliev-xu-diagonal-hahn-complete-groups.html)
gives \(C_2\wr S_m\) on the noncentral roots of the original polynomial.
Its quotient on opposite pairs is \(S_m\). By (26), passing to the
centered variable \(X=x-N/2\) identifies these pairs with the root
squares of \(R_{n,r}\). Since \(r<1/2-n\), the
[general radical-kernel calculation](centered-hahn-full-groups.html#radical-kernel)
applies to this shape. It requires only the simple folded zero of
the proof of Theorem 2 and the split grid, both proved above. In particular, for
\(d,b\ge1\) and \(k=2d\), the exact groups of
\[
R_{n,-n-1}(X^d,n-1+Y^b)
\]
are \(C_k\wr S_m\) over \(\mathbb C(Y)\) and
\(C_k^m\rtimes(S_m\times(\mathbb Z/k\mathbb Z)^\times)\) over
\(\mathbb Q(Y)\), with the common scalar action and exact constants
\(\mathbb Q(\zeta_k)\). Restoring \(X^{d\epsilon}\) changes no
splitting field. The power is taken in the centered variable, so
the original input \(x\) becomes \(X^d+N/2\).

## Sources

- **[IX]** Plamen Iliev and Yuan Xu, *Hahn polynomials for hypergeometric distribution*, Advances in Applied Mathematics **139** (2022), article 102364. [10.1016/j.aam.2022.102364](https://doi.org/10.1016/j.aam.2022.102364). [arXiv:2012.12168](https://arxiv.org/abs/2012.12168), Conjecture 4.5 on printed page 19 of the preprint.
- **[DLMF]** NIST Digital Library of Mathematical Functions, [§18.19](https://dlmf.nist.gov/18.19), [§18.20](https://dlmf.nist.gov/18.20), and [§18.22](https://dlmf.nist.gov/18.22) for Hahn normalizations, finite series and recurrence coefficients. See also [§18.5](https://dlmf.nist.gov/18.5) and [§18.8](https://dlmf.nist.gov/18.8) for Jacobi polynomials and their differential equation.
