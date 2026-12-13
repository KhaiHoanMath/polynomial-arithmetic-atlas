# Continuous big q-Hermite at zero base: all shifts and both coordinate powers

Research note prepared 13 December 2026. This result completes a precise
scope of the continuous big q-Hermite entry. It does not determine all
nonzero exceptional bases or arbitrary rational spectral substitutions.
No historical-priority claim is made.

## 1. Definitions and complete geometric statement

Define the monic Chebyshev polynomials of the second kind by

\[
 R_0(Y)=1,\qquad R_1(Y)=Y,\qquad
 R_{j+1}(Y)=YR_j(Y)-R_{j-1}(Y).
\]

Thus \(R_j(Y)=U_j(Y/2)\). In the monic spectral coordinate \(Y=2x\), the
continuous big q-Hermite recurrence is

\[
 P_0=1,\quad P_1=Y-a,\quad
 P_{j+1}=(Y-aq^j)P_j-(1-q^j)P_{j-1}.
\]

At \(q=0\), this gives, for every \(n\ge1\),

\[
 P_n(Y;a,0)=R_n(Y)-aR_{n-1}(Y).
\tag{1}
\]

The recurrence is classical; see Koekoek--Swarttouw, equation (3.18.4),
printed page 104, or Floreanini--LeTourneux--Vinet, equation (13).
The specialization (1) follows directly from the recurrence, so no singular
basic-hypergeometric expression at \(q=0\) is being used.

For integers \(n,d,b\ge1\), a fixed complex number \(B\), and an
indeterminate \(t\), put

\[
 F_{n,d,b,B}(X,t)
 =R_n(B+X^d)-t^bR_{n-1}(B+X^d).
\tag{2}
\]

The polynomial has degree \(nd\) in \(X\). Define

\[
 h=
 \begin{cases}
 d,&R_{n-1}(B)=0,\\
 \gcd(d,b),&R_n(B)=0,\\
 1,&R_n(B)R_{n-1}(B)\ne0.
 \end{cases}
\tag{3}
\]

Consecutive \(R_j\) have no common zero, so these cases are disjoint and
exhaustive. For \(n=1\), the first case cannot occur.

**Theorem 1 (all shifts and both powers).** Over \(\mathbb C(t)\), the
Galois group of (2), in its natural action on the \(nd\) roots, is

\[
 G_{n,d,h}=
 \left\{v=(v_1,\ldots,v_n)\in(\mathbb Z/d\mathbb Z)^n:
       \sum_{i=1}^n v_i\equiv0\pmod h\right\}\rtimes S_n.
\tag{4}
\]

Here \(S_n\) permutes the coordinates. On labels
\((i,j)\in\{1,\ldots,n\}\times\mathbb Z/d\mathbb Z\), an element
\((v,\pi)\) acts by

\[
 (i,j)\longmapsto(\pi(i),j+v_i).
\tag{5}
\]

The order is \(n!d^n/h\). Every polynomial (2) with \(n\ge2\) is
irreducible. If \(n=1\) and \(B\ne0\), it is irreducible with group
\(C_d\). If \(n=1\) and \(B=0\), it has exactly \(h=\gcd(d,b)\)
irreducible factors over \(\mathbb C(t)\), each of degree \(d/h\).

In particular, at the native shift \(B=0\), every even \(n\ge2\) has the
rotation-sum-zero group \(G_{n,d,d}\), while every odd \(n\ge3\) has
\(G_{n,d,\gcd(d,b)}\). Every shift avoiding the zeros of
\(R_nR_{n-1}\) gives the full wreath product \(C_d\wr S_n\), independently
of \(b\).

## 2. An applicable criterion for rational pencils

The mechanism is not specific to a Chebyshev recurrence.

