# Carlitz q-Eulerian polynomials: exact simultaneous-power groups

<span id="carlitz-coordinate-power-groups-theorem"></span>

## 1. Family and notation

Put
\[
C_n(T,q)=\sum_{\pi\in S_n}T^{\operatorname{des}(\pi)}q^{\operatorname{maj}(\pi)},\qquad
R_n(T,q)=\begin{cases}C_n(T,q),&n\text{ odd},\\C_n(T,q)/(1+q^{n/2}T),&n\text{ even}.\end{cases}
\]
Fix \(n\ge3\), \(a,b\ge1\), and put \(m=\lfloor(n-1)/2\rfloor\). We determine the entire permutation group of \(R_n(X^a,Q^b)\), geometrically over \(\mathbb C(Q)\) and arithmetically over \(\mathbb Q(Q)\). The theorem covers every simultaneous coordinate power and every boundary index. The broader catalogue record also records irreducibility under arbitrary dominant monomial maps mixing the two coordinates; a complete Galois-group classification for those more general maps is not supplied here. Accordingly this theorem is presented as an additional complete coordinate-power family, with the broader mixed-monomial statement retaining its separate scope.

The baseline theorem gives
\[
\operatorname{Gal}(R_n(T,q)/\mathbb C(q))
=\operatorname{Gal}(R_n(T,q)/\mathbb Q(q))
=W_m=C_2\wr S_m.
\]
Its roots are paired by \(T\mapsto q^{-n}/T\), and all roots have distinct expansions
\[
T_j=-\frac{j}{n-j}q^{-j}+O(q^{1-j}),\qquad 1\le j\le n-1,
\]
with \(j=n/2\) omitted for even \(n\). In particular its splitting field is unramified, and in fact split, at \(q=0\). Thus its group is unchanged after every substitution \(q=Q^b\): its intersection with the cyclic cover \(\mathbb C(Q)/\mathbb C(q)\) is trivial, since every nontrivial subextension of that cover is ramified at zero.

For even \(n=2k\), set
\[
m=k-1,\qquad h_0=\frac{k(k-1)}2,\qquad
B_k=\binom{2k-1}{k},\qquad d_n=(-1)^{k-1}B_k.
\]
The letter \(h_0\) is an integer; a separate letter \(c\) below records a cyclotomic automorphism.

## 2. The exact residual group as explicit permutations

Label the \(2ma\) roots by
\[
(i,\delta,j),\qquad 1\le i\le m,\quad \delta\in\{0,1\},\quad j\in\mathbb Z/a\mathbb Z.
\]
The formulas below describe a finite set of permutations, closed under composition, and every permutation displayed occurs. Thus they determine the exact group, without an unresolved auxiliary monodromy calculation.

### Geometric group

Choose independently \(\pi\in S_m\), \(\epsilon_i\in\{0,1\}\), and residues \(u_1,\ldots,u_m,v\pmod a\), subject only to the following restriction when both \(n\) and \(a\) are even:
\[
\boxed{\sum_i u_i+b h_0v\equiv\sum_i\epsilon_i\pmod2.}\tag{2.1}
\]
If either \(n\) or \(a\) is odd, there is no restriction. The group is the image of these tuples under
\[
\begin{aligned}
(i,0,j)&\longmapsto(\pi(i),\epsilon_i,j+u_i),\\
(i,1,j)&\longmapsto(\pi(i),1-\epsilon_i,j-u_i-bnv).
\end{aligned}\tag{2.2}
\]
Repeated tuples may define the same permutation; taking the image is part of the statement, and the kernel and order are given below.

