# Central potentials on even paths: every degree and both powers

Research proof, 13 December 2026. Exposition and deductions for the Polynomial
Arithmetic Atlas. No claim of historical priority is made.

<span id="central-path-power-groups-theorem"></span>

## 1. Polynomial, coefficient fields and complete answer

Define the monic Chebyshev polynomials of the second kind by
\[
 P_0(Z)=1,\qquad P_1(Z)=Z,\qquad
 P_{j+1}(Z)=ZP_j(Z)-P_{j-1}(Z).
\]
Thus \(P_j(Z)=U_j(Z/2)\). Let \(r,a,m\) be arbitrary positive integers,
let \(T\) be an indeterminate, and put
\[
 F_{r,a,m}(X,T)=P_{2r}(X^a)-T^mP_r(X^a)P_{r-1}(X^a).
 \tag{1.1}
\]
For \(a=m=1\), this is the characteristic polynomial of the unweighted
path on \(2r\) vertices after adding the diagonal potential \(T\) at
either central vertex. All the statements below concern \(\mathbb C(T)\)
and \(\mathbb Q(T)\), with \(T\) transcendental. They make no assertion
that every rational specialization of \(T\) is irreducible.

Write
\[
 W_r=S_r\wr C_2=(S_r\times S_r)\rtimes C_2
\]
in its action on the two blocks
\(\Omega_+=\{(+,1),\ldots,(+,r)\}\) and
\(\Omega_-=\{(-,1),\ldots,(-,r)\}\). In particular, \(W_1=C_2\).
Label the \(2ra\) roots by
\[
 (\delta,i,j),\qquad \delta\in\{+,-\},\quad 1\le i\le r,
 \quad j\in\mathbb Z/a\mathbb Z.
\]

**Theorem.** The polynomial (1.1) is irreducible of degree \(2ra\) over
\(\mathbb C(T)\), hence also over \(\mathbb Q(T)\), for every
\(r,a,m\ge1\). Its exact geometric group consists of the permutations
\[
 (\delta,i,j)\longmapsto
 \bigl(\sigma(\delta,i),j+e_{\delta,i}\bigr),
 \qquad \sigma\in W_r,
 \tag{1.2}
\]
where \(e\in(\mathbb Z/a\mathbb Z)^{2r}\) satisfies precisely:
\[
 \begin{cases}
 \displaystyle\sum_{\delta,i}e_{\delta,i}=0\pmod a,
       &r\text{ odd},\\[4pt]
 \displaystyle\sum_i e_{+,i}=\sum_i e_{-,i}=0\pmod a,
       &r\text{ even}.
 \end{cases}
 \tag{1.3}
\]
Thus, putting \(s_r=1\) for odd \(r\), and \(s_r=2\) for even \(r\),
\[
 G^{\mathrm{geom}}_{r,a,m}
 \cong (\mathbb Z/a\mathbb Z)^{2r-s_r}\rtimes W_r,
 \qquad
 |G^{\mathrm{geom}}_{r,a,m}|=2(r!)^2a^{2r-s_r}.
 \tag{1.4}
\]
The action in (1.2) specifies the semidirect product; for even \(r\),
the two block sums vanish separately.

Here is the entire arithmetic action, including its constant field. Set
\[
 M=\begin{cases}a,&4\mid r,\\2a,&4\nmid r.\end{cases}
 \tag{1.5}
\]
Choose \(c\in(\mathbb Z/M\mathbb Z)^\times\), reducing \(c\) modulo
\(a\) in the action on \(j\). The arithmetic group consists of all
\[
 (\delta,i,j)\longmapsto
 \bigl(\sigma(\delta,i),cj+e_{\delta,i}\bigr),
 \qquad \sigma\in W_r,
 \tag{1.6}
\]
with precisely the following conditions:
\[
 \begin{array}{c|c}
 r\bmod4&\text{conditions on }e\\\hline
 1,3&\displaystyle\sum_{\delta,i}e_{\delta,i}
                         \equiv(c-1)/2\pmod a\\[3pt]
 2&\displaystyle\sum_i e_{+,i}\equiv\sum_i e_{-,i}
                         \equiv(c-1)/2\pmod a\\[3pt]
 0&\displaystyle\sum_i e_{+,i}\equiv\sum_i e_{-,i}
                         \equiv0\pmod a.
 \end{array}
 \tag{1.7}
\]
In the first two rows, \(c\) is a unit modulo \(2a\), so it is odd and
\((c-1)/2\pmod a\) is well defined. The constant field of the splitting
field is exactly \(\mathbb Q(\zeta_M)\), and
\[
 |G^{\mathrm{arith}}_{r,a,m}|=
           2(r!)^2a^{2r-s_r}\varphi(M).
 \tag{1.8}
\]
For odd \(a\), of course, \(\mathbb Q(\zeta_{2a})=
\mathbb Q(\zeta_a)\). The formulas deliberately retain \(2a\) in order
to describe the action on a chosen \(a\)-th root of \(-1\) without an
extra convention. For \(a=1\), both arithmetic and geometric groups
are exactly \(W_r\), in every degree \(2r\).

