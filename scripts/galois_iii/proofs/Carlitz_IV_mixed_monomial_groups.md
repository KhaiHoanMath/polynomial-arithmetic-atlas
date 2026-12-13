# Carlitz index four under every mixed monomial substitution

We determine the irreducibility, all geometric components, the complete geometric and arithmetic root permutation groups, and the exact arithmetic constant fields of every dominant integer monomial pullback of the residual index-four Carlitz polynomial. Sections I–II give the classification; Sections III–V give the complete proof, including all signed primitive directions, common spectral powers, parameter powers, and Möbius boundary cases. Section VII then determines the full raw index-four polynomial, including its forced binomial, the exact joint splitting field, and every arithmetic intersection.

Let
\[
 F(X,Q)=R_4(X^aQ^b,X^cQ^d),\qquad
 R_4(T,q)=1+q(3+4q+3q^2)T+q^4T^2,
\]
where \(a,b,c,d\in\mathbb Z\) and \(ad-bc\ne0\). Remove the smallest power of \(X\). Put
\[
 g=\gcd(|a|,|c|),\quad A=a/g,\quad C=c/g,\quad
 p=A+C,\quad s=A+3C,\quad n=b+d,\quad \delta=Ad-Cb.
\]
Thus \(\gcd(|A|,|C|)=1\). The polynomial is always irreducible over \(\mathbb Q(Q)\). It has two geometric irreducible factors exactly when \(gp\) and \(n\) are both even; otherwise it is geometrically irreducible.

All cyclic root coordinates below are modulo \(g\). An arithmetic automorphism acts on a radical root coordinate by \(j\mapsto wj+t_i\), where \(w\) is the cyclotomic exponent. Write \(\chi_3(w)=1\) for \(w\equiv1\pmod3\), and \(\chi_3(w)=-1\) for \(w\equiv-1\pmod3\); let \(e_3(w)\in\{0,1\}\) satisfy \(\chi_3(w)=(-1)^{e_3(w)}\). This notation is used only when the modulus includes 3. Set \(\gcd(m,0)=m\).

## I. Different parity: \(A,C\) have different parity

Here \(p,s\) are nonzero odd coprime integers. Set
\[
 h=|p|+|s|,\qquad
 \kappa=-\operatorname{sgn}(p)(b+d)-\operatorname{sgn}(s)(b+3d).
\]
Both \(h\) and \(\kappa\) are even. There are \(h\) folded roots \(Y_i\), with \(Y=X^g\); their group is \(S_h\), regular over \(\mathbb Q\). Label the \(gh\) roots by \((i,j)\), where \(1\le i\le h\) and \(j\in\mathbb Z/g\). Every group action has the form
\[
 (i,j)\longmapsto(\sigma i,wj+t_i),\qquad \sigma\in S_h.
\]
Put \(S=\sum_i t_i\).

### I(a). Odd \(g\)

Put \(d_0=\gcd(g,\kappa)\). The geometric group is
\[
 \{t\in(\mathbb Z/g)^h:S\equiv0\pmod{d_0}\}\rtimes S_h.
\]
Its order is \(g^h h!/d_0\). The constants are \(\mathbb Q(\zeta_g)\). The arithmetic group consists of the displayed actions with arbitrary \(w\in(\mathbb Z/g)^\times\), arbitrary \(\sigma\), and the same condition on \(S\). Its order is the geometric order times \(\varphi(g)\).

### I(b). Even \(g=2m\)

Set
\[
 d_1=\gcd(m,\kappa/2),\quad r=m/d_1,\quad d_*=2d_1,\quad
 e=\begin{cases}1&ps>0,\\0&ps<0.\end{cases}
\]
The rotation coordinates must all have the same parity; write
\[
 t_i\equiv z\pmod2\qquad(1\le i\le h).
\]
The constants are \(\mathbb Q(\zeta_\ell)\), where
\[
 \ell=\begin{cases}
 \operatorname{lcm}(g,3),&n\text{ even, or }r\text{ even},\\
 g,&n,r\text{ both odd}.
 \end{cases}
\]
The complete arithmetic group is given by arbitrary \(\sigma\in S_h\), \(w\in(\mathbb Z/\ell)^\times\), and the following exact congruences:
\[
 S-e(w-1)\equiv0\pmod{d_*}, \tag{I.1}
\]
with the additional condition
\[
 \begin{array}{c|c}
 \text{Case}&\text{Additional condition}\\ \hline
 n\text{ even}&(-1)^z=\chi_3(w)\\
 n\text{ odd},\ r\text{ even}&
 (-1)^{\,z+[S-e(w-1)]/d_*}=\chi_3(w)\\
 n,r\text{ odd}&\text{none}.
 \end{array} \tag{I.2}
\]
The integer quotient in (I.2) is well-defined modulo 2, since \(2d_*\mid g\) when \(r\) is even. The geometric group is precisely the subgroup obtained by setting \(w=1\). Its order is
\[
 h!\,\frac{m^h}{d_1}
 \begin{cases}2&n,r\text{ both odd},\\1&\text{otherwise}.\end{cases} \tag{I.3}
\]
The arithmetic order is (I.3) multiplied by \(\varphi(\ell)\).

## II. Same parity: \(A,C\) are both odd

Put
\[
 P=(A+C)/2,\quad S_0=(A+3C)/2,\quad h=|P|+|S_0|,
 \quad \epsilon\equiv\delta\equiv n\pmod2,\quad \epsilon\in\{0,1\}.
\]
Here \(P,S_0\) are coprime and have different parity, so \(h\) is odd. There are two blocks of \(h\) folded roots, and the full root set is labeled by \((\nu,i,j)\), where \(\nu\in\{+,-\}\), \(1\le i\le h\), and \(j\in\mathbb Z/g\). Every action has the form
\[
 (\nu,i,j)\longmapsto(\tau(\nu),\sigma_\nu(i),wj+t_{\nu,i}),
\]
where \(\tau\in C_2\), identified with \(0\) or \(1\), and \(\sigma_+,\sigma_-\in S_h\). Write \(T_\nu=\sum_i t_{\nu,i}\).