Write \(g=\gcd(a,bn)\), \(e=a/g\). Its order is
\[
|G_{n,a,b}^{\rm geom}|=
\begin{cases}
2^m m!\,a^m e,& n\text{ or }a\text{ odd},\\
2^m m!\,a^m e,&n,a\text{ even and }b h_0e\text{ odd},\\
2^{m-1}m!\,a^m e,&n,a\text{ even and }b h_0e\text{ even}.
\end{cases}\tag{2.3}
\]
The action is transitive except exactly when \(n=4\) and \(a,b\) are both even. In that case it has exactly two orbits, each of size \(a\). The complete geometric factorization is
\[
R_4(X^a,Q^b)=
\prod_{\varepsilon=\pm1}
\left(Q^{2b}X^a+
\varepsilon\sqrt{-3}\,Q^{b/2}(1+Q^b)X^{a/2}-1\right).
\tag{2.3a}
\]
Each displayed degree-\(a\) factor is irreducible over \(\mathbb C(Q)\). The identity follows from
\(R_4(T,q)=q^4T^2+q(3+4q+3q^2)T+1\).

### Arithmetic group

If \(n\) or \(a\) is odd, choose any \(c\in(\mathbb Z/a\mathbb Z)^\times\); there is no parity condition. Replace the two occurrences of \(j\) on the right side of (2.2) by \(cj\).

If \(n,a\) are even, put
\[
K_a=\mathbb Q(\zeta_a,\sqrt{d_n}).
\]
Choose a pair \((c,\tau)\) which occurs in \(\operatorname{Gal}(K_a/\mathbb Q)\), where
\[
\zeta_a\mapsto\zeta_a^c,\qquad \sqrt{d_n}\mapsto(-1)^\tau\sqrt{d_n},\qquad \tau\in\{0,1\}.
\]
Use all \(\pi,\epsilon,u,v\) satisfying
\[
\boxed{\sum_i u_i+b h_0v\equiv\sum_i\epsilon_i+\tau\pmod2,}\tag{2.4}
\]
and the permutations
\[
\begin{aligned}
(i,0,j)&\longmapsto(\pi(i),\epsilon_i,cj+u_i),\\
(i,1,j)&\longmapsto(\pi(i),1-\epsilon_i,cj-u_i-bnv).
\end{aligned}\tag{2.5}
\]
This image is the exact arithmetic group.

The allowed \((c,\tau)\) are entirely explicit. If \(D_n\) is the fundamental discriminant of \(\mathbb Q(\sqrt{d_n})\), then when \(|D_n|\mid a\), one must take \((-1)^\tau=(D_n/c)\), the Kronecker symbol. Otherwise the two choices of \(\tau\) are independent of \(c\). Thus no number-field Galois problem remains in this prescription.

The constant field of the residual splitting field is \(\mathbb Q(\zeta_a)\) unless \(n,a\) are even and \(b h_0e\) is even; in that latter case it is
\[
\mathbb Q(\zeta_a,\sqrt{d_n}).\tag{2.6}
\]
This formula includes the possibility that the quadratic field is already cyclotomic. The arithmetic order is the geometric order times the degree of the displayed constant field over \(\mathbb Q\).

Every residual is irreducible over \(\mathbb Q(Q)\). Outside (2.3a), geometric transitivity already proves this. In (2.3a), the two geometric factors are exchanged by the nontrivial automorphism of \(\mathbb Q(\sqrt{-3})/\mathbb Q\), so their product remains arithmetically irreducible.

## 3. The raw even polynomial, including its binomial factor

For even \(n=2k\), the original polynomial is
\[
C_n(X^a,Q^b)=(1+Q^{bk}X^a)R_n(X^a,Q^b).
\]
For its complete irreducible factorization, put \(g_*=\gcd(a,bk)\). The binomial factor has the arithmetic factorization
\[
1+Q^{bk}X^a=
\prod_{d\mid2g_*,\ d\nmid g_*}
\Phi_d\!\left(Q^{bk/g_*}X^{a/g_*}\right).
\]
Every factor in this product is irreducible over \(\mathbb Q(Q)\), since the exponent vector \((a/g_*,bk/g_*)\) is primitive. Geometrically its factors are
\(Q^{bk/g_*}X^{a/g_*}-\eta\), with \(\eta^{g_*}=-1\).
Combine these with the irreducible residual, or with (2.3a) over complex constants. The factors are distinct: the omitted central Carlitz root is simple over the generic parameter field.