The parameter exponent \(m\) does not occur in (1.2)–(1.8): **every
positive parameter power preserves the entire group and constant field**.

## 2. Graph identity and the two blocks

The recurrence defining \(P_j\) is also the determinant recurrence for
the adjacency matrix of a path on \(j\) vertices. Deleting a central
vertex of the path on \(2r\) vertices leaves paths on \(r-1\) and
\(r\) vertices. Expansion in the changed diagonal entry therefore gives
\[
 \det(ZI-A_{2r}-tE_{rr})
       =P_{2r}(Z)-tP_r(Z)P_{r-1}(Z).
 \tag{2.1}
\]
The elementary Chebyshev identity
\[
 P_{2r}=P_r^2-P_{r-1}^2
 \tag{2.2}
\]
follows by induction or from the sine formula. Consequently, writing
\(R_r=P_r/P_{r-1}\), the spectral map is the composition
\[
 \frac{P_{2r}}{P_rP_{r-1}}
        =R_r-\frac1{R_r}.
 \tag{2.3}
\]
The two block parameters are the roots \(y_+,y_-\) of
\[
 y^2-ty-1=0,\qquad y_-=-1/y_+.
 \tag{2.4}
\]
Over \(\mathbb C(y_+)\), the two degree-\(r\) factors are
\[
 P_r(Z)-y_+P_{r-1}(Z),\qquad
 P_r(Z)+y_+^{-1}P_{r-1}(Z).
 \tag{2.5}
\]
Neither the graph identity nor (2.3) by itself proves that the full wreath
product occurs. The branch-separation argument below supplies precisely
that missing step.

## 3. Every branch of the endpoint ratio is a transposition

Consecutive \(P_j\)'s are coprime. Each \(P_j\) has the simple real
roots \(2\cos(k\pi/(j+1))\), \(1\le k\le j\). Thus the rational map
\(R_r=P_r/P_{r-1}\) has degree \(r\), is unramified over zero and
infinity, and gives an irreducible generic equation
\(P_r(Z)-yP_{r-1}(Z)\) over \(\mathbb C(y)\). The irreducibility also
follows directly from coprimality and its being linear in \(y\).

Put \(H_r(Z,y)=P_r(Z)-yP_{r-1}(Z)\). The recurrence gives
\[
 (4-Z^2)P_r'=2(r+1)P_{r-1}-rZP_r.
\]
Combining it with the same formula at index \(r-1\) gives the exact
identity
\[
 (4-Z^2)\frac{\partial H_r}{\partial Z}
 =r(2y-Z)H_r+
   \bigl(2(r+1)+2ry^2-(2r+1)yZ\bigr)P_{r-1}.
 \tag{3.1}
\]
A multiple root has \(y\ne0\), since \(P_r\) is squarefree. It cannot
be \(Z=2\): there \(y=(r+1)/r\), while
\[
 H_{r,Z}\bigl(2,(r+1)/r\bigr)=(r+1)(2r+1)/6\ne0.
\]
Parity gives the same conclusion at \(Z=-2\). Every multiple root
therefore satisfies
\[
 Z=\frac{2ry+2(r+1)y^{-1}}{2r+1}.
 \tag{3.2}
\]
For a given branch value \(y\), this permits only one multiple root.
Differentiating (3.1) at such a root yields
\[
 (4-Z^2)H_{r,ZZ}=-(2r+1)yP_{r-1}(Z)\ne0.
 \tag{3.3}
\]
Thus that root is exactly double. Each branch value has one transposition
as its inertia generator. The monodromy is transitive and generated by
these transpositions; it is consequently \(S_r\). This includes the
trivial \(S_1\) when \(r=1\).