### II(a). Nonzero \(P,S_0\), so \(h\ge3\)

Set
\[
 k_0=\begin{cases}
 -\operatorname{sgn}(P)(b+2d),&PS_0>0,\\
 \operatorname{sgn}(P)d,&PS_0<0,
 \end{cases}
 \quad
 \eta=\begin{cases}1&PS_0>0,\\-1&PS_0<0,\end{cases}
 \quad e_\eta=(1-\eta)/2.
\]
Further put
\[
 d_1=\gcd(g,k_0),\quad r=g/d_1,\quad k=k_0/d_1,
 \quad \rho=\begin{cases}1&\eta=1,\\\zeta_{2d_1}&\eta=-1.\end{cases}
\]
The block sums always satisfy
\[
 T_+=T_-=:T\pmod g. \tag{II.1}
\]
The arithmetic constants and the remaining exact action conditions are as follows.

**If \(\epsilon=0\):**
\[
 K=\mathbb Q(\zeta_g,\rho,\sqrt{-3}),\qquad
 L=\operatorname{lcm}(g,3,\,2d_1\text{ if }\eta=-1).
\]
Here \(K=\mathbb Q(\zeta_L)\). For arbitrary \(w\in(\mathbb Z/L)^\times\),
\[
 T\equiv e_\eta(w-1)/2\pmod{d_1},\qquad \tau=e_3(w). \tag{II.2}
\]
For \(\eta=1\), the expression \(e_\eta(w-1)/2\) means zero.

**If \(\epsilon=1\) and \(r\) is odd:**
\[
 K=\mathbb Q(\zeta_g,\rho),\qquad
 L=\operatorname{lcm}(g,\,2d_1\text{ if }\eta=-1),
\]
and \(K=\mathbb Q(\zeta_L)\). The block switch \(\tau\) is arbitrary, while
\[
 T\equiv e_\eta(w-1)/2\pmod{d_1},\qquad w\in(\mathbb Z/L)^\times. \tag{II.3}
\]

**If \(\epsilon=1\) and \(r\) is even:**
\[
 K=\mathbb Q(\zeta_g,\gamma),\qquad
 \gamma=\begin{cases}\sqrt{-3}&\eta=1,\\
 \sqrt{-3}\,\zeta_{4d_1}&\eta=-1,
 \end{cases}
\]
and take
\[
 L=\begin{cases}\operatorname{lcm}(g,3)&\eta=1,\\
 \operatorname{lcm}(g,3,4d_1)&\eta=-1.
 \end{cases}
\]
For \(w\in(\mathbb Z/L)^\times\) and arbitrary \(\tau\in C_2\), the exact condition is
\[
 T-e_\eta(w-1)/2\equiv d_1\bigl(\tau+e_3(w)\bigr)\pmod{2d_1}. \tag{II.4}
\]
If two values of \(w\) induce the same automorphism of \(K\), they give the same set of root permutations; thus these formulas specify a set of actual permutations, with no multiplicity. In this last case the constant degree is
\[
 [K:\mathbb Q]=\begin{cases}
 \varphi(g),&\eta=1,\ 3\mid g,\\
 2\varphi(g),&\eta=1,\ 3\nmid g,\\
 \varphi(g),&\eta=-1,\ 3\mid g,\ 4\mid r,\\
 2\varphi(g),&\eta=-1\text{ otherwise}.
 \end{cases} \tag{II.5}
\]
For example, when \(g=2,d_1=1,\eta=-1\), one obtains \(K=\mathbb Q(\sqrt3)\), even though the intermediate folded quadratic cover is \(\sqrt{-3Q}\).

In all three cases \(\sigma_+,\sigma_-\) are unrestricted. The geometric subgroup is obtained by taking \(w=1\) in the displayed conditions. Its order is
\[
 \frac{g^{2h-1}(h!)^2}{d_1}
 \begin{cases}2&\epsilon=1,\ r\text{ odd},\\1&\text{otherwise}.\end{cases} \tag{II.6}
\]
The arithmetic order is (II.6) multiplied by \([K:\mathbb Q]\).

### II(b). A zero direction: \(P=0\) or \(S_0=0\), so \(h=1\)

The two radical coordinates are independent. The geometric group is
\[
 \begin{cases} C_g\wr C_2,&\epsilon=1,\\ C_g\times C_g,&\epsilon=0.\end{cases}
\]
For \(\epsilon=1\), the constants are \(\mathbb Q(\zeta_g)\), and all actions with arbitrary \(t_+,t_-\), arbitrary \(\tau\), and \(w\in(\mathbb Z/g)^\times\) occur. For \(\epsilon=0\), the constants are \(\mathbb Q(\zeta_{\operatorname{lcm}(g,3)})\), and all actions with arbitrary \(t_+,t_-\), \(w\in(\mathbb Z/\operatorname{lcm}(g,3))^\times\), and \(\tau=e_3(w)\) occur. Their arithmetic orders are respectively \(2g^2\varphi(g)\) and \(g^2\varphi(\operatorname{lcm}(g,3))\).

## III. Proof of the radical relation calculations

### III.1. Saturation and the general valuation argument

Write \(Y=X^g\). The rational parametrization is
\[
 q=\frac{3u-1}{3u(u-1)},\qquad T=-\frac{9u^3(u-1)}{3u-1},\qquad
 qT=-3u^2.
\]
The toric valuation lattice for \((q,T)\) has index 2; its only saturation is the square relation \(qT=-3u^2\). In the saturated coordinates \((u,\phi(u))\), where \(\phi=(3u-1)/(u-1)\), the divisor vectors include \((1,0)\) and \((0,1)\), so there are no additional toric power relations. Every full-rank pullback of this saturated torus is connected, as follows. For each positive integer N, the two divisor vectors show that no nontrivial product of the coordinates is an N-th power; Kummer theory therefore gives degree N² for the simultaneous N-th-root extension. Every full-rank torus isogeny is dominated by such an equal-power isogeny, by applying the adjugate of its integer exponent matrix. Its pullback is consequently connected as well.

