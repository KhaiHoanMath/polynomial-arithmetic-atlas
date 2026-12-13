## Complete theorem

Let \(1\le a<b\), put \(s=b-a\), and let \(u,v\ge1\). Define
\[
 F(X,Q)=T_{U_{a,b}}(X^u,Q^v).
\]
The geometric base field is \(\mathbb C(Q)\); the arithmetic base field is \(\mathbb Q(Q)\). The degree in \(X\) is \(au\). Label the roots by \((i,j)\), where \(1\le i\le a\) and \(j\in\mathbb Z/u\); the \(u\)-th powers of the roots in block \(i\) are the roots \(\alpha_i\) of \(T_{U_{a,b}}(Z,Q^v)\).

### Corank at least two

If \(s\ge2\), the polynomial is geometrically irreducible, and
\[
 G_{\rm geom}=(C_u)^a\rtimes S_a=C_u\wr S_a.
\]
Its arithmetic constant field is exactly \(\mathbb Q(\zeta_u)\). The arithmetic group consists of every permutation
\[
 (i,j)\longmapsto\bigl(\sigma(i),wj+t_i\bigr),
 \qquad \sigma\in S_a,\quad w\in(\mathbb Z/u)^\times,
 \quad t\in(\mathbb Z/u)^a.
 \tag{T.1}
\]
Thus
\[
 |G_{\rm geom}|=u^a a!,\qquad
 |G_{\rm arith}|=u^a a!\varphi(u).
\]
This includes rank \(a=1\): the groups are \(C_u\) and its cyclotomic affine group.

### Corank one

If \(s=1\), put
\[
 d=\gcd(u,v),\qquad
 \ell=\begin{cases}u,&a\text{ even},\\
 \operatorname{lcm}(u,2d),&a\text{ odd}.
 \end{cases}
\]
The geometric group is the exact root permutation group
\[
 G_{\rm geom}=
 \{t\in(\mathbb Z/u)^a:\sum_i t_i\equiv0\pmod d\}
 \rtimes S_a.
 \tag{T.2}
\]
The arithmetic constants are exactly \(\mathbb Q(\zeta_\ell)\). The arithmetic group consists of the actions in (T.1), now with \(w\in(\mathbb Z/\ell)^\times\), and precisely the condition
\[
 \sum_i t_i\equiv
 \begin{cases}0,&a\text{ even},\\
 (w-1)/2,&a\text{ odd}
 \end{cases}\pmod d.
 \tag{T.3}
\]
There are no other conditions. The orders are
\[
 |G_{\rm geom}|=u^a a!/d,\qquad
 |G_{\rm arith}|=(u^a a!/d)\varphi(\ell).
\]
For every \(a\ge2\), the polynomial is geometrically irreducible. The rank-one boundary is the binomial \(X^u+Q^v\); its complete factorization is given below.

## 1. Seed covers and their unramified zero fibers

Put \(B=\binom ba\), and define
\[
 f(X)=\sum_{i=0}^a\binom bi(X-1)^{a-i},\qquad
 h(Y)=\sum_{i=0}^s\binom bi(Y-1)^{s-i}.
\]
The uniform-matroid subset formula gives
\[
 T(X,Y)=f(X)+h(Y)-B.
 \tag{T.4}
\]
Coefficient comparison yields
\[
 X(X-1)f'(X)=(aX-b)f(X)+sB,
 \qquad
 Y(Y-1)h'(Y)=(sY-b)h(Y)+aB.
 \tag{T.5}
\]
Moreover
\[
 f(0)=\frac{sB}{b},\quad f'(0)=\binom{b-2}{a-1}\ne0,
 \qquad
 h(0)=\frac{aB}{b},\quad h'(0)=\binom{b-2}{s-1}\ne0.
 \tag{T.6}
\]
The values and derivatives at 1 are also nonzero, directly from the defining coefficients.