**Lemma 2 (a rational pencil of consecutive degrees).** Let
\(P,Q\in\mathbb C[Y]\) be coprime monic polynomials of degrees \(n,n-1\),
respectively. Suppose both are squarefree and the splitting group of
\(P(Y)-TQ(Y)\) over \(\mathbb C(T)\) is \(S_n\). For any \(B\in\mathbb C\)
and \(d,b\ge1\), the group of

\[
 P(B+X^d)-t^bQ(B+X^d)
\]

is (4), with the cases in (3) replaced by \(Q(B)=0\), \(P(B)=0\), and
\(P(B)Q(B)\ne0\), respectively.

This is a criterion with explicit hypotheses, not an assertion that every
rank-one matrix pencil has symmetric monodromy. Its proof computes the
entire Kummer relation subgroup, including relations that can appear after
the cyclic parameter substitution.

### Proof of Lemma 2

Write \(M\) for the splitting field over \(\mathbb C(T)\), and label the
roots of \(P(Y)-TQ(Y)\) by \(y_1,\ldots,y_n\). Put \(w_i=y_i-B\).
The roots of the composed polynomial before parameter substitution are
\(\zeta_d^j\beta_i\), where \(\beta_i^d=w_i\).

**The two unramified fibers.** At \(T=0\), the spectral polynomial is
\(P\), which is squarefree. Hence \(M/\mathbb C(T)\) is unramified there.
At infinity put \(s=T^{-1}\). The equation is

\[
 sP(Y)-Q(Y)=0.
\]

Each of the \(n-1\) simple roots of \(Q\) lifts to a distinct power series
in \(s\); the remaining root has a simple pole, with leading term
\(s^{-1}\). Thus the spectral splitting field is also unramified at
infinity. Every local expansion has integral exponents.

**The relation subgroup before substituting the parameter.** A vector
\(u\in(\mathbb Z/d\mathbb Z)^n\) is a relation if
\(\prod_iw_i^{u_i}\) is a \(d\)-th power in \(M\).

If \(Q(B)\ne0\), at a place over infinity precisely one \(w_i\) has
valuation \(-1\), and all the others have valuation zero. Transitivity
of \(S_n\) supplies such a place with any prescribed pole label.
Taking valuations of a relation therefore gives \(u_i=0\) modulo \(d\)
for every \(i\). The \(w_i\) are independent in
\(M^\times/M^{\times d}\).