The following also determines the joint splitting field, including any intersection between the binomial and residual fields.

Use the same residual labels and add binomial labels \(j\in\mathbb Z/a\mathbb Z\). In the arithmetic prescription replace \(K_a\) by
\[
K_{2a}=\begin{cases}\mathbb Q(\zeta_{2a}),&a\text{ odd},\\
\mathbb Q(\zeta_{2a},\sqrt{d_n}),&a\text{ even}.
\end{cases}
\]
Choose \(c\) as a unit modulo \(2a\), and, for even \(a\), the compatible quadratic action \(\tau\). Keep (2.4) when \(a\) is even. Keep (2.5) on the residual roots, reducing \(c\) modulo \(a\), and add
\[
\boxed{j\longmapsto cj+\frac{c-1}{2}-bk v\pmod a.}\tag{3.1}
\]
The image of all these permutations is the exact arithmetic group of the raw polynomial. The geometric group is obtained by setting \(c=1\), \(\tau=0\). This gives a complete and finite permutation description even when the binomial field meets the residual field nontrivially.

At \(n=2\), only the binomial \(1+Q^bX^a\) remains. Put \(g_0=\gcd(a,b)\), \(e_0=a/g_0\), and \(M_0=\operatorname{lcm}(a,2g_0)\). Its complete factorization over \(\mathbb Q(Q)\) is
\[
\prod_{d\mid2g_0,\ d\nmid g_0}
\Phi_d\bigl(Q^{b/g_0}X^{a/g_0}\bigr),
\]
and every displayed factor is irreducible. Its splitting field has constant field \(\mathbb Q(\zeta_{M_0})\), geometric group \(C_{e_0}\), and arithmetic group of order \(e_0\varphi(M_0)\). Explicitly, on its \(a\) root labels the arithmetic group consists of
\[
j\longmapsto cj+t\pmod a,
\qquad c\in(\mathbb Z/M_0\mathbb Z)^\times,
\qquad 2t+1\equiv c\pmod{2g_0}.
\]
To verify this, choose \(\beta^a=-Q^{-b}\), so that \(\beta^{e_0}=\zeta_{2g_0}Q^{-b/g_0}\). Applying an automorphism to this relation gives exactly the displayed congruence; the primitive exponent vector gives degree \(e_0\) over the constant field. At \(n=0,1\), the polynomial is the unit. These cases need no Carlitz baseline theorem.

## 4. The central evaluation and the sole even-index square relation

The partial-fraction form of the Carlitz generating identity is
\[
\frac{C_n(T,q)}{(T;q)_{n+1}}
=\frac1{(1-q)^n}\sum_{j=0}^n
\frac{(-1)^j\binom nj q^j}{1-Tq^j}.
\]
Set \(n=2k\), \(T=q^{-k}\). After multiplying by \((T;q)_{2k+1}\), every summand except \(j=k\) vanishes. Pairing factors \(1-q^j\) and \(1-q^{-j}\) gives
\[
\boxed{C_{2k}(q^{-k},q)=\binom{2k}{k}
q^{-h_0}[k]_q!^2.}\tag{4.1}
\]
Here \([k]_q!=\prod_{j=1}^k(1-q^j)/(1-q)\).

Choose roots \(T_1,\ldots,T_m\), one from each reciprocal pair, and put \(v_i=q^kT_i\). Thus the complete roots in the normalized variable are \(v_i,v_i^{-1}\). At the normalized value one, factorization of the monic reciprocal residual gives
\[
R_{2k}(q^{-k},q)=\prod_i(1-v_i)(1-v_i^{-1})
=(-1)^m\frac{\prod_i(v_i-1)^2}{\prod_i v_i}.
\]
Combining this with (4.1) yields the exact identity in the baseline splitting field
\[
\boxed{\left(\prod_iT_i\right)q^{h_0}=d_n s^2,\qquad
s=\frac{\prod_i(q^kT_i-1)}{B_k[k]_q!}.}\tag{4.2}
\]
Pair permutations fix \(s\), while the flip of pair \(i\) satisfies
\[
\boxed{s\longmapsto-\frac{q^{-k}}{T_i}s.}\tag{4.3}
\]
This minus sign is essential to the parity condition (2.4). Omitting it would give the wrong full group.