If \(f'(\alpha)=0\), then \(\alpha\ne0,1\), and (T.5) gives
\[
 f(\alpha)=\frac{sB}{b-a\alpha},\qquad
 \alpha(\alpha-1)f''(\alpha)=a f(\alpha)\ne0.
\]
Thus every critical point is simple, and the fractional-linear formula makes their critical values distinct. The same statement holds for \(h\). In particular \(f(0)\) is not a critical value: equality with the displayed critical value would force \(\alpha=0\), contrary to (T.6). Likewise \(h(0)\) is not a critical value.

It follows that
\[
 H(Y):=T(0,Y)=h(Y)-h(0)
\]
has exactly \(s\) distinct roots, one of which is 0. At any of its roots \(y_0\),
\[
 T(X,y_0)=f(X)-f(0)
\]
has \(a\) distinct roots, exactly one of them 0. Thus all these fibers of the seed splitting field are unramified, and their zero root vanishes simply as a function of \(Y-y_0\), because
\(T_X(0,y_0)=f'(0)\ne0\) and \(T_Y(0,y_0)=h'(y_0)\ne0\).

For completeness, the seed group is \(S_a\). Its proof is short. If critical points \(\alpha\) of \(f\) and \(\beta\) of \(h\) satisfied \(f(\alpha)+h(\beta)=B\), the fractional-linear formulas in (T.5) would give
\[
 (\alpha-1)(\beta-1)=1.
\]
But the subset formula gives the identity
\[
 T\left(X,\frac{X}{X-1}\right)=\frac{X^b}{(X-1)^s},
\]
which cannot vanish at \(\alpha\ne0,1\). Hence the finite branch loci of the two maps \(f(X)\) and \(B-h(Y)\) are disjoint. The Morse polynomial cover \(f(X)-t\) has group \(S_a\): its finite inertia consists of transpositions and generates the transitive group. The two Galois closures have intersection ramified at most at infinity; by Riemann–Hurwitz such an intersection is trivial. Base change by \(t=B-h(Y)\) therefore preserves \(S_a\). This also proves geometric irreducibility without any irreducibility assumption from literature. In rank one the same assertion is immediate.

Every finite branch point of the seed \(T(X,Y)\) is simple, has transposition inertia, and is nonzero, since the fiber at \(Y=0\) was proved unramified. These finite inertia groups generate \(S_a\): a quotient ramified only at infinity is trivial by Riemann–Hurwitz.

## 2. Every parameter power preserves the seed group

Let \(L/\mathbb C(Y)\) be the seed splitting field. The extension \(\mathbb C(Q)/\mathbb C(Y)\), with \(Q^v=Y\), is cyclic and ramified only at 0 and infinity. Its intersection with \(L\) is a cyclic subextension of \(L\) ramified only at those two places. But every finite branch point of \(L\) is nonzero, and its inertia groups generate the full seed group. Such an intersection must therefore be trivial. Consequently
\[
 \operatorname{Gal}(L\mathbb C(Q)/\mathbb C(Q))=S_a,
 \qquad
 \operatorname{Gal}(L\mathbb C(Q)/L)=C_v.
 \tag{T.7}
\]
The arithmetic seed group after this base change is also \(S_a\), because it lies in \(S_a\) and contains the geometric group.

## 3. Corank at least two: isolated simple zeros give every radical

Assume \(s\ge2\). Choose a nonzero root \(y_0\) of \(H\), which exists by Section 1. At every \(q_0\) with \(q_0^v=y_0\), the parameter power is unramified. The corresponding fiber of the splitting field is unramified as well. At a chosen place over \(q_0\), exactly one folded root \(\alpha_i\) has valuation one, and every other folded root has valuation zero. Conjugating this place by \(S_a\) gives such a valuation for every \(i\).

Therefore
\[
 \prod_i\alpha_i^{e_i}\in
 \bigl(L\mathbb C(Q)\bigr)^{\times u}
 \quad\Longrightarrow\quad u\mid e_i\text{ for every }i.
\]
Kummer duality gives the full kernel \((C_u)^a\). The group lies in the natural wreath product and has its full order \(u^a a!\), proving the geometric assertion and transitivity.

The arithmetic splitting field contains \(\mu_u\), since the ratios of the \(u\) roots above any nonzero \(\alpha_i\) give those roots of unity. Its arithmetic group is contained in the affine group (T.1), whose order is the geometric order multiplied by \(\varphi(u)\). The constants already contain \(\mathbb Q(\zeta_u)\), so this upper bound is attained. This proves the complete arithmetic action and excludes any further constants.

## 4. Corank one: all relations are exactly the norm relations

Here
\[
 T_{U_{a,a+1}}(X,Y)=X^a+X^{a-1}+\cdots+X+Y,
 \qquad \prod_i\alpha_i=(-1)^aY.
 \tag{T.8}
\]
The zero fiber consists of 0 and the nontrivial \(a\)-th roots of unity, all simple. In the seed splitting field \(L\), there is, for each \(i\), an unramified place over \(Y=0\) at which \(\alpha_i\) has valuation one and all other \(\alpha_j\) have valuation zero.

We use elementary cyclic descent. If \(A\in L^\times\) becomes a \(u\)-th power in \(L(Q)\), then a chosen \(u\)-th root is an eigenvector of the cyclic group in (T.7), hence has the form \(bQ^k\), with \(b\in L\). Its \(u\)-th power belongs to \(L\), so \(v\mid ku\), and
\[
 A=b^uY^{ku/v}. \tag{T.9}
\]
Apply this to \(A=\prod_i\alpha_i^{e_i}\). The isolated valuations at \(Y=0\) imply
\[
 e_i\equiv ku/v\pmod u\quad\text{for every }i.
\]
Thus every relation vector is constant, say \(e_i\equiv r\pmod u\), and \(u\mid vr\). Conversely, (T.8) shows that every constant vector with \(u\mid vr\) is a relation over complex constants. The complete relation module is therefore
\[
 \left\{\frac{u}{d}k(1,\ldots,1):k\in\mathbb Z/d\right\}.
 \tag{T.10}
\]
Its Kummer annihilator is exactly the rotation kernel in (T.2), and the group has order \(u^a a!/d\). The product normalization in the next section places it inside the displayed semidirect product of precisely that order, proving equality. When \(a\ge2\), the rotations \((1,-1,0,\ldots,0)\), and their conjugates, give all cyclic positions in any block. Together with \(S_a\), they prove geometric transitivity.

## 5. Exact arithmetic constants and affine shifts in corank one

Choose \(\beta_i^u=\alpha_i\), and put \(W=\prod_i\beta_i\). Then
\[
 W^{u/d}=\rho Q^{v/d},\qquad \rho^d=(-1)^a.
\]
Multiplying one \(\beta_i\) by a suitable \(u\)-th root of unity permits the normalization
\[
 \rho=1\quad(a\text{ even}),\qquad
 \rho=\zeta_{2d}\quad(a\text{ odd}).
\]
Thus the constants contain the claimed candidate \(\mathbb Q(\zeta_u,\rho)=\mathbb Q(\zeta_\ell)\). Under an arithmetic automorphism with labels \((t,\sigma,w)\), the product relation gives
\[
 \zeta_d^{\sum_i t_i}=\rho^w/\rho,
\]
which is precisely (T.3). The cyclotomic label is faithful: the action on root ratios determines its restriction to \(\mu_u\), and the normalized root product determines its action on \(\rho\); these generate \(\mathbb Q(\zeta_\ell)\). The set of allowed root permutations has size
\(u^a a!\varphi(\ell)/d\). Its geometric subgroup already has size
\(u^a a!/d\), and the displayed constants already have degree \(\varphi(\ell)\). The lower and upper degree bounds agree, so every allowed action occurs and there are no additional constants.

## 6. The complete rank-one, corank-one boundary

When \(a=s=1\), the polynomial is \(X^u+Q^v\). Put \(e=u/d\) and \(f=v/d\). Its geometric factorization is
\[
 X^u+Q^v=\prod_{\eta^d=-1}(X^e-\eta Q^f).
\]
Every factor is irreducible over \(\mathbb C(Q)\), since \(\gcd(e,f)=1\). Its complete arithmetic factorization is
\[
 X^u+Q^v=
 \prod_{r\mid2d,\ r\nmid d}
 Q^{f\varphi(r)}\Phi_r\bigl(X^eQ^{-f}\bigr).
\]
Each factor is irreducible over \(\mathbb Q(Q)\): a root generates the primitive \(r\)-th root of unity \(X^eQ^{-f}\), and over that constant field its degree is exactly \(e\), by the coprime valuation at \(Q=0\). Its degree over \(\mathbb Q(Q)\) is therefore \(e\varphi(r)\). Consequently this boundary polynomial is geometrically irreducible exactly when \(d=1\), and arithmetically irreducible exactly when \(d\) is a power of two, including \(d=1\). The groups and constants are still exactly (T.2)--(T.3), now with geometric order \(u/d\).

## Scope and provenance

The seed proof is the uniform-matroid theorem established in the companion note [Uniform-matroid Tutte polynomials in every rank and size](tutte-uniform-all-ranks.html). All additional assertions about coordinate powers, arithmetic constants, and the binomial boundary are proved above. No assertion concerns arbitrary specializations of the parameter or arbitrary connected matroids.

For the Kummer pairing used to pass from the proved relation module to its annihilator, see H. W. Lenstra, *Galois Groups of Radical Extensions*, Theorem 1.1 and Sections 4–6, [author PDF](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf). The cyclic-descent step needed here is proved in [Section 4 of this note](#corank-one-all-relations-are-exactly-the-norm-relations).
