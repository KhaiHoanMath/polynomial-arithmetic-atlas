# Iliev–Xu diagonal Hahn boundary: complete factorization and Galois groups

<span id="iliev-xu-diagonal-hahn-complete-groups-theorem"></span>

## The exact whole-family theorem

Let
\[
\mathcal R_n(x;n,n,y)=\sum_{k=0}^n
\frac{(-n)_k(-n-1)_k}{(-n)_k\,k!}
(-x)_k(-y+k)_{n-k},\qquad n\ge1,
\]
with the finite-sum cancellations understood in the usual terminating sense. Equivalently, and more conveniently,
\[
(n-y)\mathcal R_n(x;n,n,y)
=(x-y)_{n+1}-(x-n)_{n+1}.
\]
Write \(m=\lfloor n/2\rfloor\) and \(W_m=C_2^m\rtimes S_m\), with \(W_0=1\).

**Theorem.** For every even \(n=2m\ge2\), \(\mathcal R_n(x;n,n,y)\) is absolutely irreducible in the two variables \(x,y\), and its exact Galois group over both \(\mathbb Q(y)\) and \(\mathbb C(y)\) is \(W_m\), in its natural action on \(2m\) roots. For every odd \(n=2m+1\ge3\), its complete factorization consists of the forced linear factor \(2x-y\) and one absolutely irreducible factor of degree \(2m\); the latter and the whole polynomial have exact Galois group \(W_m\) over both base fields. The algebraic constant field of the splitting field over \(\mathbb Q(y)\) is exactly \(\mathbb Q\). For \(n=1\), \(\mathcal R_1=2x-y\) and the group is trivial. If the degree-zero convention is included, \(\mathcal R_0=1\), also with trivial group.

The parameters satisfy \(\ell_1=\ell_2=n\). This is the diagonal boundary of Iliev–Xu Conjecture 4.5; the broader conjecture with arbitrary \(\ell_1,\ell_2\) remains outside this theorem.

The proof below is self-contained apart from standard elementary facts about smooth plane curves, polynomial decomposition, and unramified specialization. In particular, it does not infer a specialized Galois group from a generic higher-parameter theorem.

## 1. Centered factorial coordinates

Set
\[
N=n+1,\quad g_N(t)=\prod_{j=0}^{N-1}\left(t-j+\frac{N-1}{2}\right),
\quad z=x-\frac y2,\quad d=\frac{n-y}{2}.
\]
Then
\[
\mathcal R_n(x;n,n,y)=D_n(z,d):=
\frac{g_N(z+d)-g_N(z-d)}{2d}.
\]
The numerator vanishes at \(d=0\), so this is a polynomial. Since \(g_N(-t)=(-1)^N g_N(t)\), there is a polynomial \(H_n(w,s)\) such that
\[
D_n(z,d)=z^\epsilon H_n(z^2,d^2),\qquad
\epsilon=n\bmod2.
\]
The polynomial \(H_n\) has degree \(m\) in \(w\) and total degree \(m\). We divide it by its nonzero rational leading coefficient to make it monic in \(w\), and continue to write \(H_n\) for this normalization. The notation \(\doteq\) below means equality up to a nonzero rational scalar; after normalization the identity is \(D_n\doteq z^\epsilon H_n(z^2,d^2)\).

The linear change between \(d\) and \(y\), and the translation between \(z\) and \(x\), preserve the relevant splitting fields. Thus it suffices to prove the stated groups over \(\mathbb Q(d)\) and \(\mathbb C(d)\).

## 2. Absolute irreducibility and smoothness

From this section onward assume \(n\ge2\), so \(m\ge1\). The already stated case \(n=1\) has a unit residual and needs no curve argument.

We first prove smoothness and absolute irreducibility of the residual curve; the smoothness statement is also needed for the group calculation.

