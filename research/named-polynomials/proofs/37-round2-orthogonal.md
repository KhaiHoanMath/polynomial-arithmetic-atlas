# Jacobi, Lommel and related parameter families

Here $(a)_j=a(a+1)\cdots(a+j-1)$, $(a)_0=1$, and $W_m=C_2^m\rtimes S_m$ acts on $m$ unordered pairs of opposite roots. A parity residual is obtained by dividing by $X^{n\bmod 2}$. Its degree is $2m$, where $m=\lfloor n/2\rfloor$. Constant residuals have trivial splitting field. The family definitions below come from the cited sources. The local proofs and finite certificates are deductions for this catalogue.


## Two facts about specialization {#proof-round2-orthogonal--two-facts-about-specialization}


Over an algebraically closed constant field of characteristic zero, work in the completed local field $K((t))$. Suppose a monic polynomial reduces to a factor $(X-b)^d$ times a polynomial nonzero at $b$, and its value at $b$ has valuation one. Hensel lifting separates the cluster at $b$. After translation its monic factor is Eisenstein of degree $d$, since the complementary factor at $b$ is a unit. Every finite extension of $K((t))$ is tame and cyclic. An inertia generator therefore induces a $d$-cycle on this cluster, fixing each simple residual root. For disjoint clusters the *same* generator induces one full cycle on each cluster. The argument holds in residue characteristic $p$ after passing to a strictly henselian base whenever all cluster sizes are prime to $p$.

For a monic integral polynomial with separable, degree-preserving reduction, Hensel lifting identifies the reduced splitting group with the local unramified splitting group. It embeds in the generic group as a permutation group. We use this after multiplying a polynomial by a rational unit and making an invertible change of the root coordinate when necessary.


## Jacobi polynomials on every fixed-sum line {#proof-round2-orthogonal--jacobi-polynomials-on-every-fixed-sum-line}


Fix $c\in\mathbb C$ and let $u$ be an indeterminate. If $P_n^{(u,c-u)}(X)$ has positive degree $d$, its group over $\mathbb C(u)$ is $S_d$. Consequently it is irreducible, and its group already equals $S_d$ over $\mathbb Q(c)(u)$.

To see the degree change, use the upper parameters $-n,n+c+1$ of the Gauss hypergeometric representation. If $n+c+1=-r$ with $0\le r<n$, reversing the two upper parameters gives a nonzero scalar multiple of $P_r^{(u,c-u)}$. Here $c=-n-r-1<-2r$. Otherwise the degree is $n$. We can thus assume the full degree throughout. The coefficient of $(X-1)^j$ is
$$
  2^{-j}\binom{n+c+j}{j}\binom{n+u}{n-j}.