Choose integers \(j,k\) with \(jA+kC=1\). On the root field,
\[
 Y=(-1)^j3^{2j-k}u^{3j-k}\phi(u)^{k-j}Q^{-(jb+kd)}. \tag{III.1}
\]
Put \(R=3j-k\) and \(S=k-j\). In case I,
\(pR+sS=2\); in case II,
\(PR+S_0S=1\).

We use the following cyclic-descent fact. If \(E/\mathbb C(t)\) is a regular splitting field disjoint from the cyclic extension \(\mathbb C(Q)/\mathbb C(t)\), where \(t=\alpha Q^m\), and \(a\in E\) becomes an \(N\)-th power in \(E(Q)\), then
\[
 a=b^N t^v\quad\text{for some }b\in E,\ v\in\mathbb Z.
\]
Indeed, an \(N\)-th root is an eigenvector for the cyclic parameter group, hence equals \(bQ^j\), and invariance forces \(Nj\) to be a multiple of \(m\).

Suppose \(\prod Y_i^{e_i}\) is a \(g\)-th power in a folded splitting field. Apply a folded permutation \(\sigma\) and divide; the exponent difference \(v=\sigma e-e\) has sum zero in each block on which \(\sigma\) acts. Formula (III.1) cancels the explicit powers of \(Q\). Cyclic descent followed by valuations over the zero fiber of \(f\) gives, up to a common sign,
\[
 2\sum_{i\in B}v_i\quad\text{in case I},\qquad
 \sum_{i\in B}v_i\quad\text{in case II}, \tag{III.2}
\]
where \(B\) ranges over every subset of the relevant block of size \(|s|\), respectively \(|S_0|\). The subsets arise by conjugating the two-cycle zero inertia. Comparing subsets differing in one index shows that \(2v_i\) are all congruent modulo \(g\) in case I, and that \(v_i\) are all congruent modulo \(g\) in case II.

For block size at least 3, the derived subgroup \(A_h\) is transitive. Thus the usual constant-difference homomorphism argument forces \(e\) to be constant modulo \(g/\gcd(g,2)\) in case I, and constant modulo \(g\) within each of the two blocks in case II. For case I with \(h=2\), the same conclusion follows directly from the index-two toric saturation. The initial \((Y,Q)\) pullback is connected because \(p\) is odd. Composing it with the equal-\(N\)-power torus cover has exactly two components if \(N\) is even and one if \(N\) is odd, by the component criterion. Therefore the toric relation module has order two for even \(N\) and order one for odd \(N\); its sole nontrivial generator is the intrinsic square relation \(Y^pQ^n=-3u^2\). The relation for \(Y_2\) then reduces to that for \(Y_1,Q\) using \(Y_1Y_2=Q^\kappa\).

The disjointness needed for cyclic descent holds because every nontrivial cyclic quotient of a symmetric block is ramified at a nonzero simple critical value. In case II the two blocks have disjoint such loci; hence no nontrivial quotient of their product can be ramified only at zero and infinity.

### III.2. Case I: the complete relation module

The folded norm is
\[
 \prod_{i=1}^hY_i=Q^\kappa. \tag{III.3}
\]
Since \(p\) is odd, define
\[
 v_i=u_iY_i^{(1-p)/2};\qquad Y_i=-3Q^{-n}v_i^2. \tag{III.4}
\]
For odd \(g\), every relation vector is constant, and (III.3) shows it is a relation exactly when \(g\mid\kappa e\). This gives I(a).

Let \(g=2m\). By III.1 every possible relation has the form
\[
 e_i=r+m\varepsilon_i,\qquad\varepsilon_i\in\{0,1\}.
\]
Writing \(E=\sum_i\varepsilon_i\), equations (III.3)--(III.4) give
\[
 \prod_iY_i^{e_i}=(-3)^{mE}Q^{\kappa r-nmE}
 \left(\prod_i v_i^{\varepsilon_i}\right)^{2m}.
\]
The folded \(S_h\)-field has no nontrivial cyclic subextension ramified only at zero and infinity. Consequently this is a geometric \(g\)-th power if and only if
\[
 g\mid\kappa r-nmE. \tag{III.5}
\]
Thus (III.5) gives every relation, not just necessary ones. Its annihilator is the exact radical Galois kernel. Equivalently, all \(t_i\) have common parity \(z\), and there exists \(k\in\mathbb Z/g\) such that
\[
 \sum t_i\equiv\kappa k\pmod g,\qquad z\equiv nk\pmod2.
\]
These are exactly the geometric congruences in I(b), and counting them gives (I.3).

For arithmetic, choose roots \(w_i^g=Y_i\) coherently so that
\[
 w_i^m=Zv_i,\qquad Z^2=-3Q^{-n}.
\]
Put \(W=\prod_iw_i\). Directly taking the norm of \(u\) in the equation \(f_{p,s}(u)=\lambda Q^\delta\) gives
\[
 W^m=\eta Q^{\kappa/2},\qquad
 \eta=-\operatorname{sgn}(ps)=(-1)^e.
\]
Let \(W_0=\zeta_g^{-e}W\). Multiplying one \(w_i\) by a suitable \(m\)-th root of unity normalizes
\[
 W_0^r=Q^{\kappa/(2d_1)}. \tag{III.6}
\]
An arithmetic automorphism sends \(Z\) to \((-1)^zZ\), and sends \(W_0\) to \(\zeta_g^{S-e(w-1)}W_0\). Equation (III.6) gives (I.1). If \(n\) is even, \(ZQ^{n/2}=\sqrt{-3}\), giving the first row of (I.2). If \(n\) is odd and \(r\) is even, put \(k=\kappa/(2d_1)\), which is odd; then
\[
 ZW_0^{r/2}Q^{(n-k)/2}=\sqrt{-3}.
\]
This gives the second row of (I.2). If \(n,r\) are odd, these two cyclic parameter covers have coprime quadratic behavior and yield no additional constant. The exact geometric order already proved, together with these explicitly present constants and the count of all permitted permutations, proves that the arithmetic group and constant field are exactly those stated.

### III.3. Case II: independent blocks and equal norms