## 4. A strict annulus bound separates the two branch sets

For \(r\ge2\), the real Jacobi-matrix resolvent, or direct partial
fractions using the sine formula, gives
\[
 R_r(Z)=Z-\sum_{k=1}^{r-1}\frac{w_k}{Z-\lambda_k},\qquad
 \lambda_k=2\cos(k\pi/r),\quad
 w_k=\frac2r\sin^2(k\pi/r)>0.
 \tag{4.1}
\]
In particular,
\[
 \operatorname{Im}R_r(Z)=\operatorname{Im}Z
       \left(1+\sum_k\frac{w_k}{|Z-\lambda_k|^2}\right).
 \tag{4.2}
\]
On the real axis away from its poles, \(R_r'(Z)=
1+\sum_kw_k/(Z-\lambda_k)^2>0\). A critical point is therefore
nonreal. By (4.2), its critical value \(b\) is nonreal as well, and
\(\operatorname{Im}Z\) and \(\operatorname{Im}b\) have the same sign.
Taking imaginary parts in (3.2), evaluated at \(y=b\), gives
\[
 \operatorname{Im}Z=
 \frac{2r-2(r+1)/|b|^2}{2r+1}\operatorname{Im}b.
\]
It follows that every critical value satisfies the strict bound
\[
 \boxed{|b|^2>\frac{r+1}{r}>1.}
 \tag{4.3}
\]

Let \(B_r\) denote the finite branch set of \(R_r\). The splitting
field of the first polynomial in (2.5), over \(\mathbb C(y_+)\), is
ramified only at \(B_r\). The splitting field of the second is ramified
only at \(-1/B_r\). Both are unramified at zero and infinity. The two
branch sets are disjoint by (4.3). Their intersection is consequently
unramified at every point of the projective line. Riemann–Hurwitz implies
that this intersection is just \(\mathbb C(y_+)\). Thus their compositum
has group \(S_r\times S_r\) over \(\mathbb C(y_+)\).

For any seed root \(\alpha\), the rational expression
\(y=R_r(\alpha)\) belongs to the seed splitting field and satisfies
(2.4). Thus the outer quadratic field is contained in that splitting
field, and its nontrivial automorphism swaps the two factors. The full
group over \(\mathbb C(t)\) is exactly \(W_r\). The same block decomposition
gives the arithmetic upper bound \(W_r\) over \(\mathbb Q(t)\); equality
with the geometric subgroup proves that the seed splitting field is
regular over \(\mathbb Q\).

The case \(r=1\) is immediate from \(Z^2-tZ-1\); the branch-set argument
uses the empty branch set for its inner degree-one map.

## 5. Every multiplicative relation among the roots

Work over \(\mathbb C(t)\), and let \(L\) be the seed splitting field.
Write its roots as \(\alpha_{+,1},\ldots,\alpha_{+,r}\) and
\(\alpha_{-,1},\ldots,\alpha_{-,r}\), according to (2.5). The seed map
has only simple poles: the roots of \(P_rP_{r-1}\) are simple and
disjoint, and infinity is a pole of order one. Therefore \(L\) is
unramified above \(t=\infty\). At a place above infinity normalize
the valuation by \(v(t)=-1\).

Exactly one root has valuation \(-1\), namely the root tending to
infinity. Exactly one root has valuation \(+1\), namely the root tending
to zero, which is a simple zero of the denominator \(P_rP_{r-1}\).
All the other roots have valuation zero. The two block locations are
decisive:

* If \(r\) is odd, \(P_r(0)=0\) and \(P_{r-1}(0)\ne0\). The pole
  root lies in the block with \(y_+\sim t\), and the zero root in the
  other block, where \(y_-\sim-t^{-1}\). Thus the two nonzero valuation
  entries lie in different blocks.
* If \(r\) is even, \(P_{r-1}(0)=0\) and \(P_r(0)\ne0\). Both the
  pole root and the zero root lie in the block with large parameter
  \(y_+\sim t\). Thus the two nonzero entries lie in one block.