$$
At $u=-k$, $1\le k\le n$, the multiplicity at $+1$ is exactly $k$. The leading coefficient stays nonzero, and the value at $+1$ vanishes to first order in $u+k$. Reflection interchanges the two parameters and endpoints. A simultaneous multiple zero at $-1$ can occur only for $c=-b$ with $2\le b\le n$, with multiplicity $b-k$ when $b>k$. Any other zero is simple by the Jacobi differential equation, since its highest derivative has coefficient $1-X^2$. The endpoint coefficient and the differential equation are recorded in [DLMF 18.5.7](https://dlmf.nist.gov/18.5.E7), [18.9.15](https://dlmf.nist.gov/18.9.E15), and [Table 18.8.1](https://dlmf.nist.gov/18.8).

Away from $c=-b$ as above, we obtain single cycles of every length. An $n$-cycle gives transitivity, an $(n-1)$-cycle gives double transitivity, and the conjugates of a transposition then generate $S_n$. The cases $n\le2$ follow directly. On an exceptional line the inertia cycle lengths are $k$ and $\max(b-k,0)$, with cycles of length zero or one ignored. The $n$- and $(n-1)$-cycles still occur, one of them odd. If $b$ is odd, a power of the inertia at $k=2$ isolates a transposition. If $b$ is even and $n\ge8$, choose a prime $n/2<p\le n-3$. Such a prime exists in this range by [Filaseta–Moy, §4, first paragraph](https://arxiv.org/pdf/1803.02754). Taking $k=p$, its companion cycle is shorter than $p$. A power isolates a $p$-cycle, so Jordan's theorem gives $A_n$ and the odd element gives $S_n$. See [Jones, Theorem 1.1](https://arxiv.org/pdf/1209.5169).

For $2\le n\le7$, $b$ even, specialization at $u=1/3$ gives $S_n$ arithmetically. The good-prime witnesses appear below and are reproduced by the accompanying verifier. Consequently the arithmetic group over $\mathbb Q(u)$ is $S_n$. Its geometric subgroup is normal and contains the odd inertia element above. Every proper normal subgroup of $S_n$ consists of even permutations, so the geometric group is also $S_n$. Extending algebraically closed constants from $\overline{\mathbb Q}$ to $\mathbb C$ preserves a geometric splitting group.

| Degree | Even values of $b$, with good primes for each specialization |
|---|---|
| 2 | $2\mapsto5$ |
| 3 | $2\mapsto11,13$ |
| 4 | $2\mapsto5,11,71$, $4\mapsto11,17,59$ |
| 5 | $2\mapsto11,19$, $4\mapsto5,17,19$ |
| 6 | $2\mapsto17,23,67$, $4\mapsto11,17,23$, $6\mapsto17,37,107$ |
| 7 | $2\mapsto5,11$, $4\mapsto29,37,41$, $6\mapsto5,17,29,31$ |


## Classical and basic Lommel polynomials {#proof-round2-orthogonal--classical-and-basic-lommel-polynomials}


Write $h_{-1}=0,h_0=1,h_{n+1}=2X(a+n)h_n-h_{n-1}$, with $a$ an indeterminate. Its parity residual is irreducible with geometric and arithmetic group $W_m$ for every $n\ge2$. The defining recurrence is [Bernstein–Gourevitch–Sahi, §6.1, (45)](https://www.math.tau.ac.il/~bernstei/Publication_list/publication_texts/2024-02-13-Hypergeometric-orthogonal-polynomials-Jacobi.pdf).

Inverting $2X$ preserves both splitting fields and opposite pairs. Direct substitution in the recurrence gives $h_n=(2X)^n g_n((2X)^{-2},a)$, where
$$
 g_n(Y,a)=\sum_{j=0}^{m}(-1)^j\binom{n-j}{j}(a+j)_{n-2j}Y^j.
$$
At $a=1-k$, $1\le k\le m$, the first $k$ coefficients vanish. Cancelling factorials in the others gives
$$
 g_n(Y,1-k)=(-Y)^k g_{n-2k}(Y,k+1).
$$
In particular its degree stays $m$, and $g_n(0,a)=(a)_n$ has a simple zero. At any positive order $b$, the monic normalization in $2X$ has recurrence coefficient $1/[(b+j)(b+j-1)]>0$ for $j\ge1$. It is the characteristic polynomial of a real symmetric tridiagonal matrix with nonzero subdiagonal. Each eigenspace has dimension one by forward substitution, so its roots are distinct and real. Thus all noncentral roots of $g_{n-2k}(Z^2,k+1)$ are simple. The cluster at zero in $g_n(Z^2,a)$ gives a single $2k$-cycle. On the pairs it is a $k$-cycle. The cycles of lengths $m,m-1,2$ generate a subgroup equal to $S_m$ by the transitivity argument above (use only the applicable cycles for $m\le2$). The case $k=1$ gives a single sign flip. Conjugating that flip yields all $m$ independent flips. Hence the group is $W_m$.

[]{#proof-round2-orthogonal--classical-and-even-odd-basic-lommel-polynomials}The same result holds for the classical and even–odd $q$-Lommel families with independent $q,c$. Their monic recurrences are $f_{j+1}=Xf_j-\lambda_j f_{j-1}$, with the two choices of $\lambda_j$ in [Kim–Stanton, Definitions 2.2 and 2.3](https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf). Set $q=1-t,\ c=1-at$, an invertible rational change. In both recurrences $t^2\lambda_j$ reduces at $t=0$ to $1/[(a+j-1)(a+j)]$. Hence $t^n f_n(X/t)$ reduces to the monic classical polynomial. Its separable parity residual supplies $W_m$ by specialization, and the opposite pairs give the matching upper bound. This argument applies to these two recurrences. Kim–Stanton's third, type $R_I$, has a different recurrence.

In the notation of Bernstein–Gourevitch–Sahi, (50), $E_m^{(a)}(-Z^2)$ and $ZF_m^{(a)}(-Z^2)$ are scalar multiples of $h_{2m}(Z;a)$ and $h_{2m+1}(Z;a)$. Each degree-$m$ component family has the geometric permutation group $S_m$ by projection to the squares.

[]{#proof-round2-orthogonal--lommel-polynomials-at-three-fixed-orders}At the rational orders $a=1/2,1,3/2$, the certificates establish $W_m$ for each $2\le n\le350$ separately. A generic theorem on the order alone would not imply this claim about rational orders.


## Secant powers, secant derivatives and type B Eulerian polynomials {#proof-round2-orthogonal--secant-powers-secant-derivatives-and-type-b-eulerian-polynomials}


Define $Q_n$ by $D^n\sec^a\theta=\sec^a\theta Q_n(\tan\theta;a)$, where $D=d/d\theta$. The recurrence is $Q_0=1,\ Q_{n+1}=(1+X^2)Q'_n+aXQ_n$. Its leading coefficient is $(a)_n$. For free $a$, the parity residual has geometric group $W_m$ and is irreducible for all $n\ge2$. For the classical normalization $a=1$, see [Hoffman, §1, (1)–(2)](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r21).

Fix $1\le j\le m$ and put $k=n-2j$. For $k>0$, take $a=-k$. Then $Q_n(\tan\theta;-k)=(D^n\cos^k\theta)/\cos^k\theta$. Every derivative of $\cos^k\theta$ is a nonzero trigonometric polynomial with highest frequency $k$ and frequencies congruent to $k\bmod2$. Multiplication by $e^{ik\theta}$ turns it into a degree-$k$ polynomial in $e^{2i\theta}$, so it has at most $k$ zeros counted with multiplicity modulo $\pi$. Starting with the single $k$-fold zero, Rolle's theorem gives precisely one simple zero between consecutive distinct zeros (including across a period), while each inherited multiplicity decreases by one. Indeed these counts already total $k$. Thus all zeros are simple after $k$ derivatives. At $\pi/2$, $D^n\cos^k\theta$ is even about that point since $n\equiv k\pmod2$, so it cannot have a simple zero there. The quotient has degree at most $k$ in $\tan\theta$, by differentiating homogeneous degree-$k$ expressions in $\sin\theta,\cos\theta$. It consequently has precisely $k$ finite simple roots. For $k=0$, use $a=-1$. Since $n$ is even, the specialization is the nonzero constant $(-1)^{n/2}$.

In each case the leading coefficient has a simple zero in the parameter. Reverse the parity residual of degree $2m$. Its reduction has a factor $X^{2j}$ and every other root is simple. Its leading coefficient remains a unit because the specialized polynomial has its prescribed parity and all its roots are simple. The cluster supplies a $2j$-cycle, yielding $W_m$ as for Lommel.

[]{#proof-round2-orthogonal--ordinary-type-b-eulerian-polynomials}For the ordinary type B Eulerian polynomial use
$$
 \frac{B_n(t)}{(1-t)^{n+1}}=\sum_{r\ge0}(2r+1)^nt^r.
$$
This is [Chow–Gessel, (5) and Theorem 3.7](https://people.brandeis.edu/~gessel/homepage/papers/chow.pdf) at $q=1$. Its Cayley transform is the real hyperbolic secant polynomial
$$
 H_n(X)=2^{-n}(X+1)^nB_n((X-1)/(X+1))=i^{-n}Q_n(iX;1).
$$
Indeed both sides satisfy $H_0=1,\ H_{n+1}=XH_n+(X^2-1)H'_n$. At each simple zero in $(-1,1)$, the derivative term alternates sign, and $H_n(\pm1)=(\pm1)^n$. Induction gives $n$ distinct roots in that interval. Its rational splitting field is therefore totally real. Odd degree supplies exactly one central root, corresponding to $t=-1$. For each odd prime $p$, Fermat's theorem in the generating function gives $B_p(t)\equiv(1+t)(1-t)^{p-1}\pmod p$. The recurrence gives $B_p(1)=2^pp!$, so $B_p(t)/(t+1)$ is Eisenstein after translation by 1. Transitivity persists after adjoining $i$, because the real splitting field is disjoint from $\mathbb Q(i)$. Therefore the noncentral residuals of both $H_p$ and $Q_p(\cdot;1)$ are irreducible over $\mathbb Q$. The certificates prove $W_m$ separately for the circular and hyperbolic forms for every $2\le n\le350$.

[]{#proof-round2-orthogonal--tangent-derivative-polynomials}For tangent derivatives put $D^n\tan\theta=P_n(\tan\theta)$. For $n\ge1$ the forced factors are $1+X^2$ and, when $n$ is even, $X$. The corresponding hyperbolic factors are $1-X^2$ and, in even order, $X$. To identify the remaining roots, write $t=e^{2\theta}$, so $X=\tanh\theta=(t-1)/(t+1)$ and $D=2t\,d/dt$. For the classical Eulerian polynomial $A_n$, normalized by $A_1=1$, its generating identity gives
$$
 D^n\tanh\theta=2^{n+1}\frac{t A_n(-t)}{(1+t)^{n+1}}\qquad(n\ge1).
$$
It follows that the nonforced residuals in $X$ and $A_n$ have the same splitting field, by the rational change $-t=(X+1)/(X-1)$. The classical Eulerian zeros are real and negative. If their nonforced residual is irreducible, the hyperbolic tangent residual remains irreducible over $\mathbb Q(i)$, since its real splitting field is disjoint from $\mathbb Q(i)$. The circular residual, obtained by multiplying the roots by $i$, is then irreducible over $\mathbb Q$. Because the group fixing $i$ supplies every signed permutation if $G=W_m$, the circular residual alone also has group $W_m$ in that case. The all-root circular splitting field is exactly the compositum of the real residual field and $\mathbb Q(i)$ because $\pm i$ are themselves roots. Its group is $G\times C_2$, with $G$ the hyperbolic residual group. For $3\le n\le420$, the Eulerian certificates in this catalogue give $G=W_{\lfloor(n-1)/2\rfloor}$. Compare [Boyadzhiev, (1.1)–(1.4)](https://fq.math.ca/Papers1/45-4/quartboyadzhiev04_2007.pdf), [Sharma–Straus](https://doi.org/10.4153/CMB-1974-052-x) and [Heidrich](https://doi.org/10.1016/0022-314X%2884%2990050-7).

The quarter-period identities for cotangent and cosecant preserve the corresponding residual fields, since $\cot\theta=-\tan(\theta+\pi/2)$ and $\csc\theta=\sec(\pi/2-\theta)$. For hyperbolic cotangent and cosecant, analytic translation by $i\pi/2$ carries the hyperbolic tangent and secant derivative equations to the corresponding equations in $\coth\theta$, with the constant scalar in the cosecant equation cancelling.


## Boros–Moll polynomials {#proof-round2-orthogonal--boros-moll-polynomials}


Let $M_n(X)=P_n^{(n+1/2,-n-1/2)}(X)$. The identification with the polynomial attached to the quartic integral, including its normalization, is [Boros–Moll, Theorem 5.4 and (5.6)](https://www.math.tulane.edu/~vhm/papers_html/dsq.pdf). If $2n+1<p\le4n+1$ is prime, put $r=(p-2n-1)/2$. Its Galois group over $\mathbb Q$ contains a single $r$-cycle. In particular $M_n$ is irreducible whenever $4n+1$ is prime.

Indeed the coefficient of $(X-1)^j$ equals
$$
 2^{-j}\binom{n+j}{j}\binom{2n+1/2}{n-j}.
$$
The last upper parameter is $n-r+p/2$. For $j<r$, exactly one numerator factor has positive $p$-adic valuation, and that valuation is one. At $j=r$ the coefficient is a unit. The leading coefficient is a unit as well. At $-1$ the value $(-1)^n\binom{-1/2}{n}$ is a unit. No reduced root away from the endpoints can have multiplicity $d\ge2$, since the Jacobi equation would have leading term of order $d-2$ with nonzero coefficient proportional to $d(d-1)$, and $d\le n<p$. Thus at $+1$ there is one tame Eisenstein cluster of size $r$, and all remaining reduced roots are simple.

The discriminant of $M_n$ is nonsquare for every $n\ge2$. Use the Jacobi discriminant product of [Szegő, Theorem 6.71, also reproduced in Brauchart, Theorem 2.3](https://doi.org/10.1007/s00365-023-09673-x). The identity for $\alpha,\beta>-1$ extends polynomially to arbitrary parameters. Choose a prime $2n+1<p\le4n+1$ with $p\equiv 2n+1\pmod4$. In the discriminant product it occurs solely in $(\nu+n+1/2)^{\nu-1}$, with $\nu=(p-2n-1)/2$ even, and with odd valuation $\nu-1$. Indeed all the other factors have numerators below $p$, and no two numerators $2\nu+2n+1$ are multiples of $p$. For $n\ge3$, put $x=2n+1\ge7$. [Cullinan–Hajir, p. 1, immediately before Theorem 1](https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf) supply primes in both odd residue classes modulo four in $(x,2x]$. The upper endpoint is even. The included sieve independently checks the finite range below their uniform threshold. At $n=2$ the discriminant is $-27/16$.

In fact $G_n=S_n$ for infinitely many indices. A sufficient test is that $4n+1$, $r$, and $2n+2r+1$ are prime with $n/2<r\le n-3$. The first gives transitivity and the latter two supply an $r$-cycle. A transitive group with such a prime cycle is primitive, because any nontrivial block size and number of blocks are both below $r$. Jordan's theorem gives $A_n$, and the nonsquare discriminant gives $S_n$. To see that the test succeeds infinitely often, apply [Green–Tao, Corollary 1.9, with the unconditional complexity-one case](https://annals.math.princeton.edu/2010/171-3/p08) to the three displayed affine forms in the cone $3n/5<r<4n/5$. Their linear parts are pairwise independent, which gives complexity at most one. Modulo any odd prime $\ell$, choose $n=0$ and $r\ne0,-1/2$; modulo two choose $r$ odd. All three forms are positive on the cone for positive $n$, so the theorem gives infinitely many pairs and unbounded $n$. The finite verification gives $S_n$ for every $1\le n\le350$.


## Cesàro polynomials and derivatives of geometric sums {#proof-round2-orthogonal--cesaro-polynomials-and-derivatives-of-geometric-sums}


The order-$s$ Cesàro polynomial $g_n^{(s)}(X)=\sum_{j=0}^n\binom{s+j}{j}X^{n-j}$ has geometric group $S_n$ for every $n\ge1$ when $s$ is free. The coefficient formula follows from the generating function [Cohl–Costas-Santos–Wakhare, (9)](https://doi.org/10.3390/sym10120758). The generic arithmetic result is [Cullinan–Hajir–Sell, Proposition 3.1](https://doi.org/10.5802/jtnb.659) for the translated reciprocal form. Independently, by [Filaseta–Moy, Theorem 1](https://arxiv.org/pdf/1803.02754), for each $n$ some positive integral specialization has arithmetic group $S_n$ (including $n=6$, where the exceptional count is logarithmic). Hence the generic arithmetic group is $S_n$. At $s=-1$ the polynomial becomes $X^n$. At $s=-2$ it becomes $X^{n-1}(X-1)$ for $n\ge2$. The constant coefficient $\binom{s+n}{n}$ has a simple zero there. The geometric group therefore contains an $n$-cycle and an $(n-1)$-cycle, one odd, and normality gives $S_n$. Degree one is immediate.

[]{#proof-round2-orthogonal--basic-cesaro-polynomials}For the $q$-Cesàro polynomial put $A=q^s$ and regard $A,q$ as independent parameters. [Cohl–Costas-Santos–Wakhare, Lemma 2, (11)](https://doi.org/10.3390/sym10120758) gives
$$
 g_n(X;q,A)=\sum_{j=0}^n\frac{(Aq;q)_j}{(q;q)_j}(AX)^{n-j},
 \qquad (u;q)_j=\prod_{l=0}^{j-1}(1-uq^l).
$$
Under $q=1+t,\ A=1+st$ each ratio reduces to $(s+1)_j/j!$. This separable specialization proves the same geometric and arithmetic $S_n$ for the basic family.

[]{#proof-round2-orthogonal--cesaro-polynomials-of-order-one}At the rational order $s=1$, one obtains
$$
 g_n(X)=\frac{X^{n+2}-(n+2)X+n+1}{(X-1)^2}.
$$
Its reciprocal is the first derivative of $1+X+\cdots+X^{n+1}$. For any $\epsilon>0$, all but $O(T^{1/3+\epsilon})$ indices $n\le T$ yield irreducible polynomials by [Borisov–Filaseta–Lam–Trifonov, Conjecture 1 and Theorem 1](https://doi.org/10.4064/aa-90-2-121-153). Uniform irreducibility is their published conjecture. The signed discriminant from [Filaseta–Moy, Lemma 3](https://arxiv.org/pdf/1803.02754) at $t=1$ is
$$
 (-1)^{n(n-1)/2}\,2(n+2)^{n-1}(n+1)^{n-2}.
$$
For even $n$ its positive square class is possible only when $2(n+2)$ is a square and $n\equiv0\bmod4$. For odd $n$ the conditions are that $2(n+1)$ is a square and $n\equiv1\bmod4$. Equivalently $n=2v^2-2$ or $2v^2-1$ with $v$ odd. Through degree 350 the group is $A_n$ at those degrees, $S_n$ at the other degrees except six, and $\mathrm{PGL}_2(5)$ in its degree-six action at six. The sextic is determined by an exact resolvent calculation in the accompanying verifier.


## The third basic Lommel family {#proof-round2-orthogonal--the-third-basic-lommel-family}


For Kim–Stanton's type $R_I$ polynomials the full degree-$n$ group is $S_n$ over $\overline{\mathbb Q}(c,q)$, and hence also over $\mathbb Q(c,q)$. The recurrence is
$$
 R_{j+1}=(X-b_j)R_j-Xa_jR_{j-1},\quad
 b_j=\frac{q^j}{1-cq^j},\quad
 a_j=\frac{cq^{2j-1}}{(1-cq^{j-1})(1-cq^j)},\quad R_0=1,\ R_{-1}=0.
$$
See [Kim–Stanton, Definition 2.4](https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf). For a fixed $n\ge1$ set $s=n-1,\ c=Aq^{-s},\ X=q^sZ/A$. Write $F_j$ for the reduction at $q=0$ of $(Aq^{-s})^jR_j(q^sZ/A)$. For $j<s$, the rescaled $b_j$ reduces to $-1$ and the rescaled $a_j$ to $1$ when $j\ge1$. Hence $F_j=1+Z+\cdots+Z^j$ through $j=s$. At $j=s$, the rescaled values are $A/(1-A)$ and $-A/(1-A)$, respectively, with the second unnecessary when $s=0$. The final recurrence gives
$$
 F_n=Z+Z^2+\cdots+Z^n-\frac{A}{1-A}.
$$
For $U(Z)=1+Z+\cdots+Z^n$, the critical points are the zeros of $[nZ^{n+1}-(n+1)Z^n+1]/(Z-1)^2$. They are simple because the derivative of the numerator is $n(n+1)Z^{n-1}(Z-1)$, and neither zero nor one is critical. At a critical point $z$, $U(z)=(n+1)z^n$. Equal critical values force equal $n$-th powers and then, by the critical equation, equal points. Thus all finite branch permutations of $U(Z)-T$ are transpositions. They generate the transitive monodromy of the polynomial cover, so the group is $S_n$. Here the branch parameter is $T=1/(1-A)$, a rational coordinate. Separable specialization finishes the proof. Good-prime certificates give $S_n$ for the concrete pair $(q,c)=(2,3)$ at every $1\le n\le350$.


## Bateman, Pasternack, Gram and Sylvester polynomials {#proof-round2-orthogonal--bateman-pasternack-gram-and-sylvester-polynomials}


[]{#proof-round2-orthogonal--bateman-s-fourier-transform-sequence}Two different sequences bear Bateman's name. The Fourier-transform sequence is
$$
 F_n^u(X)={}_3F_2\left(\begin{matrix}-n,n+1,(X+u+1)/2\\1,u+1\end{matrix};1\right).
$$
[]{#proof-round2-orthogonal--pasternack-s-free-parameter}The Bateman sequence has $u=0$. Pasternack introduced the free parameter. See [Koelink, (1.1), (1.3) and p. 893](https://arxiv.org/abs/math/9409230). By [DLMF 18.20.5](https://dlmf.nist.gov/18.20.E5), this is also the centered Gram, or discrete Chebyshev, polynomial $Q_n(-(X+u+1)/2;0,0,-u-1)$, in the rational continuation of its lattice-size parameter. The conventional finite lattice has $N=-u-1\ge n$. We take $u$ indeterminate or specialize to $u=0$ only after choosing its stated normalization. The monic recurrence from [DLMF 18.22.1–18.22.3](https://dlmf.nist.gov/18.22) is
$$
 H_{j+1}=XH_j+\frac{j^2(j^2-u^2)}{4j^2-1}H_{j-1},\qquad H_0=1,\ H_1=X.
$$
At $u=n$ the upper parameter $n+1$ cancels the lower one. Chu–Vandermonde gives $F_n^n(X)=(1-(X+n+1)/2)_n/n!$, a product of distinct rational linear factors. Hence the splitting field over $\mathbb Q(u)$ embeds in $\mathbb Q((u-n))$, has constant field $\mathbb Q$, and has equal arithmetic and geometric groups. [Carlitz, (10)](https://doi.org/10.4153/CJM-1957-021-9) identifies Touchard’s Bernoulli orthogonal polynomial as a nonzero rational multiple of $F_n^0(2X+1)$.

Parity bounds the group by $W_m$. For $2\le n\le350$, certificates give $W_m$ at $u=0$, and specialization then gives the same arithmetic group over $\mathbb Q(u)$. With $t=1/u$, $t^jH_j(X/t)$ reduces to monic Legendre, because its lower recurrence coefficient tends to $-j^2/(4j^2-1)$. Thus any proved group for the rational Legendre residual gives a lower bound in the same degree for this parameter family. An all-degree conclusion by this route retains the manuscript status of the corresponding all-degree Legendre group result.

[]{#proof-round2-orthogonal--bateman-s-terminating-sequence}Bateman's other sequence is $Z_n(X)={}_2F_2(-n,n+1;1,1;X)$, defined in [Cohl–Costas-Santos–Wakhare, §2, before (7)](https://doi.org/10.3390/sym10120758). Its coefficient of $X^j$ is $(-1)^j\binom nj\binom{n+j}{j}/j!$. If $n=p^e$ for an odd prime $p$, the Newton polygon of $n!Z_n$ is one segment with relatively prime width and height. Indeed its constant valuation is $v=(n-1)/(p-1)$, its leading coefficient $\pm\binom{2n}{n}$ is a unit by Lucas's theorem, and every interior coefficient has valuation at least $v-v_p(j!)>v(1-j/n)$. The strict inequality follows from $v_p(j!)=(j-s_p(j))/(p-1)$ and the digit sum $s_p(j)\ge1>j/n$. As $p\nmid v$, each local factor degree is a multiple of $n$, proving irreducibility. The finite certificates determine the groups in the tabulated range. For the basic deformation $\mathcal Z_n(Z;q)={}_2\phi_2(q^{-n},q^{n+1};q,q;q,q^n Z)$ in §3 of the same source, substituting $Z=-(1-q)X$ and reducing at $q=1$ gives $Z_n(X)$ term by term. Consequently every certified arithmetic $S_n$ or known irreducibility result for the classical member holds over $\mathbb Q(q)$ for the corresponding basic member.

[]{#proof-round2-orthogonal--sylvester-s-terminating-sequence}The Sylvester polynomials $\phi_n$ are given by
$$
 S_n(X)=n!\phi_n(X)=\sum_{j=0}^n\binom{n}{j}(X)_jX^{n-j}.
$$
Their generating function is $\sum S_n(X)t^n/n!=e^{Xt}(1-t)^{-X}$. For $n\ge2$, the linear coefficient of $S_n$ is $(n-1)!$, so exactly one factor $X$ occurs. If $n=p$ is an odd prime, then $S_p(X)/X\equiv2X^{p-1}-1\pmod p$. Frobenius carries a reduced root $x$ to $x/2$. Thus every orbit has length $\operatorname{ord}_p(2)$, and the residual is irreducible whenever 2 is a primitive root modulo $p$. The certificates yield $S_{n-1}$ for all $2\le n\le350$. For the defining terminating series see [Cohl–Costas-Santos–Wakhare, §2, between (7) and (8)](https://doi.org/10.3390/sym10120758).


## Borisov's abc-polynomials {#proof-round2-orthogonal--borisov-s-abc-polynomials}


Let $a=b+c$, with $b,c$ coprime positive integers and $a\ge3$, and set
$$
 f_{abc}(X)=\frac{bX^a-aX^b+c}{(X-1)^2},\qquad d=a-2.
$$
Interchanging $b,c$ takes the reciprocal. [Borisov, Theorems 3.4–3.10](https://people.math.binghamton.edu/borisov/documents/papers/abc.pdf) proves irreducibility for density one of the coprime triples, including all cases $c=2$ and all cases where $b,c>1$ are squarefree. Lemmas 2.1 and 2.4 give the absolute discriminant and the real root count. In the signed convention the discriminant is
$$
 D=(-1)^{\lfloor d/2\rfloor}\,2a^{a-3}b^{a-4}c^{a-4}.
$$
Hence the action is contained in $A_d$ exactly when $D$ is square.

Suppose first that $b>c\ge5$ are odd primes. At the prime $c$, the roots of $f$ reduce to two clusters, at zero and one. Indeed the numerator reduces to $bX^b(X-1)^c$. The values of $f$ at zero and one are $c$ and $abc/2$, both of valuation one. The monic normalization has unit leading coefficient. Its two clusters therefore have tame Eisenstein degrees $b$ and $c-2$, respectively. A power of inertia isolates the $b$-cycle. By Borisov's irreducibility the group is transitive, and $b>d/2$ implies primitivity as above. The cycle fixes $c-2\ge3$ points, so Jordan's theorem gives $A_d$. The exact group is $A_d$ or $S_d$ according to the signed square test. For instance $c=5$ and any prime $b>5$ with $b\equiv3\bmod4$ give $S_d$.

If $c=2$ and $b$ is an odd prime, use the reciprocal polynomial at the prime $b$. The two tame clusters there have lengths $2$ and $b-2$. Their coprimality gives an isolated transposition. The degree $b$ is prime, and the polynomial is irreducible by Borisov's Theorem 3.4. Its group is therefore $S_b$. For the sextics $(a,b,c)=(8,1,7),(8,3,5)$, exact resolvents in the accompanying script give $\mathrm{PGL}_2(5)$, strictly smaller than $S_6$ although the discriminants are nonsquares. The first is the Cesàro order-one exception. Among the 3,428 coprime triples with $3\le a\le150$ and $b\le c$, 3,376 groups are symmetric, 50 are alternating and these two are projective linear. Each case has a separate certificate.


## Basic Bateman and Pasternack polynomials in their algebraic coordinates {#proof-round2-orthogonal--basic-bateman-and-pasternack-polynomials-in-their-algebraic-coordinates}


Both basic Bateman families of [Cohl–Costas-Santos–Wakhare, §3](https://doi.org/10.3390/sym10120758) have geometric $S_n$ in every degree. In the ${}_2\phi_2$ family the polynomial variable is its argument $Z$. In the ${}_3\phi_2$ family it is $Y=q^{(1+z)/2}$. With the added free Pasternack parameter $A=q^u$, it is $Y=q^{(1+z+u)/2}$. A formula exponential in the analytic coordinate $z$ is polynomial in the indicated multiplicative coordinate.

Write $(q)_j=(q;q)_j$. In the first family the coefficient of $Z^j$ simplifies to
$$
 a_{n,j}=q^{j(j-1)}(q)_{n+j}/\big((q)_{n-j}(q)_j^3\big).
$$
At a primitive root of unity of order $s=n+k$, $1\le k\le n$, the valuation of this coefficient is zero for $j<k$ and one for $j\ge k$. In the second Bateman family the coefficient of the Newton basis element $(Y;q)_j$ is $q^{nj}(q^{-n};q)_j(q^{n+1};q)_j/(q)_j^3$. It has the same valuations. Every basis element has unit leading coefficient. In each case the reversed polynomial has an Eisenstein cluster of length $n-k+1$ at zero. Its other roots are simple for the values of $k$ used below.

Indeed the surviving ${}_2\phi_2$ series is, up to scaling $Z$, the same family in degree $d=k-1$: the two upper parameters interchange since $q^{n+1}=q^{-d}$, $q^{-n}=q^{d+1}$. In the Newton-basis case the reduced series is
$$
 V_k(Y;q)=\sum_{j=0}^{k-1}q^{-kj}
 \frac{(q^k;q)_j(q^{1-k};q)_j}{(q)_j^3}(Y;q)_j.
$$
To check separability one needs only degrees $d=0,1,2,3$. Only the latter two have discriminants to check. Clear denominators in each rational polynomial and let $D(q)$ be its discriminant. For a polynomial $D$ put $D^*(q)=q^{\deg D}D(1/q)$. The minimal polynomial of each root of unity of $D$ divides $\gcd(D,D^*)$. Exact Euclidean division gives the following list of cyclotomic indices occurring in that gcd. The verifier reproduces the four calculations directly from the displayed formulas.

| Reduced degree | Argument basis $Z^j$ | Newton basis $(Y;q)_j$ |
|---|---|---|
| 2 | 1, 2, 3 | 1, 3 |
| 3 | 1, 2, 3, 4, 5 | 1, 4, 5 |

The orders $s=n+k$ used in these checks exceed the indicated indices. If a reduction in the Newton basis has zero as a root in $Y$, make a constant translation before reversing so that the complementary leading coefficient is a unit. This can be done over the algebraically closed constant field and preserves its roots and their multiplicities. The cluster at infinity is independent of the translation.

Taking $k=1,2$ produces an $n$-cycle and an $(n-1)$-cycle, giving double transitivity and an odd element. For $n\ge5$, $k=4$ gives a cycle fixing exactly three points. [Jones, Theorem 1.2](https://arxiv.org/pdf/1209.5169) forces the group to contain $A_n$. For $n=4$, $k=3$ supplies a transposition. The cases $n\le3$ follow from the first two cycles alone. Hence the geometric group is $S_n$. In the Pasternack extension one denominator $(q)_j$ becomes $(Aq;q)_j$, with the same free polynomial coordinate $Y$. Specializing $A=1$ to the separable second Bateman polynomial immediately gives $S_n$ over $\overline{\mathbb Q}(A,q)$.

[]{#proof-round2-orthogonal--the-bivariate-rogers-szego-specialization}The basic Sylvester expression in the same source uses both $Z$ and $q^Z$. Marking $Y=q^Z$ as an independent coefficient parameter yields the ordinary polynomial
$$
 G_n(Z,Y;q)=\sum_{j=0}^n{n\brack j}_q(Y;q)_jZ^{n-j}.
$$
This is exactly $Z^n h_n(1/Z,Y/Z\mid q)$ for the bivariate Rogers–Szegő polynomials of [Chen–Saad–Sun, §1](https://doi.org/10.1088/1751-8113/40/23/005). The root variable therefore describes their restriction to a line through the origin with independent slope. For $Y=q^{-k}$, $0\le k<n$, the first surviving power is $Z^{n-k}$, and the original constant $(Y;q)_n$ has a simple zero in $Y$. The complementary degree-$k$ polynomial is separable: its coefficient indexed by $0\le j\le k$ has $q$-valuation $-kj+\binom j2$, as the Gaussian binomial has unit constant term. The strictly convex valuations give $k$ Newton edges of width one, so the roots have distinct valuations. The local argument gives all single cycle lengths $1,\ldots,n$ and hence geometric $S_n$. This statement concerns the ordinary polynomial in two independent coordinates before substituting the exponential relation $Y=q^Z$.


## Geometric groups of generic Askey families {#proof-round2-orthogonal--geometric-groups-of-generic-askey-families}


The geometric group of the generic degree-$n$ generalized Laguerre polynomial is $S_n$. At $\alpha=-k$, the factorization of $L_n^{(-k)}$ is a nonzero scalar times $X^kL_{n-k}^{(k)}(X)$, and $L_n^{(\alpha)}(0)=\binom{n+\alpha}{n}$ has a simple zero in $\alpha$. The complementary zeros are positive and simple by Laguerre orthogonality. The single cycles of the preceding local argument give $S_n$. See [DLMF 18.5.12](https://dlmf.nist.gov/18.5.E12). Generic Jacobi has the same geometric group by its fixed-sum line proved above. Charlier at $a=0$, in monic normalization, splits as a product of distinct rational linear factors. Its splitting field therefore embeds in $\mathbb Q((a))$ and has constant field $\mathbb Q$. Its geometric group equals the arithmetic $S_n$ already proved in this catalogue.

The fixed Meixner lines $\beta=1,2$ also have arithmetic and geometric group $S_n$. Indeed in monic normalization
$$
 F_n(X)=\sum_{j=0}^n\binom nj X^{\underline j}(\beta+j)_{n-j}
                 \bigl(-c/(1-c)\bigr)^{n-j}.
$$
At $c=0$ this is $X^{\underline n}$ with distinct rational roots. Hensel lifting embeds the splitting field over $\mathbb Q(c)$ in $\mathbb Q((c))$, where the algebraic constants are rational. Hence the arithmetic $S_n$ on either line, established in the discrete-family chapter, is already geometric.

The parameter limits of [Koekoek–Swarttouw, chapter 5](https://arxiv.org/abs/math/9602214) now give geometric groups in the symmetric-group rows of the generic Askey scheme. For clarity, the terminal limits in the classical scheme can retain a free Laguerre parameter. In Krawtchouk set $N=-\alpha-1,\ X=-pZ$, and send $p$ to infinity. In dual Hahn keep $\gamma=\alpha$ and send $N$ to infinity in $Y=NZ$. In continuous dual Hahn take $a=0,\ b=\alpha+1,\ c\to\infty,\ Y=cZ$. In Meixner–Pollaczek retain $2\lambda=\alpha+1$ and set $\lambda+ix=Z/(1-e^{-2i\phi})$. In Meixner put $\beta=\alpha+1,\ -x=Z/(1-1/c)$ as $c\to1$. Each terminating series then reduces to a nonzero multiple of $L_n^{(\alpha)}(Z)$. Hahn specializes to generic Jacobi, Wilson to continuous dual Hahn and Racah to dual Hahn. Continuous Hahn is a reparametrization of Hahn. The generalized Bessel polynomial is a rational reciprocal transform of the generalized Laguerre polynomial with parameter $1-2n-a$, so a free $a$ also gives geometric $S_n$. The earlier Charlier limit covers continuous big $q$-Hermite. A regular restriction to a separable geometric splitting cover embeds the target monodromy group. This proves $S_n$ throughout these generic coefficient fields. For Routh–Romanovski one may fix $N$ and keep $\nu$ free. Its Jacobi parameter sum is $-2N-2$, so the fixed-sum theorem gives $S_d$ in actual positive degree $d$, with the trivial group for a constant. The change $X\mapsto iX$ preserves the complex function-field action.

For generic Gegenbauer the parity residual has geometric $W_m$. Divide $C_n^{(\lambda)}(X)$ by its common parameter factor $(\lambda)_{\lceil n/2\rceil}$. For $j=1,\ldots,m$, put $k=n-j$. At $\lambda=-k$, the reciprocal symmetry of $(1-2Xt+t^2)^k$ identifies its coefficient of $t^n$ with $C_{2k-n}^{(-k)}(X)$. Its degree is $2k-n$. Its values at the endpoints are nonzero because $C_d^{(-k)}(1)=(-2k)_d/d!$ for $d=2k-n$. The Gegenbauer equation then precludes a repeated zero. The primitive leading coefficient in degree $n$ vanishes simply at $-k$, since $(\lambda)_n$ does and the common factor stays nonzero. Reversing the parity residual produces one cluster of size $2j$, as in the Lommel proof, hence $W_m$. The Rogers continuous $q$-ultraspherical limit of [Koekoek–Swarttouw, §5.10.1](https://arxiv.org/abs/math/9602214) gives the same geometric group.

Three one-parameter Hermite deformations require an additional constant-field check. Write their monic recurrence as $F_{j+1}=XF_j-\lambda_jF_{j-1}$. For continuous $q$-Hermite in $X=2x$, $\lambda_j=1-q^j$. The coefficients for discrete I and II are $q^{j-1}(1-q^j)$ and $q^{1-2j}(1-q^j)$, respectively. See [Koekoek–Swarttouw, §§3.26, 3.28 and 3.29](https://fa.ewi.tudelft.nl/~koekoek/documents/as98.pdf). Let $q\to\infty$ in the first two cases and $q\to0$ in the third. In the corresponding large quantity $q$ or $q^{-1}$, the leading magnitude of $\lambda_j$ has a positive exponent increasing strictly with $j$. Its leading coefficient is $-1,-1,+1$, respectively. The coefficient of $X^{n-2k}$ is $(-1)^k$ times the sum over matchings of $k$ nonconsecutive recurrence indices. The unique largest term uses $n-1,n-3,\ldots,n-2k+1$. The Newton polygon consequently has distinct edges of width two. After adjoining the square root of the local parameter, the residual binomial on each edge is proportional to $Z^2+1$ in the first two cases and $Z^2-1$ in the third. Hensel lifting puts every root in $\mathbb Q(i)((t))$ or in $\mathbb Q((t))$, respectively. At a rational $q\in(0,1)$ all roots are simple and real by the positive Jacobi recurrence, so its local splitting field at that point embeds in $\mathbb R((u))$. Thus the only possible quadratic constant $\mathbb Q(i)$ is excluded, and the signed arithmetic group has the same geometric group.

Finally, the leading $q$-term of ${n\brack j}_q$ is $q^{j(n-j)}$. At $q=\infty$, the Newton polygon of the Rogers–Szegő polynomial has width-one edges in every degree, each with a nonzero rational simple initial root. It splits completely in $\mathbb Q((1/q))$. The algebraic constant field is again $\mathbb Q$, proving equality of geometric and arithmetic groups. Inverting $q$ and rescaling the argument gives the same statement for Stieltjes–Wigert.


## Reading and replaying the finite certificates {#proof-round2-orthogonal--reading-and-replaying-the-finite-certificates}


For a recorded odd prime the verifier factors the polynomial in the indicated root coordinate modulo that prime, checks that the degree is preserved and checks squarefreeness. The factor degrees are the cycle lengths of a Frobenius permutation. A single full cycle or exact factorization over $\mathbb Q$ proves transitivity. Prime degree, an $(m-1)$-cycle or a prime cycle longer than $m/2$ then gives primitivity. Powers isolate a prime cycle whenever precisely one factor degree is divisible by its prime length and that degree equals the prime. A transposition in a primitive group yields $S_m$. A prime cycle fixing three or more roots yields $A_m$ by Jordan, followed by the signed discriminant test.

For a signed lift $f(X^2)$, write $L$ for the splitting field of $f$ and $m=\deg f$. If an irreducible modular factor of degree $d$ is $v(Y)$, a root is a square in $\mathbb F_{p^d}$ exactly when its norm $(-1)^dv(0)$ is a square in $\mathbb F_p$. Raising Frobenius to the least common multiple of the factor degrees leaves a pure sign vector. A nonsquare factor contributes its $d$ flips precisely when that power divided by $d$ is odd. Conjugates of a vector of weight strictly between zero and $m$, under the certified symmetric group on pairs, generate at least the even-weight subspace. An odd vector gives the full sign kernel. When necessary, the product $N$ of the roots of $f$ supplies the same test: the kernel has an odd vector exactly when $N$ is nonsquare in $L$. If the group of $f$ is $S_m$, the only quadratic subfield is generated by $\sqrt{\operatorname{disc} f}$. Comparing these rational square classes therefore decides the test. A degree-one folded polynomial needs only the rational square test.

All arithmetic certificates here are exact. The two exceptional sextics use SymPy's degree-six resolvent classifier. Rational affine, reciprocal, or opposite-pair coordinate changes are specified in the individual arguments. The degree lists cover all consecutive indices in their ranges, with constant residuals identified explicitly.