Let
\[
 Z^2=-3Q^\epsilon,\qquad v=(n-\epsilon)/2.
\]
Over the intermediate quadratic field, the two factors are the saturated bilinear curve
\[
 1-3u-V+uV=0
\]
with
\[
 u=\pm\frac Z3Y^P Q^v,\qquad V=\pm ZY^{S_0}Q^{v+d}.
\]
The two signs correspond to the two primitive equations \(f(u)=\pm\lambda_0 ZQ^{(\delta-\epsilon)/2}\). Their symmetric groups are independent by the critical-value separation theorem. Their norms, obtained from the extreme Laurent coefficients of the displayed bilinear equation, are identical:
\[
 \prod_{i=1}^hY_{+,i}=\prod_{i=1}^hY_{-,i}=\eta Q^{k_0}. \tag{III.7}
\]
Section III.1 forces every radical relation to be constant separately on the two blocks, say \((r\mathbf1,s\mathbf1)\). By (III.7), it is a relation exactly when
\[
 g\mid k_0(r+s)\quad(\epsilon=0),\qquad
 g\mid2k_0(r+s)\quad(\epsilon=1). \tag{III.8}
\]
For the second assertion, the only cyclic subextension of the folded splitting field ramified only at zero and infinity is its block-switching quadratic field \(\mathbb C(\sqrt Q)\). Indeed, nonzero critical inertia normally generates both full symmetric blocks. The annihilator of (III.8) is precisely the equality of block sums together with their norm divisibility; counting yields (II.6), after including the folded group.

Choose radical roots \(w_{\nu,i}^g=Y_{\nu,i}\). The ratio of the two block products is a \(g\)-th root of unity, so the roots can be labeled so that both products are the same \(W\). They may then be normalized so that
\[
 W^r=\rho Q^k. \tag{III.9}
\]
This proves (II.1) and the basic congruence \(T\equiv e_\eta(w-1)/2\pmod{d_1}\).

If \(\epsilon=0\), the intermediate quadratic field is the constant field \(\mathbb Q(\sqrt{-3})\), so its action is exactly \(\tau=e_3(w)\). If \(\epsilon=1\) and \(r\) is odd, the quadratic cover and the radical norm cover are independent, giving (II.3). If \(\epsilon=1\) and \(r\) is even, \(k\) is odd and
\[
 \gamma=\frac{3W^{r/2}}{ZQ^{(k-1)/2}},\qquad \gamma^2=-3\rho.
\]
Taking \(\gamma=\sqrt{-3}\) when \(\eta=1\), and \(\gamma=\sqrt{-3}\zeta_{4d_1}\) when \(\eta=-1\), its transformation rule is
\[
 \frac{\gamma^\sigma}{\gamma}=\zeta_{2d_1}^{T}(-1)^\tau
 =\chi_3(w)\zeta_{4d_1}^{e_\eta(w-1)}.
\]
This is exactly (II.4).

All stated constants are therefore present. Conversely, the permutations satisfying the displayed conditions have order equal to the proved geometric order multiplied by the degree of the stated constant field. Actual arithmetic automorphisms inject into this set. The lower bound from the present constants and the geometric group equals that upper bound, so every allowed permutation occurs and there are no further constants. Formula (II.5) follows because \(\zeta_{4d_1}\in\mathbb Q(\zeta_g)\) exactly when \(4\mid r\) in the even-\(r\) case; adjoining the product of its missing quadratic class and \(\sqrt{-3}\) gives a single quadratic extension when at least one class is missing. If both classes are missing, they cannot cancel: when 3 does not divide g, the square-root-of-minus-three extension is ramified above 3, whereas the missing cyclotomic quadratic extension is ramified only above 2.

### III.4. The two Möbius directions

If \(P=0\), the primitive map is \(u^{\pm1}\). Formula (III.1) has exponent \(\pm1\) on \(\phi\), so each folded root has a simple zero or pole at \(u=1/3\) or \(u=1\). At the corresponding parameter values, the other folded root, associated with \(-u\), is finite and nonzero. The two resulting divisor vectors are \((1,0)\) and \((0,1)\).

If \(S_0=0\), the primitive map is \(\phi(u)^{\pm1}\). Formula (III.1) has exponent \(\pm1\) on \(u\); the same argument uses \(u=0,\infty\), whose primitive values are 1 and 3, while the other block has values \(-1,-3\). Again the divisor vectors give independent radical classes. Nonzero cyclic changes of the parameter are unramified at all these points. Therefore the radical kernel is the full \((C_g)^2\), with no constant relations. The quadratic intermediate field and the cyclotomic action give exactly II(b).


## IV. Primitive rational-map input, proved in every direction

In this section \((A,C)\) is primitive, as in the theorem. Put
\[
 p=A+C,\quad s=A+3C,\quad
 \varepsilon_0=\gcd(|p|,|s|)\in\{1,2\},\quad
 h=(|p|+|s|)/\varepsilon_0,\quad \delta=Ad-Cb.
\]
The folded polynomial has degree \(\varepsilon_0h\). Its group is \(S_h\)
when \(\varepsilon_0=1\). When \(\varepsilon_0=2\), its geometric group is
\(S_h\wr C_2\) for odd \(\delta\), and \(S_h\times S_h\) for even \(\delta\);
the arithmetic group is \(S_h\wr C_2\) in both cases, with constants
\(\mathbb Q\) and \(\mathbb Q(\sqrt{-3})\), respectively. For \(h=1\), interpret
\(S_1\) as the trivial group. We now prove all these assertions.

### IV.1. Rational parametrization and exact coordinate conversion

The identity
\[
 R_4=(q^2T-1)^2+3q(q+1)^2T
\]
gives a parametrization defined over \(\mathbb Q\):
\[
 q=\frac{3u-1}{3u(u-1)},\qquad T=-\frac{9u^3(u-1)}{3u-1},
 \qquad u=\frac{1-q^2T}{3(q+1)}.
\]
In particular \(qT=-3u^2\). Write \(\phi(u)=(3u-1)/(u-1)\). Then
\[
 q^aT^{-C}=(-1)^C3^{-(A+2C)}u^{-s}\phi(u)^p.
\]
Hence the rational projection associated with the monomial substitution is
\[
 f_{p/\varepsilon_0,s/\varepsilon_0}(u)^\varepsilon_0
 =\lambda Q^\delta,\qquad
 f_{r,t}(u)=u^{-t}\phi(u)^r,\qquad
 \lambda=(-1)^C3^{A+2C}.
\]
The passage between \(X\) and \(u\) over \(\mathbb Q(Q)\) is birational: \(u\) is rational in \(X,Q\), and integers \(j,k\) with \(ja+kc=1\) express \(X\) as a monomial in \(T,q,Q\). Thus these maps have exactly the same splitting fields and root permutation actions after relabeling the roots.