For completeness, \(B_k\) is not a rational square for any \(k\ge2\): Bertrand's postulate supplies a prime \(k<p<2k\), whose exponent in \(\binom{2k-1}{k}\) is one. Thus the quadratic constant in (4.2) is substantive whenever it is not absorbed into the cyclotomic constants.

## 5. Complete Kummer relations from the valuation lattice

Work first over algebraically closed constants and before the substitution \(q=Q^b\). Let \(L\) be the baseline splitting field. At a place over \(q=0\), label the selected roots so that
\[
v(T_i)=-i,\qquad v(q)=1,\qquad 1\le i\le m.
\]
Every pair permutation and every flip belongs to \(W_m\), so all the resulting valuation vectors occur at conjugate places of \(L\). Suppose
\[
T_1^{e_1}\cdots T_m^{e_m}q^f\in L^{\times N}.
\tag{5.1}
\]
Comparing two valuation vectors obtained by swapping adjacent labels forces
\(e_i\equiv e_j\pmod N\) for all \(i,j\), when \(m\ge2\). Comparing a vector with its flip in position \(i\) forces
\[
N\mid(n-2j)e_i\qquad(1\le j\le m).
\]
For odd \(n\), the gcd of \(n-2,n-4,\ldots,n-2m\) is one. Hence every \(e_i\), and then \(f\), is zero modulo \(N\). For even \(n=2k\), that gcd is two. Thus, besides the zero relation, the only possible relation is, when \(N\) is even,
\[
(e_1,\ldots,e_m,f)\equiv
\frac N2(1,\ldots,1,h_0)\pmod N.
\tag{5.2}
\]
This relation actually occurs by (4.2), since constants are algebraically closed. For \(m=1\), the only cases are \(n=3,4\), and the two valuation rows \((-1,1),(-(n-1),1)\) give the identical conclusion directly.

Consequently, adjoining the \(N\)-th roots of \(T_1,\ldots,T_m,q\) to \(L\) has degree \(N^{m+1}\) for odd \(n\) or odd \(N\), and degree \(N^{m+1}/2\) for even \(n,N\). This is a determination of every Kummer relation, not merely an irreducibility criterion for one root.

Now take \(N=ab\), pass to the intermediate field containing \(Q=q^{1/b}\), and adjoin
\[
y^a=Q,\qquad x_i^a=T_i.
\]
The same relation computation, or reduction of the rotations modulo \(a\), proves that the Kummer kernel is all \((u_1,\ldots,u_m,v)\in(\mathbb Z/a\mathbb Z)^{m+1}\), except that for even \(n,a\) it is cut out by
\[
\sum_i u_i+b h_0v\equiv0\pmod2.
\tag{5.3}
\]
Indeed, before fixing \(Q\), the rotation of \(q^{1/(ab)}\) has exponent modulo \(ab\); fixing \(Q\) makes that exponent a multiple of \(b\), giving exactly (5.3). When \(a\) is odd, the parity condition disappears on reduction modulo \(a\): if \(ab\) is even, one may alter the parity of a lifted root-rotation exponent by adding \(a\), without changing its residue modulo \(a\).

## 6. Lifting the baseline group and proving the permutation formulas

