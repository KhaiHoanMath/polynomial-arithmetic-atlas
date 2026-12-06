# Classical special functions and Painlevé polynomials


## Charlier, Meixner and Gegenbauer polynomials with indeterminate parameters {#proof-special--charlier-meixner-and-gegenbauer-polynomials-with-indeterminate-parameters}


Throughout, a group acts on the distinct roots of the indicated polynomial. Write $W_m=(C_2)^m\rtimes S_m$ for the signed permutation group on $m$ opposite pairs. A separable, degree-preserving specialization over a characteristic-zero field gives a subgroup of the generic arithmetic Galois group, with its action on the roots. This follows by extending the specialization valuation to the splitting field and using Hensel's lemma. After making a rational parameter change, the resulting function-field group is likewise a subgroup of the one before the change.

**Meixner.** Let $s=1-1/c$. For $\beta=1$, substitute $x=X/s$ in the terminating hypergeometric series. It becomes
$$
  M_n(X/s;1,c)=\sum_{k=0}^n \binom nk
              \frac{\prod_{j=0}^{k-1}(X-js)}{k!}.
$$
At $s=0$ this is the ordinary Laguerre polynomial $L_n(-X)$. Schur's theorem gives its group $S_n$ over $\mathbb Q$. Hence $M_n(X;1,c)$ is irreducible with group $S_n$ over $\mathbb Q(c)$. Specializing $\beta=1$ in the two-parameter family yields the same conclusion over $\mathbb Q(\beta,c)$. The fixed numerical value $c=1/2$ has different arithmetic. [DLMF §18.20](https://dlmf.nist.gov/18.20), [Schur's Laguerre theorem as recorded by Hajir](https://www.numdam.org/item/JTNB_2005__17_2_517_0/)

**Gegenbauer.** Let $n=2m+\delta$, $m\ge1$, $\delta=0,1$. Over $\mathbb Q(\lambda)$, the nonzero residual $C_n^{(\lambda)}(x)/x^\delta$ has group $W_m$ and is irreducible. To see this set $\lambda=t^{-2}$ and $x=tZ$. In the usual coefficient formula the $j$th term of $t^n C_n^{(t^{-2})}(tZ)$ tends to $(-1)^j(2Z)^{n-2j}/[j!(n-2j)!]$. After division by $Z^\delta$ the specialization is the squarefree physicists' Hermite residual $H_n(Z)/(n!Z^\delta)$. Its full signed group, proved in the Hermite section, embeds in the generic group. Parity gives the reverse containment. At $\lambda=4$, for example, $C_3^{(4)}(x)=40x(4x^2-1)$ and its splitting field is $\mathbb Q$. [DLMF §18.5](https://dlmf.nist.gov/18.5), [Laishram on the Hermite square-variable groups](https://hrj.episciences.org/1317)

**Charlier.** For every $n\ge1$ the monic Charlier polynomial
$$
  F_n(X,a)=\sum_{k=0}^n\binom nk X^{\underline k}(-a)^{n-k}
          =n!L_n^{(X-n)}(a)
$$
has group $S_n$ over $\mathbb Q(a)$. At $X=n$ it is $n!L_n(a)$, irreducible over $\mathbb Q$ by Schur. The leading coefficient in $a$ is the unit $(-1)^n$. Therefore any proper polynomial factorization would give a proper factorization on evaluating $X=n$. A factor of degree zero in $a$ is a unit since the leading coefficient is constant. Gauss's lemma gives irreducibility in $\mathbb Q(a)[X]$, so the group $G$ is transitive.

The recurrence $F_{j+1}=(X-a-j)F_j-jaF_{j-1}$, with $F_0=1$ and $F_1=X-a$, becomes
$$
  D_{j+1}=(Z-jt)D_j-2jD_{j-1},
  \qquad D_j=t^jF_j(2/t^2+Z/t,2/t^2).
$$
At $t=0$ this gives $H_j(Z/2)$ in the physicists' normalization. Consequently $G$ contains $W_m$ on $2m$ roots when $n=2m+\delta$, with one further fixed root if $\delta=1$. For odd $n\ge3$, the stabilizer of that fixed point acts transitively on the other roots. Thus $G$ is doubly transitive and contains a transposition, giving $G=S_n$. The result for $n=1,2$ follows directly.

Let $n=2m\ge4$. In any nontrivial system of blocks all individual sign changes in $W_m$ must act internally to the blocks, since a transposition cannot interchange entire blocks of size greater than one. Each block is thus a union of the Hermite pairs. Primitivity of $S_m$ on the pairs implies the only possible nontrivial block system is the pair partition itself. Suppose it were $G$-invariant. If $\alpha,\alpha^*$ are paired roots, then $y=\alpha+\alpha^*-2a$ is integral over $\mathbb Q[a]$. Extend the place $a=\infty$ by the preceding substitution. The distinct limiting Hermite roots label all roots by Hensel lifts, with expansions $\alpha=a+h/t+O(1)$. The pairing interchanges $h$ and $-h$. Hence $y$ and all its $G$-conjugates are bounded at this place. The coefficients of its monic minimal polynomial belong to $\mathbb Q[a]$ by integral closedness. Their boundedness at infinity makes them rational constants. At $a=0$ the polynomial is $X^{\underline n}$, so every root Hensel-lifts over $\mathbb Q[[a]]$. The splitting field is a subfield of $\mathbb Q((a))$, whose elements algebraic over $\mathbb Q$ are rational. Thus $y\in\mathbb Q$. Transitivity makes the common pair sum $2a+c$. The sum of the roots gives $c=n-1$.

The characteristic matrix for $F_n$ has diagonal $a+j$ for $0\le j<n$, with neighboring off-diagonal products $ja$ for $1\le j<n$. Center it by subtracting $a+(n-1)/2$ from the diagonal. The sum of cubes of the diagonal terms vanishes by symmetry, and the trace of its cube is
$$3a\sum_{j=1}^{n-1}j(2j-n)=\tfrac12 a n(n-1)(n-2)\ne0.$$
The hypothesized pair sums would make the centered roots opposite and this trace zero. Thus $G$ is primitive. The subgroup generated by the conjugates of a transposition is the product of the symmetric groups on the connected components of its edge graph. Primitivity makes this graph connected and $G=S_n$. [DLMF §18.22](https://dlmf.nist.gov/18.22), [Schur's Laguerre theorem](https://www.numdam.org/item/JTNB_2005__17_2_517_0/)


## Wronskian Hermite polynomials {#proof-special--wronskian-hermite-polynomials}


Let $W_\lambda$ be the monic Wronskian of the probabilists' Hermites with degree sequence $d_j=\lambda_{r+1-j}+j-1$, $1\le j\le r$. Its forced zero has multiplicity $k=|\operatorname{core}_2\lambda|$. The remainder $W_\lambda(x)/x^k$ is an even polynomial; Grosu and Grosu call this whole residual in $x$ their remainder, while the first supplied manuscript denotes its square-coordinate polynomial by $R_\lambda$. Grosu and Grosu prove the nonconstant residual irreducible for $(n,1)$, $(n,2)$ and $(n,n)$ with $n+1$ a square. For $(2,1)$, $W=x^3$ and the remainder is the unit 1. They record irreducible residuals for all two-part partitions of total weight at most 1000. The general two-row assertion is unresolved in the sources checked. Their tabulation also gives reducible examples with three or more parts. The supplied manuscript *Simple nonzero zeros of three-term Hermite Wronskians*, §§3–7, claims simplicity for three arbitrary input polynomials, their transpose cases and further classes. Distinctness of the nonzero roots is compatible with several Galois orbits. [Grosu–Grosu, definitions, Theorems 1–3 and Table 1](https://arxiv.org/pdf/2007.00065), [published paper](https://doi.org/10.1016/j.indag.2020.12.004), [Durán on consecutive degrees](https://arxiv.org/abs/2001.08464)

Here are complete splitting-field computations for four explicit reducible residuals. They also distinguish the group of a factor from the group of a product.

| Partition $\lambda$ | $W_\lambda(x)$ | Group of the entire polynomial |
|---|---|---|
| $(6,1,1,1)$ | $x^3(x^2-3)(x^4-6x^2-45)$ | $C_2\times D_4$ |
| $(4,1,1,1,1,1)$ | $x^3(x^2+3)(x^4+6x^2-45)$ | $C_2\times D_4$ |
| $(5,1,1,1,1)$ | $x(x^4-6x^2-9)(x^4+6x^2-9)$ | $D_4$ |
| $(7,3,1)$ | $x(x^2-3)(x^8-16x^6+42x^4-63)$ | $C_2\times W_4$ |

Here $D_4$ has order 8. All four factorizations follow from the Wronskian determinant and $\mathrm{He}_{j+1}=x\mathrm{He}_j-j\mathrm{He}_{j-1}$. In either of the first two quartics the squared roots form a pair in $\mathbb Q(\sqrt6)$ with product $-45$ and opposite real signs. Neither squared root is a square in that real field because it has a negative conjugate. Their product is a nonsquare there, so Kummer theory gives $D_4=W_2$. Its three quadratic subfields have square classes $6,-5,-30$. Adjoining $\sqrt{3}$ or $\sqrt{-3}$ accordingly doubles the degree. In the third row, the first quartic similarly gives $D_4$ with squared roots $3\pm3\sqrt2$. Their product is $-9$, making $i$ an element of the splitting field. The other quartic has precisely the original roots multiplied by $i$.

For the last row, the quartic $q(Y)=Y^4-16Y^3+42Y^2-63$ has squarefree modular degree lists $(4)$ at 5, $(1,3)$ at 13 and $(1,1,2)$ at 23, proving its group $S_4$. At 13 its monic factors are $Y+6$ and $Y^3+4Y^2+5Y+9$. The first root is a nonsquare and the norm of a root of the cubic, $-9$, is a square modulo 13. Cubing Frobenius therefore flips precisely the pair over the linear factor. Conjugation by $S_4$ supplies all individual flips. Thus the octic has group $W_4$ and is irreducible. The quadratic characters of $W_4$ are generated by permutation sign and total sign changes, corresponding to the square classes $-3$ of $\operatorname{disc}(q)$ and $-7$ of $q(0)$. The third quadratic class is $21$. Therefore $\sqrt3$ is outside that octic splitting field.


## Yablonskii–Vorob'ev polynomials for Painlevé II {#proof-special--yablonskii-vorob-ev-polynomials-for-painleve-ii}


Use the normalization $Q_0=1$, $Q_1=x$ and
$$Q_{n+1}Q_{n-1}=xQ_n^2-4(Q_nQ_n''-(Q_n')^2).$$
Set $D=n(n+1)/2$, $d=\lfloor D/3\rfloor$ and $\epsilon=D-3d$. Then $Q_n(x)=x^\epsilon R_n(x^3)$ with $R_n$ monic of degree $d$. Roffelsen proves all nonzero roots irrational and reports Kametaka's verification of residual irreducibility for $n\le23$. Kaneko and Ochiai use another normalization, with $T_2=x^3-1$; replacing $Q_n$ by that normalization can change irreducibility in the original $x$. [Roffelsen, Lemma 1, equation (3), and discussion following Theorem 2](https://doi.org/10.3842/SIGMA.2010.095), [Kaneko–Ochiai, Journal of the Mathematical Society of Japan](https://doi.org/10.2969/jmsj/1191418760)

**A factor correspondence in every degree.** Each irreducible factor $h(Y)$ of $R_n(Y)$ gives an irreducible factor $h(x^3)$ of $Q_n(x)/x^\epsilon$ over $\mathbb Q$. In particular, every nonzero root generates a number field of degree divisible by three, and the all-degree irreducibility question reduces exactly to $R_n$.

Choose $u^3=4$ and put $U_n(t)=u^{-D}Q_n(ut)=t^\epsilon V_n(t^3)$. Roffelsen's divisibility $4^j\mid[x^{D-3j}]Q_n$ proves $U_n\in\mathbb Z[t]$. The defining recurrence now has coefficient $-1$ in place of $-4$; the bilinear identity
$$U_{n+1}'U_{n-1}-U_{n+1}U_{n-1}'=(2n+1)U_n^2$$
also survives the scaling. Reduce both identities modulo 2. Inductively assume $U_n$ is squarefree and coprime to $U_{n-1}$. At a root of $U_n$, the recurrence gives $U_{n+1}U_{n-1}=(U_n')^2\ne0$. A multiple root of $U_{n+1}$ would be a root of $U_n$ by the bilinear identity. Starting with $1,t$ proves squarefreeness and coprimality at every index. Consequently $V_n$ has squarefree reduction; also $V_n(0)$ is odd, since an even constant would give zero multiplicity at least three in $U_n\bmod2$. The splitting field of $V_n$ over $\mathbb Q_2$ is unramified by Hensel's lemma and all its roots are units. As $R_n(Y)=4^dV_n(Y/4)$, every root $\alpha$ of $R_n$ has valuation exactly $2$, normalized by $v(2)=1$, in an unramified splitting extension at 2. Thus $\alpha$ cannot be a cube even there. In particular $X^3-\alpha$ is irreducible over $\mathbb Q(\alpha)$, and the tower degree proves the assertion.

**An elliptic description of the reduction.** Over $\mathbb F_2$, let $E$ be $y^2+y=x^3$ and let $\psi_j$ be its usual division polynomials. For all $n\ge0$,
$$\boxed{\ \psi_{2n+1}(x)=\overline U_n(x^4+x).\ }$$
Thus if $g=\gcd(2n+1,2k+1)$, the monic gcd of $\overline U_n$ and $\overline U_k$ is $\overline U_{(g-1)/2}$. All roots of $\overline U_n$ belong to $\mathbb F_{2^{2h}}$ whenever $2^h\equiv\pm1\pmod{2n+1}$. This describes a local Frobenius constraint while $\mathbb Q$-irreducibility in arbitrary index remains open in the located literature.

For detail, $\psi_1=\psi_2=1$, $\psi_3=x^4+x$, and the tangent formula gives $x([2]P)=x(P)^4$. The multiplication identity $\psi_{2r}=(\psi_r\circ[2])\psi_2^{r^2}$ gives $\psi_{2r}=\psi_r^4$; even division polynomials here also depend only on $x$ since $2y+a_1x+a_3=1$. If $j$ is positive and $2^v\Vert j$, then $\deg\psi_j=(j^2-4^v)/2$, since the odd division polynomial has degree $(j^2-1)/2$ when $j$ is odd.

Put $m=2n+1\ge3$ and $B=(\psi_n\psi_{n+1})^2$. The coordinate formula gives
$$x([m]P)=x(P)+B(x)^2/\psi_m(x)^2.$$
Each root $\xi$ of $\psi_m$ is simple and is the $x$-coordinate of a nonzero $m$-torsion point $P_0$, since $m$ is odd. Locally at $P_0$, $x-\xi$ is a parameter and $dx$ is the invariant differential. At the identity take $w=-x/y$; then $x=w^{-2}+O(w^{-1})$ and $dx=(1+O(w))\,dw$. For example, putting $s=1/y$ in the curve equation gives $s+s^2=w^3$, hence $x=w^{-2}(1+w^3+O(w^6))$. Pullback by $[m]$ multiplies the invariant differential by $m=1$ in $\mathbb F_2$. Therefore $w([m]P)=(x-\xi)+O((x-\xi)^2)$ and the leading coefficient of the double pole of $x([m]P)$ is 1. The coordinate formula yields $B(\xi)=\psi_m'(\xi)$. The degree formula implies $\deg B < \deg\psi_m$, and likewise for $\psi_m'$. Agreement at all roots thus proves $\psi_m'=B$.

Ward's division-polynomial addition formula at step 2 now gives
$$
 \psi_{m+2}\psi_{m-2}
 =\psi_{m+1}\psi_{m-1}+\psi_3\psi_m^2
 =(\psi_m')^2+(x^4+x)\psi_m^2.
$$
The initial cases $\psi_1=1,\psi_3=x^4+x$, the preceding relation and $d(x^4+x)/dx=1$ identify $\psi_{2n+1}$ with $\overline U_n(x^4+x)$ by induction. Odd torsion subgroups of indices $2n+1$ and $2k+1$ intersect in $E[g]$. Since the odd division polynomials are squarefree, their monic gcd is $\psi_g$. The substitution $t=x^4+x$ preserves monic gcds by Bézout, proving the stated formula. Finally $x([2^h]P)=x(P)^{4^h}$ equals $x(P)$ for every $(2n+1)$-torsion point if $2^h\equiv\pm1$. Every root of $\overline U_n$ is the image of such a torsion $x$-coordinate. [Classical division-polynomial identities](https://doi.org/10.1007/s40993-026-00741-2), [Kaneko–Ochiai, concluding remark on characteristic two](https://arxiv.org/abs/math/0205178)

**Exact groups for a finite interval.** In every checked case $2\le n\le100$, the nonzero residual is irreducible and the splitting group is
$$ (C_3)^d\rtimes(S_d\times C_2),\qquad d=\lfloor n(n+1)/6\rfloor.$$
Here $S_d$ permutes the $d$ triples of cube roots and the last $C_2$ simultaneously inverts their rotations. For $n=2$ this is $S_3$, since $Q_2=x^3+4$ is irreducible and has nonsquare discriminant. The zero at the origin, when present, is fixed. The table of prime and finite-field factor witnesses in the supplemental files gives the remaining groups with the following proof.

For a squarefree reduction modulo $p$ with factor degrees $e_i$, the Galois group has an element with that cycle type. Any proper factor over $\mathbb Q$ must have a degree equal to a subset sum of the $e_i$ at every good prime. If several prime lists have only 0 and $d$ in common among their subset sums, the polynomial is irreducible. A prime cycle of length $q>d/2$ is isolated by powering when its length occurs in such a list. A transitive group containing that $q$-cycle is primitive, as in a nontrivial block system both block size and block count would be strictly less than $q$. Jordan's prime-cycle theorem gives $A_d$ when $q\le d-3$. For small degrees, a $d$-cycle, a $(d-1)$-cycle with one fixed point and a transposition also give $S_d$. The last can be isolated from one 2-cycle with all other cycles odd. For $d=2$ a 2-cycle suffices.

The records establish $S_d$ on the roots of $R_n$ and exhibit an odd permutation at a prime $p\equiv1\pmod3$. That prime splits in $\mathbb Q(\zeta_3)$, so the unique quadratic subfield of the $S_d$-splitting field differs from $\mathbb Q(\zeta_3)$. The combined quotient is $S_d\times C_2$. Its kernel on the triples embeds in $\mathbb F_3^d$. To determine that kernel, at a good prime $p\equiv1\pmod3$ fix a primitive $\omega\in\mathbb F_p$ of order three. For each monic irreducible factor $h_i$ of degree $e_i$, put $N_i=(-1)^{e_i}h_i(0)$ and $N_i^{(p-1)/3}=\omega^{a_i}$. With $L=\mathrm{lcm}(e_i)$, Frobenius to the $L$th power gives the kernel vector of value $(L/e_i)a_i\bmod3$ on the $e_i$ coordinates of that cycle. Indeed, if $\lambda^3=\alpha$ above a root of $h_i$, then $\lambda^{p^{e_i}-1}=\alpha^{(p^{e_i}-1)/3}=N_i^{(p-1)/3}$. A nonconstant recorded vector generates all coordinate differences under $S_d$; representatives fixing $\zeta_3$ may be used. A second vector with nonzero coordinate sum completes $\mathbb F_3^d$. This gives the asserted order $2\cdot 3^d d!$ and transitivity. The verifier recomputes the polynomials from the defining recurrence and checks all modular data using exact gcds, powers and products. The calculation is finite and establishes no all-index formula.


## Two Meixner polynomials at $c=1/2$ {#proof-special--two-meixner-polynomials-at-c-1-2}


Write
$$M_n(X;\beta,1/2)={}_2F_1(-n,-X;\beta;-1).$$
For $\beta=1$, every odd $n$ has the factor $X-n$, by pairing $k$ with $n-k$ in $\sum_k(-1)^k\binom nk^2$. For $\beta=2$, every $n$ has a root $r_n=n+(-1)^{n+1}$, with further roots 6 in degree 2 and 2 in degree 6. For odd $n$, multiply the value at $n+1$ by $n+1$ to obtain $\sum_k(-1)^k\binom{n+1}{k+1}\binom{n+1}k=0$ by the same reversal. Self-duality $M_n(j)=M_j(n)$ proves the even case; the two extra values follow by substitution. The supplied manuscript *Integer zeros of two Meixner families*, §7, claims these exhaust all rational roots in both families. Habsieger's Conjecture 23 asks whether the indicated $\beta=1$ residual is irreducible for every $n\ge2$. Habsieger gives finite evidence including all indices through 240 and even indices through 600. [Habsieger, Journal of Integer Sequences 23, article 20.6.7](https://cs.uwaterloo.ca/journals/JIS/VOL23/Habsieger/habs3.html), [DLMF §18.20](https://dlmf.nist.gov/18.20)

For each $\beta$ the monic normalization $P_n=(-1)^n(\beta)_n M_n$ satisfies
$$
  P_0=1,\qquad P_1=X-\beta,\qquad
  P_{n+1}=(X-3n-\beta)P_n-2n(n+\beta-1)P_{n-1}.
$$
Divide by exactly the rational linear factors specified above, omitting a factor whenever its description does not apply. Each positive-degree residual in the certified interval is irreducible and has the symmetric group on its degree, except $(\beta,n)=(2,6)$. Constant residuals occur at $(1,1),(2,1),(2,2)$; their splitting field is $\mathbb Q$. The degree-four exceptional residual is
$$f=X^4-50X^3+775X^2-3750X+504.$$
Its cubic resolvent for the three pair partitions is $(Y-150)(Y^2-625Y+91734)$, so its group preserves one such partition and lies in $D_4$. Squarefree reductions at $11$ and $43$ respectively exhibit a 4-cycle and a transposition. Those cannot lie in a common proper subgroup of the order-eight dihedral group, proving $\operatorname{Gal}(f)=D_4$. For all other nontrivial rows the witnesses prove the symmetric group either by the full-cycle, fixed-point-cycle and transposition criterion or by Jordan's criterion in the Yablonskii–Vorob'ev section. The verification constructs the integer residual anew, checks the divisions and tests the recorded modular degrees. This includes both odd and even indices and gives the Galois group of the full polynomial as well, since the removed roots are rational.


## Gutkin's billiard polynomials and the Asilomar conjecture {#proof-special--gutkin-s-billiard-polynomials-and-the-asilomar-conjecture}


Define
$$S_n(X)=(n-1)(X^{n+1}-1)-(n+1)(X^n-X).$$
For $n\ge4$, let $G_n=S_n/[(X-1)^3(X+1)^{n\bmod2}]$. This reciprocal polynomial has degree $2d$, where $d=\lfloor n/2\rfloor-1$. Borisov, Filaseta, Lam and Trifonov prove $G_n$ irreducible except for $O_\eta(N^{4/5+\eta})$ possible indices $n\le N$, for every $\eta>0$. The stronger Asilomar conjecture asks for every $n$. The supplied manuscript on Gutkin angles, §§1–2 and §§8–9, claims disjoint nontrivial root sets for distinct signed billiard polynomials and results about shared Gegenbauer roots at fixed integer parameters. Disjoint root sets across indices do not imply a single orbit within each index. [Borisov–Filaseta–Lam–Trifonov, Theorem 4](https://doi.org/10.4064/aa-90-2-121-153), [Gutkin on the billiard problem](https://doi.org/10.1007/s00021-011-0071-0)

**A one-to-one correspondence of factors.** Write $G_n=X^d R_n(X+X^{-1})$. Every rational irreducible factor $h(Y)$ of $R_n$ yields an irreducible factor $X^{\deg h}h(X+X^{-1})$ over $\mathbb Q$. Indeed
$$\frac{e^{-i(n+1)\theta}S_n(e^{2i\theta})}{2i}
=2\bigl(n\cos(n\theta)\sin\theta-\sin(n\theta)\cos\theta\bigr).$$
The $n-2$ interior critical points of $U_{n-1}(\cos\theta)=\sin(n\theta)/\sin\theta$ are simple by Rolle's theorem and degree count. For odd $n$ remove the central one $\theta=\pi/2$. Their exponential images give $2d$ distinct roots on the unit circle. Consequently all roots $y$ of $R_n$ lie in $(-2,2)$, with totally real splitting field $K$. The discriminant $y^2-4$ is negative at every real embedding and cannot be a square in $\mathbb Q(y)$. The tower degree proves the correspondence. In particular complex conjugation in the full splitting group reverses every reciprocal pair.

**Two explicit infinite subsequences.** If $p\ge5$ is prime and $n=p$ or $p-1$, then $G_n(X+1)$ is Eisenstein at $p$ up to a rational scalar prime to $p$. For $n=p$ one has $S_p\equiv-(X+1)(X-1)^p\bmod p$, and for $n=p-1$ one has $S_{p-1}\equiv-2(X-1)^p\bmod p$. The constant term of the shifted residual is $G_n(1)=n(n^2-1)/(6\cdot2^{n\bmod2})$, of valuation exactly one. In each case the leading coefficient is a $p$-adic unit. This proves the corresponding irreducibilities directly.

**Reading the finite Galois determinations.** Write $D=\operatorname{disc}R_n$ and $N=R_n(2)R_n(-2)$ for an integral normalization of $R_n$. Their rational square classes are independent of that normalization. Let $B=A_d$ if $D$ is square and $B=S_d$ otherwise. For the certified indices except $n=10$, the exact subgroup of $\mathbb F_2^d\rtimes B$ is as follows.

| Condition | Splitting group on inverse pairs |
|---|---|
| $N$ square | All $(v,\sigma)$ with $\sum v_i=0$ |
| $N$ nonsquare, $B=S_d$ and $ND$ square | All $(v,\sigma)$ with $\sum v_i=\operatorname{par}(\sigma)$ |
| Other cases | All of $\mathbb F_2^d\rtimes B$ |

In degree $d=1$ this gives $C_2$. The prime lists first certify that $B$ is the full trace group using the preceding subset-sum and group criteria, plus the exact discriminant sign character. Above it, put $b_i=y_i^2-4$ at each trace root. Since $\prod_i b_i$ has square class $N$, the sign on $\prod_i\sqrt{b_i}$ gives the indicated restriction. A nonconstant kernel vector generates the entire even part when $B=S_d$ by conjugation by transpositions. The same holds for $A_d$ when $d\ge3$: a three-cycle involving one coordinate of a different value from its other two gives a vector of weight two by subtraction; the conjugates span the even part. The kernel has an odd vector precisely when $\sqrt N\notin K$. For a symmetric trace group its unique quadratic subfield corresponds to $D$. The alternating groups that occur have no index-two subgroup. This proves the table once a nonconstant kernel vector is exhibited.

At a recorded good odd prime $p$, each monic irreducible modular factor $h$ of $R_n$ of degree $e$ contributes the square character of $h(2)h(-2)$, the norm of $y^2-4$ in its residue extension. With $L$ the least common multiple of the modular factor degrees, Frobenius to the $L$th power is a sign vector whose value on that block is the nonsquare bit times $L/e$ modulo 2. For each indicated $n$ the certificate gives the factors for one prime producing a nonconstant vector. Every listed modular factorization can be independently verified by modular powering and gcds.

**The exceptional index $n=10$.** The trace polynomial is $9Y^4+16Y^3-15Y^2-24Y+1$. Its cycle types at $19,17,13$ respectively give a 4-cycle, a 3-cycle and a transposition, so $B=S_4$. Its discriminant and $N$ have the same square class 33. The signed group lies in the parity-twisted subgroup in the table, but here its sign kernel consists only of the identity and the simultaneous reversal, and the group is $\mathrm{GL}_2(\mathbb F_3)$ of order 48.

To verify the exceptional kernel, let $t=y_1+y_2$, $u=y_1y_2$, $v=y_3+y_4=-16/9-t$, $w=y_3y_4$. The quartic's elementary symmetric functions give
$$u=\frac{8/3-t(-5/3-tv)}{v-t},\qquad w=-5/3-tv-u,$$
and the equation $uw=1/9$ gives
$$P(t)=729t^6+3888t^5+4482t^4-4544t^3-9435t^2-3120t+320=0.$$
Here $v\ne t$, as substitution of $t=-8/9$ in the numerator for $u$ gives a nonzero number. The polynomial
$$B(t)=\frac{2025}{352}t^5+\frac{513}{22}t^4+\frac{861}{176}t^3-\frac{17935}{396}t^2-\frac{18985}{1056}t+\frac{2665}{396}$$
satisfies $B(t)^2=((u+4)^2-4t^2)(v^2-4w)$ modulo $P(t)$. This is an exact polynomial remainder identity checked in the verifier. The first factor is $b_1b_2$ and the second is $(y_3-y_4)^2\ne0$. Each $b_ib_j$ is therefore a square in the trace splitting field. The kernel is contained in the diagonal of $\mathbb F_2^4$. Complex conjugation is the nontrivial diagonal element, giving order 48. The signed action has total sign equal to permutation sign. As in the complete-bipartite matching example, lifts of adjacent transpositions can be chosen with the Coxeter braid relations, lifts of disjoint transpositions have the central commutator, and transposition lifts have order two. These relations identify this extension with $\mathrm{GL}_2(\mathbb F_3)$.


### Two further all-index consequences for Yablonskii–Vorob'ev {#proof-special--two-further-all-index-consequences-for-yablonskii-vorob-ev}


**Frobenius, torsion orders and rational factor degrees.** Every monic irreducible polynomial over $\mathbb F_2$ occurs as a divisor of some $\overline U_n$. For any element $t$ of the algebraic closure take $x^4+x=t$ and choose $y^2+y=x^3$. The point $(x,y)$ lies over a finite field and has odd order $m>1$, since $E$ has no nonzero geometric two-torsion. Thus $\psi_m(x)=0$ and $\overline U_{(m-1)/2}(t)=0$. Every irreducible polynomial with nonzero constant coefficient similarly occurs as a divisor of some $\overline V_n$, by first taking a cube root of its root. This proves in particular the unbounded degrees of the irreducible factors in characteristic two discussed by Kaneko and Ochiai in their Remark 14. Equivalently, unboundedness alone also follows at once from the squarefreeness of $\overline U_n$ and its growing degree, since there are finitely many monic polynomials of bounded degree over $\mathbb F_2$. [Kaneko–Ochiai, Remark 14](https://arxiv.org/pdf/math/0205178)

Because $\overline U_2=t^3+1$, the gcd identity implies $\overline V_n(1)=0$ precisely when $5\mid 2n+1$. A rational root of the monic integral $V_n$ would be an odd integer, so for $n\not\equiv2\pmod5$ the nonzero $Q_n$ residual has no irreducible cubic factor over $\mathbb Q$.

More quantitatively, if $2n+1=\ell\ge5$ is prime, every rational irreducible factor of $Q_n(x)/x^\epsilon$ has degree at least $\tfrac12\log_2(\ell-1)$. Let $z$ be a root of a degree-$h$ factor of $\overline V_n$. There is $t\in\mathbb F_{2^{3h}}$ with $t^3=z$: for odd $h$ cubing is bijective on $\mathbb F_{2^h}$, and for even $h$ the quotient $(2^{3h}-1)/(2^h-1)$ is divisible by 3. If $x^4+x=t$, Frobenius to exponent $6h$ fixes $t$ and carries $x$ to $x+b$ with $b\in\mathbb F_4$. As it fixes $b$, its square fixes $x$. Hence $x([2^{6h}]P)=x(P)$ for a point $P$ above $x$ of exact order $\ell$. This gives $\ell\mid 2^{6h}-1$ or $\ell\mid 2^{6h}+1$, proving $h\ge\log_2(\ell-1)/6$. Every monic rational factor of $V_n$ has the same degree after reduction modulo 2, and the factor correspondence triples its degree in the original residual.

**Discriminant sign characters.** For all $n\ge3$ the trace discriminant $\operatorname{disc}(R_n)$ has nonsquare rational class different from $-3$. Thus its group contains an odd permutation for every $n$, even when irreducibility at that index is unknown. Write $\sim$ for equality of positive rationals modulo squares and $A_j=|\operatorname{disc}(U_j)|$. Evaluate the bilinear identity defining $U_j$ at the roots of $U_{j+1}$ and then at the roots of $U_{j-1}$. The absolute resultant $|\operatorname{Res}(U_{j+1},U_{j-1})|$ occurs once in each product, and the adjacent resultants involving $U_j^2$ are squares. Since $D_{j+1}-D_{j-1}=2j+1$, division gives $A_{j+1}/A_{j-1}\sim(2j+1)^{2j+1}\sim 2j+1$. Accounting for a fixed zero changes the discriminant by a square. For a cubic-coordinate polynomial, the within-triple discriminants $-27\alpha_i^2$ and between-triple resultants give $\operatorname{disc}(U_n)\equiv(-3)^d\operatorname{disc}(V_n)\bmod \mathbb Q^{\times2}$. Scaling $V_n$ to $R_n$ also leaves its discriminant class unchanged. Therefore
$$ |\operatorname{disc}(R_n)|\ \sim\ 3^d\!\prod_{\substack{1\le j<n\\j\equiv n-1\ (2)}}(2j+1).$$
Choose a prime $n<p<2n$ of residue $2n-1\pmod4$. For $n\ge7$, its existence is the modulo-four consequence stated on the first page of Cullinan–Hajir. For $n=3,4,6$, take $p=5,7,11$ respectively; at $n=5$, the product is $5\cdot9$ and 5 suffices. The chosen prime occurs exactly once in the product and differs from 3. [Cullinan–Hajir, *Primes of prescribed congruence class in short intervals*](https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf)


### When the folded Yablonskii–Vorob'ev group determines the whole group {#proof-special--when-the-folded-yablonskii-vorob-ev-group-determines-the-whole-group}


For every $n\ge3$, let $K$ be the splitting field of $R_n$ and $d=\deg R_n$. If $\operatorname{Gal}(K/\mathbb Q)=S_d$, then $Q_n(x)/x^\epsilon$ has full splitting group $(C_3)^d\rtimes(S_d\times C_2)$. Thus the exact full-group conjecture reduces to the symmetric-group conjecture for $R_n$; the converse follows by projecting onto the triples.

The finite certificates already handle $n=3,5$. For every other $n\ge3$ there is a prime $n+2<p<2n$ such that $k=(2n+1-p)/2$ is not divisible by three. Choose residue 2 modulo 3 if $2n+1\equiv1\pmod3$ and residue 1 otherwise. The short arithmetic-progression prime estimate applied to $n+2$ covers $n\ge106706$; the sieve gives exactly $3,5$ as exceptions below that point. [Cullinan–Hajir, Theorem 1](https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf)

Write $N=(-1)^d R_n(0)$. Kaneko–Ochiai's lowest-coefficient formula implies $v_p(N)=k$. In detail, their numerator is $\prod_{j=1}^{n}(2j-1)!!$; each $j\ge(p+1)/2$ contributes exactly one copy of $p$. All denominator factors involve only 3 and double factorials through indices at most $\lceil n/3\rceil$, hence are $p$-units. Their normalization differs by a power of a cube root of $-4$ and therefore preserves this valuation. Put $r=p-1-n\ge2$. Their Corollary 13 gives $Q_n(x)\equiv x^{D_n-D_r}Q_r(x)\bmod p$; for the normalized polynomials this follows too by rescaling in an extension by a cube root of $-4$. As $p>2r-1$, the recurrence and bilinear identity inductively give squarefree $Q_j\bmod p$ and coprime adjacent pairs for $0\le j\le r$. Indeed the coefficient $-4$ in the recurrence and the coefficients $2j+1$ needed at steps $j<r$ are units. Thus $R_r\bmod p$ has at least one simple nonzero root over an unramified extension, and $R_n\bmod p=Y^{d-d_r}R_r(Y)$. Hensel lifting gives a unit root of $R_n$ in an unramified extension of $\mathbb Q_p$. Under the $S_d$ hypothesis choose any root $\alpha$ and a corresponding unramified place of $L=\mathbb Q(\alpha)$ at which $\alpha$ is a unit. [Kaneko–Ochiai, Theorem 1 and Corollary 13](https://arxiv.org/pdf/math/0205178)

Let $F=K(\zeta_3)$. Independence of the two quadratic characters above gives $\operatorname{Gal}(F/\mathbb Q)=S_d\times C_2$. The valuation at $p$ shows $N$ is a noncube in $\mathbb Q(\zeta_3)$, which is unramified at $p$. It remains a noncube in $F$, since otherwise the cyclic cubic field generated by its cube root over $\mathbb Q(\zeta_3)$ would be a subfield of an $S_d$-extension, whereas $S_d$ has no quotient of order three. The sign-free rotations of the triples over $F$ give a subspace $V\subseteq\mathbb F_3^d$. The product of any chosen cube roots of the $d$ roots of $R_n$ is a cube root of $N$. Its nontrivial action proves $V$ contains a vector of nonzero coordinate sum.

Suppose $V$ consists of constant vectors. For roots $\alpha_i$ and $\alpha_j$, the ratio of their chosen cube roots is then fixed by $V$, so $[\alpha_i]=[\alpha_j]$ in $F^\times/F^{\times3}$. If $3\mid d$, constant vectors have coordinate sum zero, a contradiction. Otherwise choose $e\in\{1,2\}$ with $de\equiv1\pmod3$. The equalities of classes give $[\alpha/N^e]=1$ in $F^\times/F^{\times3}$. Since $\operatorname{Gal}(F/L(\zeta_3))\simeq S_{d-1}$ has no cyclic cubic quotient either, $\alpha/N^e$ is already a cube in $L(\zeta_3)$. At the unramified unit-root place its valuation is $-ek\not\equiv0\pmod3$, which is impossible. Therefore $V$ contains a nonconstant vector. The action of transpositions gives the full coordinate-sum-zero subspace, and the existing vector of nonzero sum completes $V=\mathbb F_3^d$. The full quotient and full kernel prove the claim.


## Adler–Moser polynomials (Burchnall–Chaundy polynomials) {#proof-special--adler-moser-polynomials-burchnall-chaundy-polynomials}

**Contribution in these notes — Khai-Hoan Nguyen-Dang.** With every KdV integration constant independent, the arithmetic group is symmetric and the geometric group is alternating. The proof below gives both groups and the discriminant square class. It concerns the permutation group of the polynomial roots; differential Galois groups of the associated Schrödinger equations are a different object.

Keep all the independent KdV integration constants. Put $T_j=j(j+1)/2$, $K_j=\mathbb Q(q_3,q_5,\ldots,q_{2j-1})$, $A_0=1$, $A_1=X$. The monic Adler–Moser polynomial $A_j$ of degree $T_j$ satisfies
$$A_{j+1}'A_{j-1}-A_{j+1}A_{j-1}'=(2j+1)A_j^2.$$
The established polynomial construction has $A_{j+1}=P+u A_{j-1}$, with $P\in K_j[X]$ monic of degree $T_{j+1}$ and $u=q_{2j+1}$ an independent parameter. This also follows by subtracting two solutions of the displayed first-order equation. The integration constant can be chosen as the coefficient of $X^{T_{j-1}}$ after the higher coefficients are fixed. A rational rescaling or shift of that parameter over $K_j$ leaves its function field unchanged. The factor $2j+1$ is forced by the monic leading terms, since $T_{j+1}-T_{j-1}=2j+1$. See [Clarkson, *Vortices and Polynomials*, §2.2, equations (2.5)–(2.9), pp. 3–4 of the author text](https://arxiv.org/pdf/0901.0139), and [du Crest de Villeneuve, published §2, integration constants and Theorem 2.1](https://doi.org/10.1093/integr/xyx012).

**All-index arithmetic and geometric group.** For $j\ge2$ the polynomial $A_j(X)$ is irreducible over $K_j$ with arithmetic group $S_{T_j}$. Over $\overline{\mathbb Q}(q_3,\ldots,q_{2j-1})$ its group is $A_{T_j}$, the alternating group. The subscript on the latter denotes degree. At $j=1$ the polynomial is linear. This statement is about the generic constants; numerical specializations such as the Yablonskii–Vorob'ev polynomials have their own actions on the roots.

Initially $A_2=X^3+q_3$ has distinct roots and geometric group the cyclic group $A_3$. Adjacent polynomials are always coprime and squarefree generically. To see the induction, use $B=A_{j-1}$, $C=A_j$ and suppose $B,C$ are separable and coprime. At a root of $B$, the identity $P'B-PB'=(2j+1)C^2$ gives $P\ne0$. Thus $P,B$ are coprime. At any root $c$ of $C$, $B(c)\ne0$ and $P(c)+uB(c)\ne0$ because $u$ is transcendental over the splitting field of $C$. The new polynomial and $C$ are therefore coprime. The degree-$T_{j+1}$ rational map $x\mapsto P(x)/B(x)$ is separable in characteristic zero; its generic fibers are simple. This proves the inductive coprimeness and separability, including the initial pair $1,X$.

Suppose the geometric group of $C$ is $A_{T_j}$, which acts primitively on its $T_j$ roots for $j\ge2$. The finite critical points of $P/B$ are exactly those roots: its derivative is $(2j+1)C^2/B^2$, its poles in the affine line are simple, and $B,C$ are coprime. Each such point has ramification index three. Equality of two critical values defines a Galois-invariant equivalence relation on the roots of $C$, because $P/B$ has coefficients in the preceding parameter field. By primitivity, either every critical value is different or they all coincide. The latter would require a single fiber to have degree at least $3T_j>T_{j+1}$ for $j\ge2$. Hence each finite branch point has one ramified point of index three and all others unramified.

Over the algebraic closure of the preceding parameter field, the rational map is connected, hence its monodromy is transitive. Its finite branch cycles are 3-cycles, and those cycles generate the group because the loop around infinity is their inverse product. This may be seen over $\mathbb C$ after embedding the algebraic closure of the finitely generated field into $\mathbb C$. A nontrivial block system could only have each 3-cycle acting inside its blocks: permuting entire blocks of size greater than one with an element of order three would move at least six points. That would contradict transitivity of the generated group, so it is primitive. Jordan's theorem now gives the alternating group, since $T_{j+1}\ge6$; all the generators are even. This gives $A_{T_{j+1}}$ inside the geometric group over the full parameter field. [Dixon–Mortimer, *Permutation Groups*, Theorem 3.3E](https://doi.org/10.1007/978-1-4612-0731-3).

The discriminant calculation also identifies its sign. For \(j\ge2\), put \(F=A_{j+1}\), \(B=A_{j-1}\), \(C=A_j\), and let their degrees be \(a=T_{j+1}\), \(b=T_{j-1}\), \(c=T_j\). The identity
\[
F'B-FB'=(2j+1)C^2
\]
evaluated at the roots of \(F\) and \(B\), respectively, gives
\[
\operatorname{Res}(F,F')\operatorname{Res}(F,B)
 =(2j+1)^a\operatorname{Res}(F,C)^2,
\]
\[
(-1)^{b+ab}\operatorname{Res}(F,B)\operatorname{Res}(B,B')
 =(2j+1)^b\operatorname{Res}(B,C)^2.
\]
All denominators below are nonzero by generic coprimeness. Since
\(a-b=2j+1\), \(a+b=2c+1\), and
\[
\binom a2+\binom b2+b+ab
\equiv c+b=j^2\equiv j\pmod2,
\]
division and \(\operatorname{disc}(F)=(-1)^{a(a-1)/2}\operatorname{Res}(F,F')\) yield
\[
\frac{\operatorname{disc}(A_{j+1})}{\operatorname{disc}(A_{j-1})}
=(-1)^j(2j+1)^{2j+1}
\left(\frac{\operatorname{Res}(A_{j+1},A_j)}
{\operatorname{Res}(A_{j-1},A_j)}\right)^2.
\]
The constant case uses the convention \(\operatorname{disc}(1)=1\); equivalently begin the induction with \(\operatorname{disc}(X^3+q_3)=-27q_3^2\). Thus the square class is the rational constant
\[
\prod_{\substack{1\le j<n\\j\equiv n-1\pmod2}}(-1)^j(2j+1).
\]
It becomes square over \(\overline{\mathbb Q}\), so the geometric group is exactly alternating. It is nonsquare over \(\mathbb Q\) for every \(n\ge2\). For \(n\ge7\), Cullinan–Hajir's modulo-4 prime consequence gives a prime \(n<p<2n\) with \(p\equiv2n-1\pmod4\); it occurs exactly once in the displayed product. For \(n=3,4,6\), take \(p=5,7,11\), respectively. For \(n=5\), the product is 45, and for \(n=2\) the class is \(-3\). A rational nonsquare remains nonsquare in a purely transcendental extension. The arithmetic group is therefore \(S_{T_n}\). [Cullinan–Hajir, p. 1, modulo-4 consequence; Theorem 1 and Table 1](https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf).

For example,
\[
A_3=X^6+5q_3X^3+q_5X-5q_3^2,
\qquad
\operatorname{disc}(A_3)=5^5(q_5^3+729q_3^5)^2.
\]
Its generic arithmetic group is $S_6$ and its geometric group is $A_6$. More generally, if $\Delta_n$ denotes the displayed rational square class, the algebraic constant field in the splitting field is exactly $\mathbb Q(\sqrt{\Delta_n})$: the quotient of the arithmetic group by the geometric group has order two, and the discriminant already supplies that quadratic extension.


## Generalized Hermite and Okamoto polynomials for Painlevé IV {#proof-special--generalized-hermite-and-okamoto-polynomials-for-painleve-iv}


Use the physicists' Hermites $H_j$. Up to nonzero scalars the generalized Hermite polynomial $H_{m,n}$ is $\operatorname{Wr}(H_m,\ldots,H_{m+n-1})$. Clarkson writes $\Omega_{m,n}$ for the Wronskian with degrees $1,4,\ldots,3m-2$ and $2,5,\ldots,3n-1$, with either list allowed to be empty. His account specifies reindexings to the conventions of Okamoto and Noumi–Yamada. These degree lists fix the normalization used here. Durán proves simplicity of nonzero roots for consecutive Hermite degrees. Recent work of Roffelsen and Stokes studies real and imaginary roots of the Okamoto family. None of these geometric statements alone supplies the arithmetic groups below. [Clarkson, Definitions 2.2–2.3](https://arxiv.org/pdf/0901.0139), [Durán, consecutive Hermite degrees](https://arxiv.org/abs/2001.08464), [Roffelsen–Stokes, Journal of the London Mathematical Society](https://doi.org/10.1112/jlms.70329)

**313 finite arithmetic determinations.** Every nonconstant residual of $H_{m,n}$ for $1\le m,n\le12$ and of $\Omega_{m,n}$ for $0\le m,n\le12$ is irreducible after removal of its origin factor. Three residuals have degree zero. The supplied certificates compute the full splitting group of each of the other 310. Here is how to read the data.

A rational variable change $Z=2x$ gives the monic integral input $H_j(Z/2)$. Divide its Wronskian by its leading coefficient and write the result as $Z^r f(Z^e)$ with $f(0)\ne0$; the recorded $e$ is the maximal such exponent. All nonconstant residuals in the rectangle have $e=2$ or $4$. Set $d=\deg f$, $D=\operatorname{disc}(f)$, $N=(-1)^df(0)$. The group $B$ of $f$ is $S_d$ when $D$ is nonsquare and $A_d$ otherwise, except for the two sextics from $\Omega_{0,3}$ and $\Omega_{3,3}$. For those the group is $\operatorname{PGL}_2(\mathbb F_5)$ on six projective points. Their sextics are related by $Y\mapsto-Y$; one is
$$Y^6-28Y^5+260Y^4-1120Y^3+2800Y^2-11200Y+11200.$$
The standard degree-six resolvent associated with the exceptional $S_5\subset S_6$ has the linear factor $T+380800$ and an irreducible quintic. The sextic is irreducible, as witnessed by its squarefree irreducible reduction at 29. Its discriminant is $2^{61}5^97^3$, a nonsquare. The classical sextic group resolvent criterion yields the stated group; the verifier evaluates the integer resolvent and checks its factorization. Both **full degree-12** residuals have group $C_2^6\rtimes\operatorname{PGL}_2(\mathbb F_5)$. [Cohen, *A Course in Computational Algebraic Number Theory*, chapter 6](https://doi.org/10.1007/978-3-662-02945-9)

For $e=2$, the group is the full $\mathbb F_2^d\rtimes B$ unless $N$ is square or $N D$ is square with $B=S_d$. In the first case impose $\sum v_i=0$ and in the second $\sum v_i=\operatorname{par}(\sigma)$. The squareclass test applies also to the two exceptional sextics, whose simple index-two subgroup $A_5$ gives the same unique-quadratic-subfield property. The proof is the signed-kernel argument of the Gutkin section, here using $(-1)^{\deg h}h(0)$ for the finite-field norm. In the projective sextic cases, $\operatorname{PGL}_2(\mathbb F_5)$ is sharply triply transitive. For $1\le k<6$ it is consequently transitive on the subsets of size $k$, using complements for $k>3$. The span of the orbit of any nonconstant sign vector contains all coordinate differences, as needed.

For $e=4$ the signed shifts now take values in $(\mathbb Z/4)^d$ and the scalar conjugation $\chi\in\mathbb F_2$ acts on shifts by inversion. With $d>1$, all quartic-coordinate polynomials in the certified sample have trace group $S_d$. Suppose $D$ is not in the square class of $-1$. Then $(\sigma,\chi)$ ranges over $S_d\times C_2$. If $D$ has class $-1$, it ranges only over pairs with $\chi=\operatorname{par}(\sigma)$, since the squared discriminant character then cuts out $\mathbb Q(i)$. In either case every $v\in(\mathbb Z/4)^d$ occurs over those pairs unless the table records a parity constraint. For the three cases with that constraint, $N$ has the class $(-1)^cD$, with the recorded bit $c$, and
$$\sum_i v_i\equiv\operatorname{par}(\sigma)+c\chi\pmod2.$$
For $d=1$, the two quartics are $Z^4+12$ and $Z^4-20$, both with dihedral group $D_4$. Their constants give nontrivial nonsquare classes already in $\mathbb Q(i)$, and hence a cyclic degree-four Kummer extension over that field, with complex conjugation acting by inversion.

For the verification, a good prime $p\equiv1\pmod4$ and each monic modular factor $h_i$ of degree $d_i$ give a rotation exponent just as in the cubic case, with a fourth root of unity and symbol $N_i^{(p-1)/4}$ instead. The witnesses produce a vector with coordinates of opposite parity. Subtracting its image under a transposition gives a unit multiple of the corresponding coordinate difference. Any associated simultaneous inversion is harmless since the sign kernel is an additive subgroup. Conjugation thus gives all differences over $\mathbb Z/4$. A second vector with odd coordinate sum proves the full sign kernel in the unrestricted cases; in the three remaining cases the certified sum is 2 modulo 4 and the norm class gives the displayed upper bound. Each resulting group acts transitively on the full $ed$ roots. The integer Wronskians are recomputed using the normalized Jacobi Wronskian identity: for an increasing degree list $I$ of length at least two, take the Wronskian of the two normalized determinants from dropping its last or first degree and divide by the normalized determinant from dropping both and by the difference of their degrees. All these divisions are exact.


### The second Meixner parameter line {#proof-special--the-second-meixner-parameter-line}


For every $n\ge1$, $M_n(X;2,c)$ has group $S_n$ over $\mathbb Q(c)$. At $s=1-1/c\to0$ the preceding scaling $X/s$ gives $L_n^{(1)}(-X)/(n+1)$. Schur's computation of this specialized group gives a subgroup containing $A_n$. It remains to find an odd permutation. [Schur's $\alpha=1$ theorem summarized in the Journal of Number Theory](https://www.sciencedirect.com/science/article/abs/pii/S0022314X22000087), [DLMF recurrence relations](https://dlmf.nist.gov/18.22)

At $c=-1$ center the monic Meixner polynomial via $T=2X+2$ and restore monicity. The resulting $J_j$ satisfy $J_0=1$, $J_1=T$ and
$$J_{j+1}=TJ_j+j(j+1)J_{j-1}.$$
The polynomials $i^{-j}J_j(iZ)$ obey a real three-term recurrence with positive lower coefficients. They are characteristic polynomials of irreducible real symmetric tridiagonal matrices and therefore have simple roots. For $n=2m+\delta$, write $J_n=T^\delta B(T^2)$. The discriminant squareclass is $(-1)^mB(0)$, since the discriminants of the pairs give $4^m\prod_i y_i$ and the between-pair differences contribute a square. For $n=2m$, $B(0)=(2m)!$, a nonsquare by Bertrand's postulate for $m\ge1$. For $n=2m+1$, the recurrence for the derivative at zero gives
$$ B(0)=(2m+1)!\sum_{j=0}^m\frac{1}{2j+1}. $$
Indeed $J_{2m+1}'(0)=(2m)!+2m(2m+1)J_{2m-1}'(0)$, so division by $(2m+1)!$ telescopes. For odd $m$ the discriminant class is negative. For even $m\ge2$ an odd prime $n/3<p\le n/2$ with $p^2>n$ has valuation 2 in $n!$ and valuation $-1$ in the sum, since $p$ is the sole odd multiple contributing a denominator divisible by $p$. Nagura's short-interval theorem at $n/3$ provides such a prime for $n>75$. For $5\le n\le75$, $n\equiv1\pmod4$, the missing-prime cases are $n=5,9,21$. In these cases $B(0)$ respectively has $v_2=3$, $v_2=7$, and $v_3=7$. Thus every positive degree at least two has a nonsquare discriminant at this separable specialization and its generic group contains an odd permutation. This proves $S_n$; the linear case is immediate. [Nagura, *On the interval containing at least one prime number*](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_article)


### Every fixed rational Meixner probability parameter {#proof-special--every-fixed-rational-meixner-probability-parameter}


Keep $\beta$ indeterminate and fix $c\in\mathbb Q\setminus\{0,1\}$. For $n=2m+\delta\ge2$, the following gives the complete arithmetic group of $M_n(X;\beta,c)$ over $\mathbb Q(\beta)$.

| Fixed $c$ | Rational factors and group |
|---|---|
| $c=-1$ | There are $m$ pairs about $-\beta/2$ with group $W_m$. In odd degree the center is also a root. The nonzero-degree paired residual is irreducible. |
| $c=1/2$ or $2$, with odd $n$ | There is a rational root $\beta+n-1$ or $-2\beta-n+1$ respectively. The remaining polynomial is irreducible with group $S_{n-1}$. |
| Every other case | The polynomial is irreducible with group $S_n$, including even degrees at $c=1/2,2$. |

At $n=1$ all the polynomials are linear. For the customary Krawtchouk normalization take $\beta=-N$ and $c=p/(p-1)$. In particular, for every fixed rational $0<p<1$ and indeterminate $N$, the group is $S_n$ except at $p=1/2$, where the pairs have center $N/2$ and group $W_m$. These parameter statements do not determine groups at individual integral values of $N$. [DLMF, Meixner and Krawtchouk series](https://dlmf.nist.gov/18.20), [DLMF, recurrence relations](https://dlmf.nist.gov/18.22)

Set $a=c/(1-c)$, $s=1+2a$ and $b=c/(1-c)^2$. The monic polynomial is
$$F_n(X)=\sum_{k=0}^n\binom nk X^{\underline k}(\beta+k)_{n-k}(-a)^{n-k}.$$
Its tridiagonal recurrence has diagonal entries $a\beta+sj$ for $0\le j<n$, adjacent products $bj(\beta+j-1)$ for $1\le j<n$, and initial polynomial $F_0=1$. At $\beta=2/(bt^2)$, with $X=a\beta+Z/t$, the monic polynomials $D_j=t^jF_j$ satisfy
$$D_{j+1}=(Z-sjt)D_j-(2j+bj(j-1)t^2)D_{j-1}.$$
The specialization $t=0$ gives $H_j(Z/2)$ in the physicists' convention. Thus $G$ contains $W_m$ on $2m$ roots, with one fixed point when $n$ is odd. Also at $\beta=1-n$ the polynomial $F_n=X^{\underline n}$ splits into distinct rational roots. Hence the splitting field over $\mathbb Q(\beta)$ embeds in $\mathbb Q((\beta+n-1))$ and has rational field of constants.

For even $n$, $W_m$ is transitive and its only possible proper system of nontrivial blocks consists of its pairs. In any $G$-invariant such pairing, all sums minus $2a\beta$ are integral over $\mathbb Q[\beta]$ and bounded at infinity, including every conjugate, by the opposite limiting Hermite residues. The rational splitting place and transitivity force a common rational constant, as in the Charlier argument. The resulting symmetric centered roots would have zero third centered power sum. The coefficient of $\beta$ in this sum is
$$3bs\sum_{j=1}^{n-1} j(2j-n)=\tfrac12 bs\,n(n-1)(n-2).$$
At $s\ne0$ and $n\ge4$ this excludes the pairing and yields $S_n$ by primitivity and a transposition. The case $n=2$ is immediate from $W_1$. If $s=0$, all roots are paired about $a\beta=-\beta/2$, with an extra fixed root in odd degree by parity of the centered recurrence. This gives equality with $W_m$ and proves that case in every degree.

Now suppose $n=2m+1\ge3$ and $s\ne0$. If $G$ is transitive, its point stabilizer is transitive on the other $2m$ roots by $W_m$, yielding $S_n$. Otherwise the fixed point of $W_m$ is rational and the other $2m$ roots are a single orbit. A rational root is in $\mathbb Q[\beta]$ by monicity. At infinity the Hermite expansion then forces it to be $a\beta+c_0$, as only the zero Hermite residue permits a rational function of $t^{-2}$.

Its intercept equals $c_0=s(n-1)/3$. Indeed the symmetric characteristic matrix of $D_n$ has diagonal $sjt$ and adjacent entries $\sqrt{2j+bj(j-1)t^2}$, analytic near zero. The eigenvector $w$ for the simple zero eigenvalue at $t=0$ has odd coordinates zero and squared even coordinates $w_{2j}^2=4^{-j}\binom{2j}j$ after normalizing $w_0=1$. The derivative of that eigenvalue is $s\sum j w_j^2/\sum w_j^2$, since the off-diagonal derivatives vanish. For $u_j=4^{-j}\binom{2j}j$, elementary induction gives $\sum_{j=0}^m u_j=(2m+1)u_m$ and $\sum_{j=0}^m2j u_j=2m(2m+1)u_m/3$. The derivative is $2ms/3$, as asserted.

At $\beta=1-n$ the putative affine root takes the integer value $j_0=(n-1)(1-a)/3$ in $[0,n-1]$. At $\beta=2-n$ the displayed sum reduces to
$$X^{\underline{n-1}}(X-n+1-na).$$
If $a$ is nonintegral, $j_0+a$ is nonintegral and so must equal $n-1+na$. This forces $a=-1/2$, which was already handled as $s=0$. If $a$ is integral, the interval restriction gives $-2\le a\le1$. The values $a=-1,0$ yield no admissible $c$, leaving precisely $c=2,1/2$. For $c=1/2$ the value $X=\beta+n-1$ is indeed a root in odd degree: its $k$th hypergeometric term is
$$(-1)^k\binom nk (\beta)_n/[(\beta)_k(\beta)_{n-k}],$$
and reversal cancels the sum. Pfaff's identity $M_n(X;\beta,c)=c^{-n}M_n(-\beta-X;\beta,1/c)$ gives the stated affine root for $c=2$.

The remaining $2m$ roots form one orbit and contain $W_m$ as a permutation subgroup. Any invariant pairing again forces reflection symmetry about their mean. The mean of all $n$ roots is $a\beta+s(n-1)/2$, while the mean of the residual exceeds it by $s/6$. The coefficient of $\beta$ in the full second centered moment is $bn(n-1)$. Shifting the full third moment by $s/6$ and subtracting the fixed root's centered cube, which is independent of $\beta$, gives coefficient
$$\tfrac12 bs\,n(n-1)(n-3)$$
in the residual third centered moment. For $n\ge5$ it is nonzero, so the pair system fails and the residual has group $S_{n-1}$. For $n=3$, $W_1=S_2$ already gives the result.


### Fixed positive integral Gegenbauer parameters at prime indices {#proof-special--fixed-positive-integral-gegenbauer-parameters-at-prime-indices}


Let $\lambda\ge2$ be an integer and $m\ge1$. If $p=2m+2\lambda-1$ is prime, then the folded residuals
$$C_{2m+\delta}^{(\lambda)}(\sqrt Y)/(\sqrt Y)^\delta,\qquad \delta=0,1,$$
are both irreducible over $\mathbb Q$. For every fixed such $\lambda$, the two full residuals $C_{2m+\delta}^{(\lambda)}(X)/X^\delta$ are irreducible for every sufficiently large prime of this form. For $\lambda=2$ the result holds for **every** prime $p\ge5$.

To prove the folded assertion write $L=2m+\delta$. From the derivative and endpoint identities in the Gegenbauer generating function,
$$\left.\frac{d^j}{dx^j} C_L^{(\lambda)}(x)\right|_{x=1}
=2^j(\lambda)_j\binom{p+\delta+j}{L-j}.$$
For $0\le j<m$, $\delta+j<L-j<p$ and Lucas's congruence makes this an integer multiple of $p$. The leading coefficient $2^L(\lambda)_L/L!$ is a $p$-unit since $L<p$ and $\lambda+L-1<p$. Thus $x=1$ and $x=-1$ have multiplicities at least $m$ modulo $p$. Parity gives the remaining factor $x^\delta$, so the folded polynomial is a unit times $(Y-1)^m$ modulo $p$. Its value at $Y=1$ is $\binom{p+\delta}{L}$, of valuation one. Translation by 1 gives a $p$-Eisenstein polynomial. [DLMF, Gegenbauer representations](https://dlmf.nist.gov/18.5), [DLMF, derivative identities](https://dlmf.nist.gov/18.9)

The norm of $4x^2$ in its degree-$m$ folded root field, for a nonzero root $x$, follows from the constant and leading coefficients and equals
$$N_0(m)=\frac{(2m)!(\lambda)_m}{m!(\lambda)_{2m}}
=\frac{\prod_{j=1}^{\lambda-1}(m+j)}{\prod_{j=1}^{\lambda-1}(2m+j)},\qquad
N_1(m)=\frac{(2m+1)!(\lambda)_{m+1}}{m!(\lambda)_{2m+1}}
=\frac{\prod_{j=1}^{\lambda}(m+j)}{\prod_{j=2}^{\lambda}(2m+j)}.$$
A nonsquare $N_\delta$ makes $4x^2$ nonsquare in the folded field. The tower degree doubles, proving irreducibility in $x$.

When $\lambda=2$ these norm classes at $p=2m+3$ are $2(p-1)(p-2)$ and $p+1$. For $p\ge5$ the latter cannot be a square, as $p=t^2-1$ would force $p=3$. The former would require the coprime positive factors $p-2$ and $2(p-1)$ both to be squares. When $p\equiv1\pmod3$ the first is $2\pmod3$ and when $p\equiv2\pmod3$ the second is $2\pmod3$. This proves both full irreducibilities in that parameter.

For general fixed $\lambda\ge3$ and variable positive $m$, cancel every even-indexed denominator factor $2(m+j)$ against its corresponding numerator factor. The squareclass of $N_0(m)$ is represented by a constant power of 2 times a product of $2\lceil(\lambda-1)/2\rceil$ distinct integral linear polynomials in $m$. Those retained from the numerator have integral roots and the odd-indexed denominator factors have half-integral roots; inversion does not affect a squareclass. The same argument for $N_1(m)$ gives $2\lceil\lambda/2\rceil-1$ distinct factors. For degree at least three Siegel's theorem on the integral points of $y^2=f(m)$, with $f$ squarefree and integral, shows that only finitely many positive $m$ give a square. The sole remaining quadratic for $\lambda\ge3$ is $\lambda=3,\delta=0$. Its class $2(m+2)(2m+1)$ lies strictly between $(2m+2)^2$ and $(2m+3)^2$. Consequently outside finitely many indices for each fixed $\lambda\ge3$ a folded irreducible gives a full irreducible. This proves the prime-index assertion without claiming a numerical threshold. [The hyperelliptic form of Siegel's theorem](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/hyperelliptic-equation-over-function-fields/257B19914D45C19F80DE807A7239347D)

**All fixed-parameter-two groups through degree 998.** For $2\le j\le998$, let $m=\lfloor j/2\rfloor$, $\delta=j\bmod 2$. Every residual $C_j^{(2)}(x)/x^\delta$ is irreducible. Its rational splitting group on the $m$ opposite pairs is $W_m$ in 967 cases. The other 30 groups are as follows.

| Degree $j$ | Splitting group |
|---|---|
| $24,51,72,144,147,240,241,291,360,483,504,672,674,723,864$ | $\mathbb F_2^m\rtimes A_m$ |
| $13,33,48,61,97,141,193,253,321,397,481,573,673,781,897$ | $\{v\in\mathbb F_2^m:\sum v_i=0\}\rtimes S_m$ |

To connect these groups with the Gutkin computation, put $Z=2x$, $Y=Z^2-2$. The derivative formula $U_{j+1}'=2C_j^{(2)}$ and the critical-point parametrization above identify its folded polynomial with the Gutkin trace $R_{j+2}$, since $Y=2\cos(2\theta)$ at $x=\cos\theta$. Comparing leading coefficients gives the integral identity $C_j^{(2)}(Z/2)=Z^\delta R_{j+2}(Z^2-2)$. Thus the action on pairs is the certified trace action, and the square roots now adjoined are $\sqrt{y_i+2}$ for the trace roots $y_i$. Their product of radicands has the class $N=(-1)^m R_{j+2}(-2)\operatorname{lc}(R_{j+2})$. The sign-kernel proof in the Gutkin section applies with each monic modular factor $h$ contributing the character of $(-1)^{\deg h} h(-2)$. All tested $m>1$ admit a nonconstant kernel witness. For $m=1$ the two radicands are $2/3$ and $3/2$. The characters give an even kernel at exactly the 15 indices listed and show that all other sign kernels are full. This also supplies irreducibility at every listed index.

For an independent check the program reconstructs $R_{j+2}$ from the Gegenbauer three-term recurrence. Stieltjes's discriminant formula for $P_m^{(3/2,\delta-1/2)}$, the folded Jacobi polynomial up to rational scaling and a rational change of variable, gives the squareclass
$$
 D\sim
 \prod_{\substack{1\le k\le m\\ k\text{ odd}}}k
 \prod_{\substack{1\le k\le m\\ k\text{ even}}}(2k+3)(2k+2\delta-1)
 \prod_{\substack{1\le k\le m\\ m-k\text{ odd}}}(m+k+1+\delta).
$$
Rational changes of scale multiply discriminants by squares. The verifier compares this squareclass to direct integer discriminants through $j=98$, checks every modular factor with exact integer powers and gcds, and tests both $N$ and $ND$ in every degree. [DLMF quadratic transformations](https://dlmf.nist.gov/18.7), [Sawa–Uchida, Remark 3.2](https://www.jstage.jst.go.jp/article/jmath/71/3/71_831/_pdf#page=9)