If \(A,C\) have different parity, \(\varepsilon_0=1\). If both are odd, \(\varepsilon_0=2\), and \(p/2,s/2\) have different parity. Moreover \(\lambda\) has square class \(-3\) in this latter case.

### IV.2. Primitive four-puncture maps

**Lemma.** If \(r,t\) are coprime, nonzero integers, the rational map
\[
 f(u)=u^{-t}\left(\frac{3u-1}{u-1}\right)^r
\]
has degree \(n=|r|+|t|\), geometric and arithmetic monodromy \(S_n\), and two nonzero finite simple critical values which are neither equal nor opposite.

Changing \((r,t)\) to \((-r,-t)\) replaces \(f\) by its reciprocal. We can assume \(r>0\).

The zero and pole fibers each have two points, with multiplicities \(|r|,|t|\). The corresponding inertia permutations have two coprime cycles. A transitive permutation group containing such a permutation is primitive: if a block meets both cycles, the length of its orbit divides both cycle lengths, so that it is fixed and contains both cycles; otherwise the block size divides both cycle lengths.

Away from \(0,1/3,1,\infty\), the critical equation is
\[
 3t u^2+(2r-4t)u+t=0.
\]
Its discriminant is \(4(r^2-4rt+t^2)\), which is nonzero for nonzero rational \(r/t\), because its possible zero ratios are \(2\pm\sqrt3\). Its roots are related by \(u\mapsto1/(3u)\), and
\[
 \phi(1/(3u))=3/\phi(u),\qquad
 f(1/(3u))=3^{r+t}/f(u).
\]
Thus equality or opposition of the two critical values would force
\[
 f(u)^2=\pm3^{r+t}. \tag{R4.1}
\]
We now exclude this in every case.

#### IV.2.1. Opposite signs

Write \(t=-v<0\). The critical equation becomes
\[
 3v u^2-(2r+4v)u+v=0.
\]
One root lies in \((0,1/3)\) and the other in \((1,\infty)\). At the latter, \(f(u)>3^r\); at the former, \(0<f(u)<3^{-v}\). The values are positive and unequal, proving the claim in this case.

#### IV.2.2. Positive signs: valuation reductions

Suppose \(r,t>0\) and (R4.1) holds. Work in an algebraic number field containing a critical point, and use valuations normalized by \(v_\ell(\ell)=1\).

If a prime \(\ell\ge5\) divides \(r\), it does not divide \(t\). The critical equation modulo \(\ell\) is \(t(3u-1)(u-1)=0\). Hensel lifting gives a unit critical point at which \(\phi(u)\) has nonzero valuation; the valuation of (R4.1) is then impossible. If \(\ell\ge5\) divides \(t\), it does not divide \(r\). There is a critical point with nonzero valuation of \(u\), while \(\phi(u)\) is a unit, again contradicting (R4.1).

At the prime 3, if \(3\mid r\), \(3\nmid t\), there is a unit critical point reducing to 1, for which \(v_3(\phi(u))<0\). Thus
\(2r v_3(\phi(u))-2t v_3(u)<0\), contrary to the positive valuation \(r+t\) of the right side of (R4.1). If \(3\mid t\), \(3\nmid r\), there is a critical point with \(v_3(u)=v_3(t)>0\) and \(v_3(\phi(u))=0\), giving the same contradiction. Finally, if neither integer is divisible by 3 and \(r+t\not\equiv0\pmod3\), there is a unit critical point reducing to \(t/(r+t)\ne1\). Both \(u\) and \(\phi(u)\) are units, again impossible.

Consequently \(r,t\) are powers of 2, and coprimality forces one to be 1. The congruence \(r+t\equiv0\pmod3\) forces the other to be \(2^j\) with \(j\) odd.

The transformation \(\theta(u)=\phi(u)/3\) is an involution and satisfies
\[
 f_{r,t}(\theta(u))=3^{r+t}/f_{t,r}(u).
\]
It preserves the possibility of equal or opposite critical values. We may therefore take \((r,t)=(2^j,1)\).

#### IV.2.3. The remaining powers of 2

For \(j=1\), the critical equation is \(3u^2+1=0\), and at its roots
\[
 f_{2,1}(u)=-\frac92(u+1).
\]
These are distinct nonreal numbers with sum \(-9\), so they are neither equal nor opposite.

For odd \(j\ge3\), write a negative critical point as \(u=-v\), choosing \(v>1/\sqrt3\). Then
\[
 r=2+\frac{3v+v^{-1}}2.
\]
Put
\[
 H(v)=r\log\frac{3v+1}{\sqrt3(v+1)}-\log(\sqrt3v).
\]
At \(v=1/\sqrt3\), \(H=0\). Treating \(r\) as the displayed function of \(v\), direct differentiation gives
\[
 H'(v)=\frac{3-v^{-2}}2\log\frac{3v+1}{\sqrt3(v+1)}>0
 \quad(v>1/\sqrt3).
\]
Thus \(|f(-v)|>3^{(r+1)/2}\). The reciprocal relation makes the other critical value have smaller absolute value than this geometric mean. Equation (R4.1) is impossible. This finishes the separation proof.

The two separated simple critical values give transpositions in the monodromy group. Primitivity and a transposition imply \(S_n\). The arithmetic group is contained in \(S_n\), so it too is \(S_n\), and the splitting field is regular over \(\mathbb Q\).

### IV.3. Cyclic changes of the parameter