For an arbitrary positive integer \(a\), suppose
\[
 \prod_{\delta,i}\alpha_{\delta,i}^{u_{\delta,i}}
                    \in L^{\times a}.
 \tag{5.1}
\]
Apply every \(W_r\)-conjugate of the valuation just described. If \(r\)
is odd, these include a valuation difference between every element of
one block and every element of the other. Hence all
\(u_{\delta,i}\) are equal modulo \(a\). If \(r\) is even, they include
every difference of two entries within either block. Hence the exponents
are constant on each block modulo \(a\).

These necessary conditions are also sufficient. The total seed root
product is
\[
 \prod_{\delta,i}\alpha_{\delta,i}=P_{2r}(0)=(-1)^r.
 \tag{5.2}
\]
For odd \(r\), it is \(-1\), so every constant exponent vector is an
\(a\)-th-power relation over the algebraically closed constants. For
even \(r\), each separate block has product
\[
 \prod_i\alpha_{+,i}=\prod_i\alpha_{-,i}
                  =P_r(0)=(-1)^{r/2}.
 \tag{5.3}
\]
Consequently the relation module in \((\mathbb Z/a\mathbb Z)^{2r}\)
is exactly the constant vectors if \(r\) is odd, and the vectors constant
on each block if \(r\) is even. There is no unevaluated Kummer rank or
square-class question in this assertion.

Kummer duality now gives precisely the rotation subgroup (1.3), of
order \(a^{2r-s_r}\). Every seed permutation lifts subject only to those
relations. Equivalently, the Galois group embeds in the permutations
(1.2)–(1.3), and its degree is equal to the order of that upper bound.
This proves equality, including the indicated split geometric action.

The action is transitive. For odd \(r\), a rotation in any chosen
coordinate can be balanced in a different coordinate. For even \(r\),
it can be balanced in the same block, which has size \(r\ge2\).
Together with transitivity of \(W_r\), this proves irreducibility of
\(F_{r,a,1}\) over \(\mathbb C(t)\).

## 6. Arithmetic constants and the complete action

Let \(\beta_{\delta,i}^a=\alpha_{\delta,i}\). The roots of the powered
polynomial are \(\zeta_a^j\beta_{\delta,i}\). Its splitting field
contains \(\zeta_a\).

If \(r\) is odd, choose the roots so that
\[
 \prod_{\delta,i}\beta_{\delta,i}=\zeta_{2a}.
 \tag{6.1}
\]
This is possible because the \(a\)-th power of the product is \(-1\);
one selected root can be multiplied by a power of \(\zeta_a\).
Thus \(\mathbb Q(\zeta_{2a})\) is contained in the constant field.
An automorphism acting on \(\zeta_{2a}\) by exponent \(c\) changes
the product in (6.1) by \(\zeta_a^{(c-1)/2}\). This is exactly the
first row of (1.7).

If \(r\) is even, choose the product in each block to be the same
constant \(\lambda\), where
\[
 \lambda=\begin{cases}1,&4\mid r,\\\zeta_{2a},&r\equiv2\pmod4.
 \end{cases}
 \tag{6.2}
\]
This is possible separately in the two blocks by (5.3). Applying an
automorphism to these two products gives exactly the last two rows of
(1.7), including for automorphisms that swap the blocks.

These are all arithmetic restrictions. Indeed, the seed field is regular
with group \(W_r\). Over \(\mathbb Q(\zeta_M)\) the displayed norm
relations bound the radical degree by \(a^{2r-s_r}\). The already proved
geometric degree is equal to that bound. Hence there are no further
constants or further restrictions on \(e\), \(\sigma\) or \(c\).
This proves (1.5)–(1.8).

## 7. Every positive power of the parameter

At \(t=0\), the coordinate-power polynomial is \(P_{2r}(X^a)\).
The roots of \(P_{2r}\) are simple and nonzero, so this polynomial is
squarefree. Its splitting field over \(\mathbb C(t)\) is therefore
unramified at zero.

The extension \(\mathbb C(T)/\mathbb C(t)\), \(t=T^m\), is cyclic,
and every nontrivial intermediate extension is ramified at zero. Thus
its intersection with the coordinate-power splitting field is trivial.
Geometric base change preserves the complete group. Over rational
constants, the same formulas give the same arithmetic upper bound, and
the geometric degree and already present constants attain that bound.
Therefore both arithmetic group and constant field are preserved for
every \(m\ge1\). This completes the proof of every assertion in Section 1.