If \(Q(B)=0\), precisely one \(w_i\) has a simple pole and one other
\(w_j\) has a simple zero at a place over infinity. The zero is simple
because \(Q'(B)\ne0\), \(P(B)\ne0\), and its expansion begins
\(sP(B)/Q'(B)\). Every ordered pair of distinct labels occurs, since
\(S_n\) is transitive on such pairs. Consequently every relation satisfies
\(u_i=u_j\pmod d\) for all \(i,j\). Conversely

\[
 \prod_iw_i=(-1)^n\bigl(P(B)-TQ(B)\bigr)=(-1)^nP(B)
\tag{6}
\]

is a nonzero constant, hence a \(d\)-th power in \(\mathbb C\).
The complete relation subgroup is therefore generated by
\((1,\ldots,1)\). Kummer theory gives precisely the kernel
\(\sum_i v_i=0\pmod d\). This is equality of relation subgroups,
not only a lower bound from valuations.

**The cyclic parameter substitution when \(P(B)\ne0\).** In both cases
with \(P(B)\ne0\), all the \(w_i\) are nonzero units above \(T=0\).
Adjoining their \(d\)-th roots is unramified there: over a complete
characteristic-zero local ring with algebraically closed residue field,
a unit has a \(d\)-th root by Hensel's lemma. The entire splitting field
of the composed polynomial is thus unramified at zero. Every nontrivial
subextension of \(\mathbb C(t)/\mathbb C(T)\), \(T=t^b\), is ramified at
zero, because this cyclic extension is totally ramified there.
The two fields are linearly disjoint. Substituting \(T=t^b\) therefore
does not alter the group.

**The complete descent calculation when \(P(B)=0\).** Here
\(Q(B)\ne0\), so the \(w_i\) are independent over \(M\). Put
\(\epsilon=(-1)^{n+1}Q(B)\); then

\[
 \prod_iw_i=\epsilon T.
\tag{7}
\]

The spectral field is unramified at zero, so \(M\) and
\(\mathbb C(t)\) are linearly disjoint and
\(M(t)/M\) is cyclic of degree \(b\). Suppose
\(\prod_iw_i^{u_i}=z^d\) for \(z\in M(t)\). If
\(\tau(t)=\zeta_b t\), then \(\tau(z)/z\in\mu_d\). Thus \(z\) is an
eigenvector for this cyclic action. The eigenspaces of

\[
 M(t)=M\oplus Mt\oplus\cdots\oplus Mt^{b-1}
\]

show that \(z=w t^j\) for some \(w\in M\) and \(0\le j<b\).
Necessarily \(b\mid jd\), and

\[
 \prod_iw_i^{u_i}=w^dT^{jd/b}.
\]

Using (7), and absorbing a constant into a \(d\)-th power, independence
over \(M\) forces

\[
 u_i\equiv jd/b\pmod d\qquad\text{for every }i.
\tag{8}
\]

Let \(h=\gcd(d,b)\). The integers \(jd/b\) with \(b\mid jd\), taken
modulo \(d\), are precisely the multiples of \(d/h\). Conversely (7)
supplies all these relations after \(T=t^b\). The exact relation subgroup
is generated by \((d/h)(1,\ldots,1)\), and its annihilator is precisely
\(\sum_i v_i=0\pmod h\). This proves that no further relations arise
from the parameter power, even when \(b\) and \(d\) share prime factors.

**The full permutation action.** The spectral projection is still
\(S_n\). In the constant-product case choose the radicals so that
\(\prod_i\beta_i\) is one fixed complex \(d\)-th root of (6).
In the numerator-root case normalize them so that

\[
 \left(\prod_i\beta_i\right)^{d/h}
   =\delta t^{b/h},\qquad \delta^h=\epsilon.
\tag{9}
\]

Multiplying one radical by a \(d\)-th root of unity permits this
normalization. Every lift of a spectral permutation preserves the
appropriate relation, so its rotation vector has sum zero modulo \(h\).
Above each permutation, the full Kummer kernel already has
\(d^n/h\) elements. Hence all the compatible lifts occur, proving (4).
In the case without a relation, the same counting gives the full wreath
product.

For \(n\ge2\), the kernel contains \(e_i-e_j\) for distinct labels.
It can therefore move between every pair of roots in a fixed block;
\(S_n\) moves between blocks. The action is transitive, proving
irreducibility. For \(n=1\), the cyclic action has the factor counts stated
in Theorem 1. This completes the proof. \(\square\)

## 3. Symmetric monodromy for the adjacent Chebyshev pencil

For completeness, the base group is proved here; it also appears in the
Atlas's earlier zero-base argument. Set

\[
 f_n(Y)=R_n(Y)/R_{n-1}(Y).
\]

The formula

\[
 R_j(2\cos\theta)=\frac{\sin((j+1)\theta)}{\sin\theta}
\tag{10}
\]

follows from the recurrence. Hence \(R_j\) has \(j\) distinct real roots
and consecutive polynomials are coprime. The rational map \(f_n\) has
degree \(n\), so its polynomial \(R_n(Y)-TR_{n-1}(Y)\) is irreducible over
\(\mathbb C(T)\). Equivalently,
\([\mathbb C(Y):\mathbb C(f_n(Y))]=n\).

At the poles \(a_k=2\cos(k\pi/n)\), \(1\le k<n\), the residue of
\(R_{n-2}/R_{n-1}\) equals

\[
 \frac{R_{n-2}(a_k)}{R'_{n-1}(a_k)}
 =\frac{2\sin^2(k\pi/n)}{n}>0.
\]

Thus

\[
 f_n(Y)=Y-\sum_{k=1}^{n-1}
       \frac{2\sin^2(k\pi/n)/n}{Y-a_k},
\]

and \(f_n'(Y)>0\) at every real point other than a pole. All poles,
including infinity, are simple; none is ramified. In particular neither
\(2\) nor \(-2\) is critical.

The recurrence, or differentiation of (10), gives

\[
 (4-Y^2)R_n'(Y)=-nYR_n(Y)+2(n+1)R_{n-1}(Y).
\]

Consequently

\[
 (4-Y^2)f_n'(Y)
 =2n f_n(Y)^2-(2n+1)Yf_n(Y)+2(n+1).
\tag{11}
\]

If \(c\) is critical and \(v=f_n(c)\), then \(v\ne0\) and

\[
 c=\frac{2nv^2+2(n+1)}{(2n+1)v}.
\tag{12}
\]

Thus a critical value determines its critical point uniquely.
Differentiating (11) at \(c\) gives

\[
 (4-c^2)f_n''(c)=-(2n+1)v\ne0.
\]

Every critical point is simple and distinct critical points have distinct
values. The local inertia at every branch value is therefore a single
transposition. The transitive monodromy group is generated by these
transpositions, hence is \(S_n\): the graph whose edges are the generating
transpositions is connected, and the edge transpositions of a connected
graph generate the full symmetric group. For \(n=1\), the map is the
identity and \(S_1\) is trivial. Lemma 2 now proves Theorem 1.

## 4. Complete arithmetic action at every rational shift

Assume \(B\in\mathbb Q\). There are no rational roots of any \(R_j\)
outside \(\{-1,0,1\}\). Indeed a rational root is an integer because
\(R_j\) is monic integral, while all its roots lie strictly between
\(-2\) and \(2\) by (10). Their occurrence and the necessary signs are
given explicitly below.

For the two exceptional cases define

\[
 \epsilon=
 \begin{cases}
 (-1)^nR_n(B),&R_{n-1}(B)=0,\\
 (-1)^{n+1}R_{n-1}(B),&R_n(B)=0.
 \end{cases}
\tag{13}
\]

At a rational exceptional shift, \(\epsilon\) is always \(1\) or \(-1\).
For the third case set \(\epsilon=1\). Retain \(h\) from (3) and put

\[
 \ell=
 \begin{cases}
 d,&\epsilon=1,\\
 \operatorname{lcm}(d,2h),&\epsilon=-1.
 \end{cases}
\tag{14}
\]

**Theorem 3 (arithmetic group and exact constants).** The algebraic
constant field of the splitting field of (2) over \(\mathbb Q(t)\) is
exactly \(\mathbb Q(\zeta_\ell)\). Its Galois group consists of precisely
the permutations

\[
 (i,j)\longmapsto\bigl(\pi(i),a j+v_i\bigr),
\tag{15}
\]

where \(\pi\in S_n\), \(v\in(\mathbb Z/d\mathbb Z)^n\), and
\(a\in(\mathbb Z/\ell\mathbb Z)^\times\), subject to

\[
 \sum_i v_i\equiv
 \begin{cases}
 0\pmod h,&\epsilon=1,\\
 (a-1)/2\pmod h,&\epsilon=-1.
 \end{cases}
\tag{16}
\]

In (15), \(a\) is reduced modulo \(d\). In the second line of (16),
\(\ell\) is even, every representative \(a\) is odd, and
\(2h\mid\ell\), so the expression is well defined modulo \(h\).
The group has order

\[
 \frac{n!d^n\varphi(\ell)}h.
\tag{17}
\]

For a nonexceptional rational shift this is the full group

\[
 (\mathbb Z/d\mathbb Z)^n\rtimes
 \bigl(S_n\times(\mathbb Z/d\mathbb Z)^\times\bigr),
\]

where units multiply every rotation coordinate. The description (15)--(16)
is retained in the negative-sign cases; replacing it by an unspecified
semidirect product can lose the arithmetic twist.

### Proof

The spectral splitting group after \(T=t^b\) is geometrically \(S_n\),
hence also arithmetically \(S_n\); it has constant field \(\mathbb Q\).
Call this field \(M_0\). The full splitting field contains \(\mu_d\),
as the quotient of two roots in a single block.

In the denominator-root case normalize
\(\prod_i\beta_i=\delta\), with \(\delta=1\) if \(\epsilon=1\) and
\(\delta=\zeta_{2d}\) if \(\epsilon=-1\). In the numerator-root case
use (9), taking \(\delta=1\) or \(\zeta_{2h}\), respectively. In both
cases the chosen normalization can be obtained by multiplying one
\(\beta_i\) by a suitable \(\zeta_d\)-power. Thus the splitting field
contains the asserted cyclotomic field as a subfield of constants.

To prove there are no further constants, first extend \(M_0\) by
\(\mathbb Q(\zeta_\ell)\). In the generic case, adjoining the \(n\)
radicals has degree at most \(d^n\). In an exceptional case, adjoin the
first \(n-1\) radicals, costing at most \(d^{n-1}\); the normalized
product relation then gives an equation of degree \(d/h\) for the last
radical. The degree over \(\mathbb Q(\zeta_\ell)(t)\) is at most
\(n!d^n/h\). Theorem 1 gives exactly that geometric degree. Equality
follows, and the constant field is exactly \(\mathbb Q(\zeta_\ell)\).

Let an automorphism act by \(\zeta_\ell\mapsto\zeta_\ell^a\) and by
\(\beta_i\mapsto\zeta_d^{v_i}\beta_{\pi(i)}\). If \(\epsilon=1\),
preservation of the normalized product relation gives the first
congruence in (16). If \(\epsilon=-1\), then

\[
 \frac{\delta^a}{\delta}=\zeta_h^{(a-1)/2},
\]

which gives the second congruence. The number of permitted rotations over
each \(a,\pi\) is \(d^n/h\). The degree just established shows that all
these permitted permutations occur. This proves the theorem. \(\square\)

### The rational exceptional shifts without any root tests

All entries below are valid for \(n\ge1\) when the displayed condition
makes sense. The denominator row \(B=0\) necessarily has \(n\ge2\).

| Shift | Condition | Case | \(h\) | \(\epsilon\) |
|---|---|---|---|---|
| \(B=0\) | \(n=2k\) | denominator root | \(d\) | \((-1)^k\) |
| \(B=0\) | \(n=2k+1\) | numerator root | \(\gcd(d,b)\) | \((-1)^k\) |
| \(B=1\) | \(n=3k\) | denominator root | \(d\) | \(1\) |
| \(B=1\) | \(n=3k+2\) | numerator root | \(\gcd(d,b)\) | \(-1\) |
| \(B=-1\) | \(n=3k\) | denominator root | \(d\) | \((-1)^k\) |
| \(B=-1\) | \(n=3k+2\) | numerator root | \(\gcd(d,b)\) | \((-1)^k\) |
| \(B=\pm1\) | \(n\equiv1\pmod3\) | generic | \(1\) | \(1\) |
| \(B\in\mathbb Q\setminus\{-1,0,1\}\) | every \(n\) | generic | \(1\) | \(1\) |

The table follows from \(R_{2k}(0)=(-1)^k\), \(R_{2k+1}(0)=0\),
the period-six values of \(R_j(1)\), and
\(R_j(-1)=(-1)^jR_j(1)\).

## 5. Boundary factors and instructive examples

For \(n=1\) and \(B=0\), write \(h=\gcd(d,b)\), \(d=hd_0\),
\(b=hb_0\). Over \(\mathbb Q(t)\) the exact irreducible factorization is

\[
 X^d-t^b=
 \prod_{e\mid h}t^{b_0\varphi(e)}
       \Phi_e\!\left(X^{d_0}/t^{b_0}\right).
\tag{18}
\]

Each factor has degree \(d_0\varphi(e)\). To see its irreducibility,
Theorem 3 gives the root action
\(j\mapsto aj+v\) with \(v\equiv0\pmod h\). Reduction modulo \(h\)
has exactly the orbits of units on residues, classified by the order of
\(\zeta_h^j\). They are precisely the factors in (18). The reduction
\((\mathbb Z/d\mathbb Z)^\times\to(\mathbb Z/h\mathbb Z)^\times\)
is surjective because \(h\mid d\). This also verifies the degree-one
edge cases of the arithmetic formula.

1. For \(n=2,d=2,B=0\), every \(b\ge1\) gives
   \(X^4-t^bX^2-1\). Its geometric group is the Klein four group;
   its arithmetic group is the dihedral group of order eight; and its
   exact constant field is \(\mathbb Q(i)\).
2. For \(n=3,d=b=2,B=0\), the polynomial is
   \(X^6-t^2X^4-2X^2+t^2\). Its geometric group is
   \(C_2^2\rtimes S_3\cong S_4\) in the six-point action, its arithmetic
   group has order 48, and the constants are \(\mathbb Q(i)\).
3. For \(n=4,d=2,B=0\), every \(b\ge1\) gives
   \(X^8-t^bX^6-3X^4+2t^bX^2+1\). Both groups are
   \(C_2^3\rtimes S_4\), of order 192, and the constant field is
   \(\mathbb Q\).
4. Every rational shift \(B=2\), every \(n\ge2\), and all \(d,b\ge1\)
   give the full geometric wreath product \(C_d\wr S_n\), with
   arithmetic constants \(\mathbb Q(\zeta_d)\) and group order
   \(n!d^n\varphi(d)\).

These are function-field conclusions with independent parameter \(t\).
They do not assert that every numerical specialization \(t=t_0\in\mathbb Q\)
has the same group.

## 6. Sources, antecedents, and verification scope

- R. Koekoek and R. F. Swarttouw, *The Askey-scheme of hypergeometric
  orthogonal polynomials and its q-analogue*, §3.18, equation (3.18.4),
  printed p. 104. [Author-hosted report](https://tudelft.roelofkoekoek.nl/documents/as98.pdf).
  The recurrence was checked directly; its classical normalization is
  the only external polynomial-family input used here.
- R. Floreanini, J. LeTourneux and L. Vinet, *An algebraic interpretation of
  the continuous big q-Hermite polynomials*, J. Math. Phys. 36 (1995),
  5091--5097, equation (13). [Versioned preprint](https://arxiv.org/pdf/math/9504217v1),
  [DOI](https://doi.org/10.1063/1.531216). The recurrence agrees with the
  normalization used above.
- H. W. Lenstra Jr., *Galois Groups of Radical Extensions*, Theorem 1.1.
  [Author-hosted notes](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf).
  This is the standard Kummer-theoretic input identifying the radical
  group with the annihilator of the multiplicative relation subgroup.
  The relation subgroup itself is proved in this note.
- The earlier Atlas note *Continuous big q-Hermite: exceptional bases*
  already proves \(\operatorname{Mon}(R_n/R_{n-1})=S_n\) and describes
  arbitrary compositions as \(\operatorname{Mon}((R_n/R_{n-1})\circ G)\).
  [Existing proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/continuous-big-q-hermite-exceptional-bases.html).
  The additional determination here is the complete relation lattice,
  all shifted input powers and all parameter powers, and the exact
  arithmetic action and constants at every rational shift.

The proof is unbounded and does not depend on a finite group computation.
The accompanying exact checks verify polynomial identities, sign tables,
small-degree boundary polynomials and the proposed permutation groups;
they are diagnostics, not a replacement for the argument above.