The conclusion \(S_n\) is unchanged by \(t=\alpha Q^m\), for nonzero \(\alpha\in\overline{\mathbb Q}\) and nonzero integer \(m\). Indeed, the intersection of the splitting field with this cyclic cover is a cyclic quotient of \(S_n\) ramified only at 0 and infinity. The only possible nontrivial cyclic quotient is the sign quotient, which is ramified at either nonzero simple critical value. Hence the intersection is trivial. This also applies to \(n=2\).

### IV.4. Squaring the map and its two independent blocks

Consider \(f(u)^2=t\). Over \(\overline{\mathbb Q}(z)\), where \(z^2=t\), its two factors are \(f(u)=z\) and \(f(u)=-z\). Each has group \(S_n\). Their nonzero critical loci are disjoint, because the two critical values of \(f\) are neither equal nor opposite. In the joint Galois group, inertia at one such locus gives \((\tau,1)\), where \(\tau\) is a transposition; conjugating by the group supplies \(S_n\times1\). The other factor supplies \(1\times S_n\). Thus the joint group is exactly \(S_n\times S_n\), and over the squared parameter it is exactly \(S_n\wr C_2\).

The same proof remains valid after any cyclic power change of the parameter: a nonzero branch locus in one factor remains absent from the other, and the individual groups remain symmetric by Section IV.3.

Apply this to \(f(u)^2=\lambda Q^\delta\). If \(\delta\) is odd, the intermediate quadratic cover is regular over \(\mathbb Q\), its geometric group exchanges the two blocks, and both geometric and arithmetic groups are \(S_n\wr C_2\). If \(\delta\) is even, the intermediate quadratic extension is the constant extension \(\mathbb Q(\sqrt\lambda)=\mathbb Q(\sqrt{-3})\). The geometric group is the direct product and arithmetic conjugation exchanges its two blocks. This gives exactly the classification in Sections I–II.

When \(p/2\) or \(s/2\) is zero, the remaining exponent has absolute value 1. The map \(f\) is Möbius and the same conclusion follows directly from the quadratic equation \(f(u)^2=\lambda Q^\delta\).

## V. Geometric components and arithmetic irreducibility

For completeness, an irreducibility statement remains valid without \(\gcd(a,c)=1\). The curve's four toric valuation vectors in the \((q,T)\) coordinates are
\[
 (-1,3),\quad(-1,1),\quad(1,-1),\quad(1,-3).
\]
They span an index-two sublattice. Equivalently, on its rational function field,
\[
 q^rT^s\in\mathbb C(u)^{\times m}
 \quad\Longleftrightarrow\quad m\mid(r-s),\quad m\mid2s.
\]
This follows directly from the divisor valuations, since every degree-zero divisor on the projective line is principal. The saturated torus character is \(u\), with \(qT=-3u^2\); the remaining saturated torus coordinates have primitive valuation lattice. Therefore every full-rank monomial pullback has exactly two geometric components if both \(a+c\) and \(b+d\) are even, and otherwise has one. In the two-component case arithmetic conjugation of \(\sqrt{-3}\) exchanges the components. This proves arithmetic irreducibility for every full-rank monomial pullback, while Sections I–III determine the entire splitting group in every direction.

## VI. Exact examples and reproducible calculations

These examples are deductions from the uniform function-field theorem, not numerical specializations.

1. **Native square:** \(R_4(X^2,Q)\), of degree 4, has geometric and arithmetic group \(C_2\times C_2\). The parameters are case I, \(g=2,h=2,\kappa=-4,n=1,m=d_1=r=1\). The rotation kernel is the diagonal \(C_2\), and the folded \(S_2\) acts trivially on it. The splitting field is regular over \(\mathbb Q\).

2. **Native eighth power:** \(R_4(X^8,Q)\), of degree 16, has geometric group
\[
 C_8\rtimes_{3}C_2
 =\langle a,b:a^8=b^2=1,\ bab^{-1}=a^3\rangle
\]
of order 16. Its arithmetic group has order 128 and constants \(\mathbb Q(\zeta_{24})\). Indeed, the geometric radical kernel consists of \((t,3t)\), \(t\in\mathbb Z/8\); swapping the folded roots acts by multiplication by 3. The complete arithmetic root action is given by case I(b), with \(m=4,d_1=2,r=2\).

3. **A quadratic constant field \(\mathbb Q(\sqrt3)\):**
\[
 R_4(X^{10},X^{-6}Q)
\]
becomes the degree-12 polynomial
\[
3QX^{12}+X^8+4Q^2X^6+Q^4X^4+3Q^3
\]
after multiplication by \(X^8\). Here \((A,C)=(5,-3)\), \((P,S_0)=(1,-2)\), \(h=3,g=2,\epsilon=1,k_0=1,\eta=-1,d_1=1,r=2\). The geometric group has order 1152, and the arithmetic group has order 2304, with constants \(\mathbb Q(\sqrt3)\). In the arithmetic action, the two block sums agree. Geometrically their common value equals the block-switch parity modulo 2. The arithmetic constant \(\sqrt3\) reverses that constraint. Explicitly, the arithmetic group allows arbitrary \(\sigma_+,\sigma_-\in S_3\), arbitrary block switch \(\tau\in C_2\), and rotations \(t_+,t_-\in\mathbb F_2^3\) with equal coordinate sums. The geometric subgroup adds \(\sum t_+=\tau\).

4. **Same geometric order, regular arithmetic field:**
\[
 R_4(X^2,X^2Q)
\]
has degree 12, with \((A,C)=(1,1)\), \((P,S_0)=(1,2)\), \(h=3,g=2,\epsilon=1,k_0=-2,\eta=1,d_1=2,r=1\). Both geometric and arithmetic groups have order 1152; the splitting field is regular over \(\mathbb Q\).

5. **A boundary direction with full radical independence:**
\[
 R_4(X^{-g},X^gQ)
 =1+3Q+4Q^2X^g+(3Q^3+Q^4)X^{2g}
\]
has degree \(2g\). Its geometric group is \(C_g\wr C_2\), its constants are \(\mathbb Q(\zeta_g)\), and the arithmetic group has order \(2g^2\varphi(g)\). For \(g=2\), this is the full dihedral group of order 8 on four roots.