## 8. Small cases and the scope of specialization

For every positive \(m\):

| \((r,a)\) | Polynomial | Geometric group order | Arithmetic group order | Constant field |
|---|---|---:|---:|---|
| \((1,1)\) | \(X^2-T^mX-1\) | 2 | 2 | \(\mathbb Q\) |
| \((1,2)\) | \(X^4-T^mX^2-1\) | 4 | 8 | \(\mathbb Q(i)\) |
| \((2,1)\) | \(X^4-T^mX^3-3X^2+T^mX+1\) | 8 | 8 | \(\mathbb Q\) |
| \((2,2)\) | \(X^8-T^mX^6-3X^4+T^mX^2+1\) | 32 | 64 | \(\mathbb Q(i)\) |
| \((3,1)\) | \(P_6-T^mP_3P_2\) | 72 | 72 | \(\mathbb Q\) |
| \((3,2)\) | \(P_6(X^2)-T^mP_3(X^2)P_2(X^2)\) | 2304 | 4608 | \(\mathbb Q(i)\) |
| \((4,2)\) | \(P_8(X^2)-T^mP_4(X^2)P_3(X^2)\) | 73728 | 73728 | \(\mathbb Q\) |

At \((r,a)=(1,2)\), the geometric group is the transitive Klein four
group and the arithmetic group is the dihedral group of order eight.
At \((r,a)=(2,1)\), both groups are the dihedral group of order eight.

The transcendental parameter is essential. For example,
\[
 P_6(X)-P_3(X)P_2(X)
 =(X^2+X-1)(X^4-2X^3-2X^2+3X+1).
\]
This specialization at \(T=1\) is reducible, even though the generic
degree-six polynomial has exactly \(S_3\wr C_2\).

## 9. Sources and comparison

1. NIST Digital Library of Mathematical Functions,
   [§18.9, recurrence relations and derivatives](https://dlmf.nist.gov/18.9),
   especially Table 18.9.1 for the \(U_n\) recurrence; the identities used
   above are reproduced in the monic normalization.
2. M. Sawa and Y. Uchida, *Discriminants of classical quasi-orthogonal
   polynomials with application to Diophantine equations*, J. Math. Soc.
   Japan **71** (2019), 831–860,
   [DOI 10.2969/jmsj/79877987](https://doi.org/10.2969/jmsj/79877987).
   This is related predecessor work on adjacent orthogonal-polynomial
   discriminants. The present proof derives its branch statement directly;
   no uninspected statement about these central-path groups is attributed
   to that paper.
3. H. W. Lenstra, *Galois Groups of Radical Extensions*,
   [Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf),
   for Kummer duality.
4. The Atlas note *One moving diagonal potential: a complete factorization
   for every graph*, source
   `content/named-updates/2026-12-11-uniform-families/one-moving-graph-potential.html`,
   supplies the earlier general linear-pencil irreducibility framework.
   The present note determines the complete root action for the central
   potentials on all even paths, including every coordinate and parameter
   power. It does not promote the arbitrary-graph group record to complete.
5. R. Bacher, *Counting Invertible Schrödinger Operators over Finite Fields
   for Trees, Cycles and Complete Graphs*, Electron. J. Combin. **22**(4)
   (2015), P4.40,
   [DOI 10.37236/5183](https://doi.org/10.37236/5183).
   The introduction defines graph Schrödinger operators as adjacency
   matrices with diagonal potentials. It provides terminology and graph
   context, not the Galois groups proved here. Formula (2.1) above is
   proved directly by a cofactor expansion and needs no external graph
   theorem.

The finite verification script checks polynomial and derivative identities,
small discriminants and branch-set disjointness, and selected explicit
permutation-group orders. Those checks supplement the all-degree proof;
none is used to extrapolate an infinite statement.

The exact replay `verify_central_path.py` passed: 25 independent central-path
determinants, 25 doubling identities, 25 differential identities, 50 endpoint
derivative checks, 25 simple-fiber checks, 25 block norms, 11 squarefree
discriminants and inverse-branch comparisons, and 36 geometric/arithmetic
permutation-group calculations for \(1\le r,a\le6\). The structured output
is `central_path_verification.json`. A second independent mathematical review
checked the branch separation, valuation lattice, arithmetic constants and
parameter-power argument without finding a substantive gap.