For \(F_N(t)=\prod_{j=0}^{N-1}(t-j)\), Rolle's theorem gives one simple critical point in each interval \((j,j+1)\). If \(M_j\) is the maximum of \(|F_N|\) on that interval, reflection gives \(M_j=M_{N-2-j}\). Also
\[
\frac{|F_N(t+1)|}{|F_N(t)|}=\frac{t+1}{N-1-t}<1
\qquad\left(t<\frac{N-2}{2}\right).
\]
Applying this at a maximizer on the next interval gives
\[
M_0>M_1>\cdots>M_{\lfloor(N-2)/2\rfloor}.
\]
For odd \(N\), the centered polynomial \(g_N\) is odd, so reflected critical values have opposite signs. The strict inequalities show that all critical values of \(g_N\) are distinct.

For even \(N=2h\), write
\[
g_N(t)=h_h(t^2),\qquad
h_h(T)=\prod_{j=1}^{h}\left(T-(j-\tfrac12)^2\right).
\]
The critical points of \(h_h\) are simple, positive, and real, and their critical values are distinct by the same comparison. The central value \(h_h(0)\) has smaller absolute value than every critical value; hence it is not a critical value. Moreover
\[
\frac{h_h'(0)}{h_h(0)}=-\sum_{j=1}^{h}(j-\tfrac12)^{-2}\ne0.
\]

For odd \(N\), the curve
\[
\frac{g_N(U)-g_N(V)}{U-V}=0
\]
is smooth. Away from the diagonal, a singularity would give two critical points of \(g_N\) with the same critical value. On the diagonal, the gradient is \((g_N''(U)/2,g_N''(U)/2)\), nonzero at every zero. At infinity, the leading form \((U^N-V^N)/(U-V)\) has distinct projective roots.

For even \(N\), remove both forced diagonal factors and consider
\[
\frac{h_h(U^2)-h_h(V^2)}{U^2-V^2}=0.
\]
Off \(U^2=V^2\), a singularity would require
\[
U h_h'(U^2)=V h_h'(V^2)=0,\qquad h_h(U^2)=h_h(V^2),
\]
contradicting either distinct critical values or the fact that \(h_h(0)\) is not critical. On \(U^2=V^2=T\), a zero has \(T\ne0\) and \(h_h''(T)\ne0\), and the gradient is \((U h_h''(T),V h_h''(T))\ne0\). The origin is not on the curve. Again the leading form \((U^N-V^N)/(U^2-V^2)\) has distinct projective roots at infinity.

Thus, after \(U=z+d,V=z-d\), the residual polynomial \(D_n/z^\epsilon\) defines a smooth projective plane curve. A smooth projective plane curve is absolutely irreducible: two different positive-degree components would meet by Bézout and give a singular point, and a repeated component is also singular.

The folded curve \(H_n(w,s)=0\) is smooth as well. Its homogeneous equation pulls back under
\[
[Z:D:T]\longmapsto[Z^2:D^2:T^2]
\]
to the homogeneous equation of the residual curve. Any singular point of the folded curve would therefore have a singular preimage. It is absolutely irreducible, because a factorization of \(H_n\) would pull back to a factorization of the already irreducible residual polynomial.

Finally, the folded curve meets the line at infinity transversely at the \(m\) distinct points with slopes
\[
c_j=-\cot^2(\pi j/N),\qquad1\le j\le m.
\]
These come directly from \((z+d)^N=(z-d)^N\), with the two forced diagonal factors removed when necessary. In particular, all \(c_j\) are finite and nonzero, and each branch has
\[
w=c_js+O(1).
\]

## 3. A smooth-plane projection lemma

The following projection lemma applies to the fixed-difference parameter direction used here.

**Lemma.** Let \(k\) be algebraically closed of characteristic zero. Let \(F(w,s)\in k[w,s]\) be monic of degree \(m\) in \(w\), of total degree \(m\), and define a smooth projective plane curve \(C\). Suppose its highest homogeneous part has \(m\) distinct finite slopes at infinity. If the projection \(s:C\to\mathbb P^1\) is imprimitive, then
\[
F(w,s)=Q(f(w,s),s)
\]
for polynomials \(f\in k[w,s]\), \(Q\in k[T,s]\), with \(f\) monic in \(w\) of degree \(a>1\), \(Q\) monic in \(T\) of degree \(b>1\), \(ab=m\), \(\deg f\le a\), and
\[
Q(T,s)=T^b+q_1(s)T^{b-1}+\cdots+q_b(s),\qquad \deg q_j\le aj.
\]
Consequently the univariate leading polynomial \(F_m(w,1)\) is decomposable.

**Proof.** Put \(K=k(s)\), \(L=k(C)=K(w)\). Imprimitivity is equivalent to a proper intermediate field \(K\subsetneq E\subsetneq L\). Write \([L:E]=a\), \([E:K]=b\).

Let \(D_\infty\) be the divisor cut out by the line at infinity. It consists of \(m\) distinct points, and \(s\) and all conjugate roots \(w_i\) have poles of order at most one there. More explicitly, with \(t=1/s\) and \(v=tw\), the polynomial \(t^mF(v/t,1/t)\) has \(m\) simple roots at \(t=0\). Hensel lifting puts every root in \(k[[t]]\), so every \(w_i=c_i/t+O(1)\) lies in \(k((t))\). Thus the normal closure is unramified at infinity, and all infinite valuations below use the normalization \(v(t)=1\). For \(1\le r<a\), take the block trace
\[
T_r=\operatorname{Tr}_{L/E}(w^r)\in E.
\]
All conjugate roots are integral over \(k[s]\), so \(T_r\) is regular away from infinity. At every extension of an infinite valuation to a normal closure, each conjugate \(w_i\) has valuation at least \(-1\), hence every conjugate block trace has valuation at least \(-r\). Thus \(T_r\), viewed on \(C\), has pole divisor bounded by \(rD_\infty\).

The complete linear system of \(rD_\infty\) consists of restrictions of polynomials of total degree at most \(r\). This is the usual projective normality of a smooth plane curve; it also follows from the restriction sequence and \(H^1(\mathbb P^2,\mathcal O(r-m))=0\). Therefore \(T_r=P_r(w,s)\) for a polynomial of total degree at most \(r<a\). If \(P_r\) has positive degree in \(w\), then \(P_r(W,s)-T_r\in E[W]\) is a nonzero polynomial of degree less than \(a\) having \(w\) as a root, contrary to \([L:E]=a\). Hence \(T_r\in k[s]\), with degree at most \(r\).

Newton's identities now show that the minimal polynomial of \(w\) over \(E\) is
\[
W^a+c_1(s)W^{a-1}+\cdots+c_{a-1}(s)W+c_a,
\]
where \(c_j(s)\in k[s]\), \(\deg c_j\le j\), and \(c_a\in E\). Let
\[
f(w,s)=w^a+c_1(s)w^{a-1}+\cdots+c_{a-1}(s)w=-c_a.
\]
Then \(K(f)\subset E\), while the displayed degree-\(a\) equation gives \([L:K(f)]\le a\). Since \([L:E]=a\), equality holds and \(E=K(f)\).

Let \(Q(T,s)\) be the minimal polynomial of \(f\) over \(K\). Its conjugates are the values of \(f\) on the blocks. They are integral over \(k[s]\) and have pole order at most \(a\) at infinity, so the coefficients \(q_j\) lie in \(k[s]\) and have degrees at most \(aj\). Both \(F\) and \(Q(f,s)\) are monic of degree \(ab=m\) in \(w\), and both vanish on the curve, so they are equal.

Let \(f_a\) be the degree-\(a\) homogeneous part of \(f\), and let \(\lambda_j\) be the coefficient of \(s^{aj}\) in \(q_j\), including zero when that degree is absent. Taking the degree-\(m\) homogeneous part gives
\[
F_m(w,1)=A(f_a(w,1)),\qquad
A(T)=T^b+\lambda_1T^{b-1}+\cdots+\lambda_b.
\]
The two degrees are \(a,b>1\). This is a genuine polynomial decomposition. ∎

## 4. Indecomposability of both leading binomial polynomials

We use a simple general observation. If a polynomial \(P\) has simple critical points and \(P=A\circ B\), then each critical point \(c\) of \(A\) has \(\deg B\) distinct preimages under \(B\), all critical points of \(P\) with the same critical value. Indeed, if \(B(t)-c\) has a zero of multiplicity \(e\) and \(A'\) has multiplicity \(r\ge1\) at \(c\), then \(P'\) has multiplicity \(e(r+1)-1\) there. Simplicity forces \(e=r=1\).

### 4.1. Odd N=2m+1 (even original n)

The leading polynomial, up to scalar, is
\[
q_N(t)=\sum_{k=0}^{m}\binom N{2k}t^k.
\]
It has distinct negative roots. On putting \(t=-\tan^2\theta\), \(0<\theta<\pi/2\),
\[
q_N(-\tan^2\theta)=\frac{\cos(N\theta)}{\cos^N\theta}.
\]
Its critical points occur exactly at
\[
\theta=\frac{k\pi}{N-1},\qquad k=1,\ldots,m-1,
\]
and the corresponding critical values are
\[
(-1)^k\cos^{1-N}\!\left(\frac{k\pi}{N-1}\right).
\]
Their absolute values are strictly increasing, so all critical values are distinct. The observation above rules out every nontrivial composition. Thus \(q_N\) is indecomposable.

### 4.2. Even N=2m+2 (odd original n)

The leading polynomial is
\[
p_m(t)=\sum_{k=0}^{m}\binom{2m+2}{2k+1}t^k.
\]
Its \(m\) roots are distinct and negative. Rolle's theorem gives \(m-1\) distinct negative critical points, exhausting the derivative. For \(t=-\tan^2\theta\),
\[
p_m(t)=\frac{\sin(N\theta)}{\sin\theta\cos^{N-1}\theta}.
\]
At a critical point the logarithmic derivative gives
\[
N\cot(N\theta)=\cot\theta-(N-1)\tan\theta.
\]
Writing \(u=\sin^2\theta\), one obtains
\[
|p_m(t)|^2=\frac{N^2(1-u)^{2-N}}{1+N(N-2)u}.
\]
The logarithmic derivative of the right side is
\[
\frac{(N-2)(N-1)(Nu-1)}{(1-u)(1+N(N-2)u)}.
\]
It is strictly negative for \(u<1/N\) and strictly positive for \(u>1/N\). Consequently a fixed absolute critical value occurs at at most two critical points, and in particular any critical value occurs at most twice.

If \(p_m=A\circ B\) were a nontrivial composition, the observation at the start of this section would force \(\deg B\le2\). Hence \(\deg B=2\), and \(m\) is even. Degrees \(m=1,2\) are immediate, so suppose \(m\ge4\) is even.

Divide \(p_m\) by its leading coefficient \(N\) to make it monic, and translate
\[
t=X-\frac{2m+1}{3}
\]
to kill the degree-\(m-1\) term. Direct expansion of its first four coefficients (including the leading coefficient) gives the coefficient of \(X^{m-3}\):
\[
\frac{8m(m-2)(m-1)(m+2)(2m+1)(4m+5)}{2835},
\]
which is nonzero. A polynomial with a right quadratic compositional factor becomes even after its unique centering translation, so this nonzero odd-degree term is impossible. Thus \(p_m\) is indecomposable for every \(m\).

By the smooth-plane lemma, both projections \(H_n(w,s)=0\to\mathbb P^1_s\) are primitive. Therefore their geometric Galois groups are primitive subgroups of \(S_m\).

## 5. A rational split fiber and a uniform isolated transposition

### Constant field and arithmetic/geometric equality

The centered finite-difference identity is
\[
D_n(z,1/2)=(n+1)g_n(z).
\]
Thus \(H_n(w,1/4)\) has distinct rational roots: the squares of positive half-integers for even \(n\), and the squares of positive integers for odd \(n\). Every root has a unique power-series lift in \(\mathbb Q[[s-1/4]]\). Hence the splitting field of \(H_n\) over \(\mathbb Q(s)\) embeds in \(\mathbb Q((s-1/4))\), and its algebraic constant field is exactly \(\mathbb Q\). Its arithmetic and geometric Galois groups coincide.

### The d=3 fiber

Assume \(m\ge2\), so \(N\ge5\). Define
\[
B_N(w)=w^2+\frac{5(N^2-7)}6w+
\frac{3N^4-70N^2+259}{48}.
\]
The overlapping shifted factorial grids at \(d=3\) give, up to a nonzero rational scalar,
\[
H_n(w,9)=
\begin{cases}
B_N(w),&n=4,\\
w\displaystyle\prod_{j=1}^{m-3}(w-j^2)\,B_N(w),&n=2m\ge6,\\
\displaystyle\prod_{j=0}^{m-3}(w-(j+\tfrac12)^2)\,B_N(w),&n=2m+1\ge5.
\end{cases}
\]
An empty product is 1. To verify the identity for \(N\ge6\), factor the common part \(g_{N-6}(z)\) and put
\[
A(z)=\prod_{r=0}^5\left(z+\frac{N-5}{2}+r\right)=g_6(z+N/2).
\]
Then
\[
D_n(z,3)=\frac{g_{N-6}(z)(A(z)-A(-z))}{6}
=N z\,g_{N-6}(z)B_N(z^2).
\]
The case \(N=5\) is a direct substitution.

The quadratic discriminant is
\[
\operatorname{disc}B_N=\frac{\mathcal D(N)}9,
\qquad\mathcal D(N)=4N^4-35N^2+112.
\]
For every \(N\ge5\),
\[
(2N^2-9)^2<\mathcal D(N)<(2N^2-8)^2.
\]
The first difference is \(N^2+31>0\), and the second is \(3N^2-48>0\). Thus \(\mathcal D(N)\) is not a square. The quadratic is irreducible over \(\mathbb Q\), and all other roots of the fiber are distinct rational numbers. The fiber is separable, and its Galois involution swaps exactly two roots.

Unramified specialization embeds this transposition into the arithmetic generic group, hence into the geometric group by the constant-field argument. A primitive subgroup containing a transposition is \(S_m\). We have proved
\[
\operatorname{Gal}(H_n/\mathbb Q(s))=
\operatorname{Gal}(H_n/\mathbb C(s))=S_m
\]
for every \(m\ge1\), including the trivial \(m=1\) case.

### The base change s=d²

At \(s=0\), the folded polynomial comes from \(g_N'(z)/z^\epsilon\). The roots of \(g_N'\) are simple and interlace the real roots of \(g_N\); after folding and removing the forced zero when necessary, the folded roots are still simple. Thus its splitting field over \(\mathbb C(s)\) is unramified at \(s=0\).

The quadratic extension \(\mathbb C(d)/\mathbb C(s)\), \(d^2=s\), is ramified there. It cannot lie in the folded splitting field, so the fields are linearly disjoint over \(\mathbb C(s)\). The folded group therefore remains \(S_m\) over \(\mathbb C(d)\), and also over \(\mathbb Q(d)\).

## 6. The entire sign kernel

The roots of the residual polynomial in \(z\) occur as \(\pm\sqrt{w_i}\). Its geometric Galois group is consequently a subgroup of
\[
C_2^m\rtimes S_m
\]
which surjects onto \(S_m\). We produce a local inertia element flipping exactly one pair. Conjugation by the transitive quotient then gives all \(m\) individual sign flips, and therefore the full kernel \(C_2^m\).

### Even n=2m

Take \(d=m\). The polynomial
\[
g_{2m+1}(z+m)=zQ(z),\qquad Q(z)=\prod_{r=1}^{2m}(z+r),
\]
gives
\[
g(z+m)-g(z-m)=z(Q(z)-Q(-z)).
\]
For \(t>0\), the argument
\[
\arg Q(it)=\sum_{r=1}^{2m}\arctan(t/r)
\]
increases strictly from 0 to \(m\pi\). Hence the odd part of \(Q\) has a simple zero at 0 and exactly \(m-1\) simple nonzero imaginary conjugate pairs. The folded fiber has a simple root at \(w=0\), with every other root distinct and negative.

Also
\[
H_n(0,s)\doteq\prod_{j=1}^{m}(s-j^2),
\]
where \(\doteq\) means equality up to a nonzero constant. Its zero at \(s=m^2\) is simple. Locally near \(d=m\), the unique small root satisfies
\[
w=c(d-m)+\cdots,\qquad c\ne0.
\]
Thus \(z^2=w\) is simply ramified, while all other root pairs are unramified. Inertia flips exactly this pair.

### Odd n=2m+1

Let \(r\) be the largest positive critical point of the even polynomial \(g_{2m+2}\). It lies between the largest two roots. Therefore
\[
g_{2m+2}(z+r)=(z-a)\prod_{j=1}^{2m+1}(z+a_j),\qquad a,a_j>0.
\]
The equation \(g'(r)=0\) says
\[
\frac1a=\sum_{j=1}^{2m+1}\frac1{a_j},
\]
so \(a<a_j\) for every \(j\). Relative to the constant argument at zero, the argument at \(z=it\) is
\[
\theta(t)=\sum_j\arctan(t/a_j)-\arctan(t/a).
\]
For \(t>0\),
\[
\theta'(t)=\sum_j\frac{1/a_j}{1+t^2/a_j^2}
-\frac{1/a}{1+t^2/a^2}>0,
\]
because \(a_j>a\) and the reciprocal sum is \(1/a\). The function increases from 0 to \(m\pi\). Its zero at the origin has order exactly three, since
\[
\theta(t)=\frac{a^{-3}-\sum_j a_j^{-3}}3t^3+O(t^5)
\]
and the displayed coefficient is positive.

Thus the odd part of \(g(z+r)\) has a triple zero at 0 and \(m-1\) distinct simple nonzero imaginary pairs. After removing the forced factor \(z\), the residual folded fiber has a simple root \(w=0\), and all other roots are distinct and negative.

Here
\[
H_n(0,d^2)\doteq\frac{g'_{2m+2}(d)}d.
\]
The critical point \(r\ne0\) is simple, so this expression has a simple zero at \(d=r\). Again \(w=c(d-r)+\cdots\), with \(c\ne0\), produces precisely one sign flip.

The geometric group is therefore \(W_m\) in both parities. The arithmetic group embeds in the same \(W_m\) and contains the geometric group, so it is also exactly \(W_m\). Together with §2 and the explicitly forced linear factor, this completes the theorem.

## Sources and provenance

- P. Iliev and Y. Xu, *Hahn polynomials for hypergeometric distribution*, Advances in Applied Mathematics **139** (2022), 102364, Conjecture 4.5: <https://doi.org/10.1016/j.aam.2022.102364>, <https://arxiv.org/abs/2012.12168>.
- The Atlas's [diagonal boundary proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/iliev-xu-diagonal-boundary.html) is the source of the irreducibility argument. Section 2 includes that argument and establishes the smoothness needed here.
- The group proof combines the smooth-plane block-trace lemma, the binomial leading-polynomial analysis, a rational split fiber, the uniform quadratic specialization, and isolated sign inertia. These arguments are included in full above.