The exact symbolic checks and 400 finite congruence-model checks are recorded by `verify_carlitz4.py` and `carlitz4_verification.json`. The computation verifies the rational involutions, critical equation and discriminant, the small power-of-two case, closure and sizes of the stated arithmetic permutation sets, and the case-I relation-module annihilators. The proofs do not depend on the finite checks.

## VII. The full polynomial and its joint splitting field

We now complete the forced binomial as well as the residual. Retain all notation and cases from Sections I–V. The raw polynomial is
\[
 C_4(T,q)=(1+q^2T)R_4(T,q).
\]
The substitutions are \(T=X^aQ^b,q=X^cQ^d\), with \(ad-bc\ne0\). Write
\[
 J=a+2c,\qquad K=b+2d.
\]
If \(J=0\), the forced binomial is a nonzero coefficient-field unit, so the residual theorem is already the full answer. Assume henceforth \(J\ne0\), and put
\[
 j=|J|,\quad k=\operatorname{sgn}(J)K,\quad
 M=\operatorname{lcm}(g,j),\quad N=2M,\quad L=\operatorname{lcm}(2N,3).
\]
The companion roots satisfy \(X^j=-Q^{-k}\). Its root labels are \(z\in\mathbb Z/j\), distinct from the residual labels.

### VII.A. Complete joint root action

Choose
\[
 c_0\in(\mathbb Z/L)^\times,\qquad v\in\mathbb Z/N.
\]
Set \(e_3(c_0)=0\) if \(c_0\equiv1\pmod3\), and \(1\) otherwise. On the companion roots the action is always
\[
 z\longmapsto c_0z+\frac{c_0-1}{2}-kv\pmod j. \tag{C4.1}
\]
Use the following actions on the residual roots, simultaneously with (C4.1).

**Case I, odd \(g\):** choose arbitrary \(\sigma\in S_h\) and \(t_i\in\mathbb Z/g\) subject to
\[
 \sum_i t_i\equiv\kappa v\pmod g,
\]
and act by \((i,z)\mapsto(\sigma i,c_0z+t_i)\).

**Case I, even \(g\):** put \(e=1\) when \(ps>0\), and \(e=0\) otherwise. Choose arbitrary \(\sigma\in S_h\) and rotations with
\[
 t_i\equiv e_3(c_0)+nv\pmod2\quad\text{for all }i,\qquad
 \sum_i t_i\equiv e(c_0-1)+\kappa v\pmod g. \tag{C4.2}
\]
The root action is again \((i,z)\mapsto(\sigma i,c_0z+t_i)\).

**Case II(a), \(h\ge3\):** choose arbitrary \(\sigma_+,\sigma_-\in S_h\), and set
\[
 \tau\equiv e_3(c_0)+\epsilon v\pmod2,
\]
\[
 \sum_i t_{+,i}\equiv\sum_i t_{-,i}
 \equiv e_\eta\frac{c_0-1}{2}+k_0v\pmod g. \tag{C4.3}
\]
Then act by \((\nu,i,z)\mapsto(\tau(\nu),\sigma_\nu(i),c_0z+t_{\nu,i})\).

**Case II(b), \(h=1\):** set \(\tau\equiv e_3(c_0)+\epsilon v\pmod2\), take both rotations arbitrary, and use the same two-block action.

**The exact arithmetic Galois group is the image of all these explicitly allowed permutations. The exact geometric group is obtained by setting \(c_0=1\).** Repeated ambient pairs are simply the same permutation; the kernel and exact group orders below remove any ambiguity.

### VII.B. Exact orders and exact constant field

Define
\[
 H=\begin{cases}
 g^{h-1}h!,&\text{case I, odd }g,\\
 (g/2)^{h-1}h!,&\text{case I, even }g,\\
 g^{2h-2}(h!)^2,&\text{case II(a)},\\
 g^2,&\text{case II(b)}.
 \end{cases}
\]
Define the residual toric degree
\[
 e_R=\begin{cases}
 g/\gcd(g,\kappa),&\text{case I, odd }g,\\
 \operatorname{lcm}\bigl(g/\gcd(g,\kappa),\,2/\gcd(2,n)\bigr),&\text{case I, even }g,\\
 \operatorname{lcm}\bigl(g/\gcd(g,k_0),\,2/\gcd(2,\epsilon)\bigr),&\text{case II(a)},\\
 2/\gcd(2,\epsilon),&\text{case II(b)}.
 \end{cases}
\]
Put \(e_B=j/\gcd(j,k)\) and \(e_* =\operatorname{lcm}(e_R,e_B)\). Then
\[
 \boxed{|G_{\rm geom}|=H e_*.} \tag{C4.4}
\]
In particular the intersection of the geometric residual and binomial splitting fields has degree \(\gcd(e_R,e_B)\), and is exactly their common cyclic toric subcover.

The exact constant field is an explicit cyclotomic fixed field. Let \(D\) be the following subgroup of \((\mathbb Z/L)^\times\). First require
\[
 c_0\equiv1\pmod M. \tag{C4.5}
\]
Then require that the following linear congruences have a simultaneous solution \(v\in\mathbb Z/N\):
\[
 kv\equiv(c_0-1)/2\pmod j, \tag{C4.6}
\]
together with the appropriate residual conditions:
\[
\begin{array}{c|l}
\text{Case}&\text{Residual kernel conditions}\\ \hline
\mathrm{I},\ g\text{ odd}&\kappa v\equiv0\pmod g\\
\mathrm{I},\ g\text{ even}&nv\equiv e_3(c_0)\pmod2,\quad
 \kappa v\equiv-e(c_0-1)\pmod g\\
\mathrm{II(a)}&\epsilon v\equiv e_3(c_0)\pmod2,\quad
 k_0v\equiv-e_\eta(c_0-1)/2\pmod g\\
\mathrm{II(b)}&\epsilon v\equiv e_3(c_0)\pmod2.
\end{array} \tag{C4.7}
\]
There are at most 12 candidate residues \(c_0\) in (C4.5), because \(L/M\le12\). Every membership test is a system of at most three linear congruences in one integer. No polynomial factorization or field Galois computation is left in this prescription. Explicitly, a system \(a_i v\equiv b_i\pmod{m_i}\) is soluble exactly when every \(d_i=\gcd(a_i,m_i)\) divides \(b_i\), and the resulting unique residues
\[
 v_i\equiv(a_i/d_i)^{-1}(b_i/d_i)\pmod{m_i/d_i}
\]
agree pairwise modulo \(\gcd(m_i/d_i,m_j/d_j)\). A modulus 1 imposes no condition.