The roots of the residual are
\[
\zeta_a^j x_i,\qquad \zeta_a^j\frac{y^{-bn}}{x_i}.
\tag{6.1}
\]
Let the baseline action send \(T_i\) to \(T_{\pi(i)}\) if \(\epsilon_i=0\), and to \(Q^{-bn}/T_{\pi(i)}\) otherwise. Every possible extension to the auxiliary radical field has the form
\[
y\longmapsto\zeta_a^v y,\qquad
x_i\longmapsto\zeta_a^{u_i}y^{-bn\epsilon_i}
x_{\pi(i)}^{1-2\epsilon_i}.
\tag{6.2}
\]
For even \(n,a\), choose roots so that (4.2) becomes
\[
\left(\prod_i x_i\right)^{a/2}
y^{b h_0a/2}=\sqrt{d_n}\,s.
\tag{6.3}
\]
The left side of (6.3) acquires the sign
\((-1)^{\sum u_i+b h_0v}\), after the common rational factors from the flips are removed. By (4.3), the right side acquires
\((-1)^{\tau+\sum\epsilon_i}\). Equality is exactly (2.4). There are no further restrictions, by the complete Kummer computation in Section 5. Applying (6.2) to (6.1) gives (2.5).

Geometrically the auxiliary group has order
\(2^m m!a^{m+1}\), or half this when \(n,a\) are both even. A tuple acts trivially on every residual root exactly when
\[
\pi=1,\quad\epsilon_i=u_i=0,\quad bnv\equiv0\pmod a,
\]
and, in the even-even case, \(b h_0v\) is even. Writing \(v=ej\), with \(e=a/\gcd(a,bn)\), gives precisely (2.3).

The full auxiliary field has constants \(\mathbb Q(\zeta_a)\), augmented by \(\sqrt{d_n}\) exactly in the even-even case. The geometric degree gives the full upper bound over these constants, so there are no additional constants. If \(\sqrt{d_n}\notin\mathbb Q(\zeta_a)\), its restriction kernel can change the sign of \(\sqrt{d_n}\) while fixing every residual root exactly when \(b h_0e\) is odd. If this square root is already cyclotomic, it adds no new constant extension and every residual-root-fixing automorphism fixes it. This proves (2.6) and the arithmetic order assertion.

For the raw even polynomial choose its binomial root
\(\beta=\zeta_{2a}y^{-bk}\). Then
\[
\sigma(\beta)/\beta=\zeta_a^{(c-1)/2-bkv},
\]
which proves (3.1). Taking the image on both sets of roots removes exactly the automorphisms fixing the joint splitting field, so no disjointness assumption is being made.

## 7. Small examples and checks

* \(n=3,a=1\): the group is \(C_2\), for every \(b\).
* \(n=4,a=2,b=1\): the residual geometric and arithmetic groups are \(V_4\), with a transitive action on four roots.
* \(n=4,a=2,b=2\): the geometric group is \(C_2\), acting on two quadratic factors; the arithmetic group is transitive \(V_4\). Its constant field is \(\mathbb Q(\sqrt{-3})\).
* \(n=6,a=2,b=1\): \(k=3\), \(h_0=3\), \(d_n=10\), \(e=1\). The geometric and arithmetic residual groups both have order \(32\); the constant field is \(\mathbb Q\).
* \(n=8,a=2,b=1\): \(h_0=6\), \(d_n=-35\), \(e=1\). The geometric group has order \(192\), and the arithmetic group has order \(384\), with constant field \(\mathbb Q(\sqrt{-35})\).

These examples illustrate the theorem. The all-index proof is the valuation-lattice calculation and the exact identity (4.2), not extrapolation from finite computations.

## 8. Baseline provenance

Khai-Hoan Nguyen-Dang, *Galois groups of the Carlitz q-Eulerian polynomials*, Atlas proof note, 10 December 2026. Theorem in the opening section gives \(W_m\) geometrically and arithmetically for every index. Sections 1 and 6 identify the reciprocal action and rational Laurent expansions. Parts II–III prove the full action on pairs using radial nonarchimedean valuations and coherent orbit labels. The present note uses that complete theorem as an input and proves the simultaneous-coordinate-power groups separately.

The Carlitz generating identity is reproduced here in the exact normalization used, so the central-evaluation argument can be checked without a convention choice. The algebraic prerequisites are elementary Kummer theory, tame ramification of a monomial cover, and the cyclotomic description of quadratic fields.