The constants and arithmetic order are
\[
 \boxed{K=\mathbb Q(\zeta_L)^D,\qquad
 |G_{\rm arith}|=H e_*\,\frac{\varphi(L)}{|D|}.} \tag{C4.8}
\]
The field in (C4.8), specified by its explicit subgroup of a cyclotomic Galois group, is an exact field determination, including diagonal quadratic cases.

### VII.C. Complete irreducible factorization

The residual is arithmetically irreducible. Geometrically it has one or two factors as classified in the residual theorem. Put \(d_B=\gcd(j,k)\). Up to a coefficient-field monomial, the companion has the arithmetic factorization
\[
 1+Q^kX^j
 =\prod_{r\mid2d_B,\ r\nmid d_B}
 \Phi_r\left(Q^{k/d_B}X^{j/d_B}\right).
\]
Each displayed polynomial is irreducible over \(\mathbb Q(Q)\), because its exponent vector \((j/d_B,k/d_B)\) is primitive. Its geometric factors are
\[
 Q^{k/d_B}X^{j/d_B}-\eta,\qquad \eta^{d_B}=-1.
\]
There is no common root between the residual and companion over \(\overline{\mathbb Q(Q)}\). Their original curves intersect in only finitely many torus points, and a full-rank monomial map is finite; such an intersection cannot dominate the indeterminate parameter line.

### VII.D. Proof of the joint action, including the intersection

Let \(P=Q^{1/N}\) and
\[
 E=\mathbb Q(\zeta_L)(P).
\]
Every automorphism of \(E/\mathbb Q(Q)\) is uniquely
\[
 \zeta_L\mapsto\zeta_L^{c_0},\qquad P\mapsto\zeta_N^vP.
\]
The companion root \(\beta=\zeta_{2j}P^{-Nk/j}\) gives (C4.1).

Over \(E\), the residual folded symmetric groups remain unchanged: their nonzero critical transpositions exclude an intersection with a cyclic parameter cover, and in case II the two blocks retain their disjoint nonzero branch loci. The valuation argument in the residual proof applies after this further parameter power as well. All its toric relations now become powers, so the remaining radical kernels are exactly the zero-sum rotation groups in case I, the all-even zero-sum group in even case I, the two separate zero-sum groups in case II(a), and the full two-coordinate group in case II(b). Including the symmetric permutations, their orders are exactly \(H\).

The coherent root products can be labeled as follows. In odd case I,
\[
 W=\prod_iw_i=P^{N\kappa/g}.
\]
In even case I, with \(m=g/2\), use
\[
 Z=\sqrt{-3}\,P^{-Nn/2},\qquad w_i^m=Zv_i,\qquad
 W=\zeta_g^eP^{N\kappa/g}.
\]
These labels are possible because their powers agree with the proved norm identities; individual roots can be multiplied by the appropriate roots of unity to enforce them. The action on \(Z\) gives the common parity in (C4.2), and the action on \(W\) gives its sum condition.

In case II, use
\[
 Z=\sqrt{-3}\,P^{N\epsilon/2}.
\]
Its sign determines the block switch. For case II(a), the two block products can be chosen to equal
\[
 W=\zeta_{2g}^{e_\eta}P^{Nk_0/g},
\]
which gives (C4.3). For case II(b) there is no product relation.

Every automorphism of \(E\) extends to the Galois compositum of \(E\) with the residual splitting field. The allowed residual permutations over a fixed \((c_0,v)\) form a coset of the group of order \(H\), already proved to occur over \(E\). Therefore every displayed permutation occurs. This establishes the complete image description without assuming disjointness of the residual and companion fields.

For \(c_0=1\), an ambient pair acts trivially on all roots exactly when \(e_R\mid v\) and \(e_B\mid v\), equivalently \(e_*\mid v\). The geometric image of the toric part has order \(e_*\), proving (C4.4). In the arithmetic kernel, the cyclotomic action must be trivial modulo both \(g\) and \(j\), giving (C4.5); triviality of the shifts gives exactly (C4.6)--(C4.7). Its projection to the cyclotomic Galois group is therefore precisely \(D\). Consequently the constants are the fixed field \(\mathbb Q(\zeta_L)^D\), and the arithmetic order is the geometric order times its degree, proving (C4.8).


## VIII. Provenance and scope

The polynomial normalization comes from the Carlitz descent-major-index sum;
the accompanying verifier checks the factorization of its 24-term index-four
sum into \((1+q^2T)R_4(T,q)\). The source is D. Foata, *Eulerian Polynomials:
from Euler's Time to the Present* (2010), Sections 5–6,
[DOI 10.1007/978-1-4419-6263-8_15](https://doi.org/10.1007/978-1-4419-6263-8_15),
[author's PDF](https://irma.math.unistra.fr/~foata/paper/pub117EulerUlam.pdf).
The repository scope audited was the Polynomial Arithmetic Atlas snapshot
[commit 28b4057](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/28b405798c46c0d9781b30aacadc05e4d4adab0f).
Its existing native-coordinate theorem is consistent with all corresponding
specializations of the formulas above. The mixed-coordinate results proved
here concern index four; higher-index mixed-coordinate groups retain their
separate scope.

`carlitz4_group.py` evaluates every stated residual and raw case using integer arithmetic and
Euler's totient function. `verify_carlitz4.py` supplies exact symbolic checks
and finite closure, order, and annihilator checks; those checks supplement
the proof and are not used to infer any uniform assertion. The additional `verify_carlitz4_raw.py` checks 3,600 residual native-power orders and 128 complete native-power permutation images against the previously published coordinate-power theorem, as well as 4,096 linear-congruence systems against brute force; all pass.
