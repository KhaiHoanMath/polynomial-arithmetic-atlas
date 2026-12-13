# Binomial-tree unit potentials and every input power

Research proof, 13 December 2026. All fields here are number fields over
\(\mathbb Q\); there is no indeterminate parameter. The unpowered theorem
is also a consequence of Jones--Manes (2014), explained in Section 8.
The complete all-power action is a deduction proved here. No historical
priority claim is made.

Define
\[
 P_0=X,\quad Q_0=1,\qquad
 P_{r+1}=P_r^2-Q_r^2,\quad Q_{r+1}=P_rQ_r,
\]
and put \(f_r^-=P_r-Q_r\), \(f_r^+=P_r+Q_r\). Then
\(H=X-X^{-1}\) satisfies \(H^{\circ r}=P_r/Q_r\), and
\[
 f_r^-(X)=X^{2^{r-1}}f_{r-1}^-(X-X^{-1})\quad(r\ge1).
\]
Write \(W_r\) for the full automorphism group of the rooted binary tree
of height \(r\), acting on its \(2^r\) leaves. Thus
\[
 W_0=1,\quad W_r=C_2^{\,2^{r-1}}\rtimes W_{r-1},
 \qquad |W_r|=2^{2^r-1}.
\]

## 1. Complete theorem over the rational numbers

**Theorem 1.** For every \(r\ge0\), both \(f_r^-\) and \(f_r^+\)
are irreducible of degree \(2^r\). Their splitting fields coincide;
call the field \(K_r\). Their exact Galois group is \(W_r\) in
its natural leaf action. The field \(K_r\) is totally real and
unramified at \(2\). Moreover,
\[
 P_{r+1}=f_r^-f_r^+
\]
is the complete irreducible factorization of \(P_{r+1}\), and its
splitting group is \(W_r\), acting diagonally on the two orbits.

Fix \(r\ge1\), \(d\ge1\), and put \(N=2^r\), \(M=N/2\).
For \(1\le j\le r\), let \(D_j\) be the positive squarefree
part of \(A_{j+1}\), from the sequence in Section 2. These are pairwise coprime integers greater
than one, all congruent to five modulo eight. Define the explicit set
\[
 J_d=\{j:1\le j\le r,\ D_j\mid d\},\qquad s_d=|J_d|.
\]
There is no undetermined square-class rank. Let \(\chi_j(\sigma)\)
be the sign of the permutation induced by \(\sigma\in W_r\)
on the \(2^j\) vertices at level \(j\).

**Theorem 2.** Both \(f_r^-(X^d)\) and \(f_r^+(X^d)\) are
irreducible over \(\mathbb Q\), of degree \(Nd\), and their
splitting fields coincide. On root labels \((i,k)\), the exact
permutations are
\[
 (i,k)\longmapsto(\sigma(i),uk+v_i),
\]
where \(\sigma\in W_r\), \(u\in(\mathbb Z/(2d))^*\),
\(v\in(\mathbb Z/d)^N\), subject precisely to
\[
 \sum_{i\in C}v_i=(u-1)/2\pmod d
       \quad\text{for every sibling pair }C,
\]
and
\[
 \chi_j(\sigma)=(D_j/u)\qquad(j\in J_d).
\]
The quadratic Kronecker symbol is used in the level-character equations. The exact order is
\[
 \boxed{|W_r|\varphi(2d)d^{N/2}/2^{s_d}.}
\]
The right side of the sibling-pair equation uses the odd residue modulo \(2d\); reduce
\(u\) modulo \(d\) in the root action. For dyadic \(d\), \(J_d\) is
empty. For \(r=1\), the sole exceptional condition is \(5\mid d\).

The boundary \(r=0\) is excluded from Theorem 2: it gives the binomials \(X^d-1\) and \(X^d+1\), with their usual cyclotomic factorizations.

## 2. Pairwise coprime critical norms

Define positive integers
\[
 A_0=C_0=1,\qquad A_{j+1}=A_j^2+C_j^2,\quad C_{j+1}=A_jC_j.
\]
The first values of \(A_j\) are \(1,2,5,29,941,969581\). Induction gives
\[
 \gcd(A_j,C_j)=1,\qquad C_j=\prod_{k=1}^{j-1}A_k\quad(j\ge1).
\]
Thus all \(A_j\), \(j\ge1\), are pairwise coprime. For \(j\ge2\),
\(A_j\) is odd and \(v_2(C_j)=1\), so the critical recurrence gives
\[
 A_j\equiv5\pmod8\qquad(j\ge2).
\]
Each is nonsquare, and their classes in \(\mathbb Q^*/\mathbb Q^{*2}\)
are independent by pairwise coprimality.

The values \(P_r(2\mathrm i)\), \(Q_r(2\mathrm i)\) lie on
perpendicular real and imaginary axes, with absolute values
\(A_{r+1}\), \(C_{r+1}\). This follows directly from the defining recurrence, starting
with \(2\mathrm i\) and \(1\). Consequently, for roots \(\alpha_i\)
of \(f_r^-\),
\[
 \prod_i(\alpha_i^2+4)
 =f_r^-(2\mathrm i)f_r^-(-2\mathrm i)=A_{r+2}.
\]
All roots of \(f_r^-\) are distinct and real. A real parent \(a\)
has two distinct real preimages under \(H\), the roots of
\(X^2-aX-1\); one is positive and one negative. Both inverse
branches are injective, and different parents have disjoint preimages.
Induction starts with the root \(1\) of \(f_0^-\).

## 3. The two-group norm test and the unpowered group

**Lemma 3 (the transitive form of Stoll's invariant-vector lemma).**
Let a finite \(2\)-group \(G\) act transitively on a finite set
\(\Omega\). Every nonzero \(G\)-stable subspace of
\(\mathbb F_2^\Omega\) contains the all-ones vector.

**Proof.** A \(2\)-group acting on a nonzero finite vector space
in characteristic two has a nonzero fixed vector. The space has even
cardinality, every orbit of size greater than one has even cardinality,
and zero is fixed. The number of fixed vectors is therefore even and
at least two. The fixed vectors in a transitive permutation module
are precisely the constant vectors. \(\square\)

Hence nonzero field elements permuted transitively by a \(2\)-group
of field automorphisms have independent square classes exactly when
their product is not a square. Apply the lemma to the square-relation
subspace.

We prove Theorem 1 inductively. The preimage tree gives
\(\operatorname{Gal}(K_r/\mathbb Q)\le W_r\). Assume equality
at level \(r\), starting with \(r=0\). The next level adjoins all
square roots \(\sqrt{\alpha_i^2+4}\), the child discriminants in
\(X^2-\alpha_iX-1\); the product of the radicands is \(A_{r+2}\) by the critical norm identity.
At every earlier level \(j\ge1\), the same identity gives
\(\sqrt{A_{j+1}}\in K_j\). Thus \(K_r\) contains the independent
quadratic fields associated with \(A_2,\ldots,A_{r+1}\).

The abelianization of \(W_r\) is \(C_2^r\). In the split
semidirect product defining \(W_r\), the bottom permutation module has one-dimensional
coinvariants under its transitive quotient; induction gives the claim.
The compositum of all quadratic subfields of \(K_r\) is therefore
exactly
\[
 \mathbb Q(\sqrt{A_2},\ldots,\sqrt{A_{r+1}}).
\]
The independent class \(A_{r+2}\) is not a square in \(K_r\).
Lemma 3 gives independence of all \(2^r\) child discriminants, so
\([K_{r+1}:K_r]=2^{2^r}\). This attains the entire tree kernel,
proving the group \(W_{r+1}\). Transitivity proves irreducibility.

For \(r\ge1\), \(P_r\) is even and \(Q_r\) odd, so
\(f_r^+(X)=f_r^-(-X)\). This proves the plus-sign assertions.
At \(r=0\), both factors are linear. The factorization follows from the recurrence, and its
two factors are coprime because \(P_r,Q_r\) are coprime.

Finally, modulo \(2\), the root at level zero is nonzero and simple.
Every nonzero parent \(a\) has two distinct nonzero children under
\(X^2-aX-1\), whose derivative is \(-a\). Different parents
have disjoint children. Thus \(f_r^-\) is squarefree modulo two.
Its simple residue roots lift in a finite unramified extension of
\(\mathbb Q_2\), by Hensel's lemma, so \(K_r\) is unramified
at two. Section 2 proves that \(K_r\) is totally real.

## 4. No odd power of an individual spectral root

**Lemma.** No root \(y\) of \(f_r^-\), with \(r\ge1\), is
a \(p\)-th power in \(K_r\) for an odd prime \(p\).

**Proof.** Put \(E=\mathbb Q(y)\), of degree \(2^r\).
The degree \(m=[K_r:E]\) is a power of two. If \(y=z^p\)
in \(K_r\), then \(y^m=N_{K_r/E}(z)^p\). Choose integers
\(a,b\) with \(ap+bm=1\). Then
\(y=(y^aN_{K_r/E}(z)^b)^p\), so \(y=\gamma^p\) for
\(\gamma\in E\). The element \(\gamma\) is an algebraic
integer and unit. All these fields are totally real.

The parent \(\alpha=H(y)=y-y^{-1}\) is a root of
\(f_{r-1}^-\), and \(E_0=\mathbb Q(\alpha)\) has degree
\(2^{r-1}\). The nontrivial conjugation of \(E/E_0\) sends
\(y\) to \(-1/y\). As \(p\) is odd and the fields are real,
it sends \(\gamma\) to \(-1/\gamma\). Consequently
\(\tau=\gamma-\gamma^{-1}\in\mathcal O_{E_0}\).

For odd \(p\), the Dickson polynomial satisfies
\[
 \mathcal D_p(w-w^{-1},-1)=w^p-w^{-p},
\]
and has the explicit expression
\[
 \mathcal D_p(Z,-1)=\sum_{j=0}^{(p-1)/2}
 \frac{p}{p-j}\binom{p-j}{j}Z^{p-2j}.
\]
The recurrence \(\mathcal D_{n+1}=Z\mathcal D_n+\mathcal D_{n-1}\), \(\mathcal D_0=2\),
\(\mathcal D_1=Z\), proves the identity and formula. Every coefficient
in the explicit Dickson formula is positive, and the linear coefficient is \(p\). Hence
\[
 |\mathcal D_p(t,-1)|\ge p|t|\quad(t\in\mathbb R).
\]
Now \(\alpha=\mathcal D_p(\tau,-1)\). Each real conjugate of \(\tau\)
is nonzero because the corresponding conjugate of \(\alpha\)
is nonzero. Taking absolute norms in the inequality gives the contradiction
\[
 1=|N_{E_0/\mathbb Q}(\alpha)|
 \ge p^{[E_0:\mathbb Q]}|N_{E_0/\mathbb Q}(\tau)|
 \ge p^{[E_0:\mathbb Q]}>1.
\]
The parent \(\alpha\) is a unit, including \(\alpha=1\)
when \(r=1\). This proves the lemma. \(\square\)

## 5. Cyclotomic composita preserve the necessary nonpowers

Put \(K=K_r\), \(F=\mathbb Q(\zeta_{2d})\), \(M_0=KF\).
Complex conjugation is central in \(\operatorname{Gal}(M_0/\mathbb Q)\):
it is the identity on the totally real Galois field \(K\), and
central on the abelian field \(F\).

If \(a\in K^*\) has both positive and negative real conjugates,
then it is not a square in \(M_0\). Indeed, a square root \(z\)
is either real or purely imaginary. Centrality forces every conjugate
of \(z\) to have the same type, so every conjugate of \(a\)
would have the same sign.

If an odd prime \(p\mid d\) and a spectral root \(y\) were
a \(p\)-th power in \(M_0\), use \(\mu_p\subset M_0\)
to choose its unique real root \(\gamma\) there. Centrality
forces every \(M_0/K\)-conjugate of \(\gamma\) to be real.
Since \(Z^p-y\) has only one real root, every such automorphism
fixes \(\gamma\). Thus \(\gamma\in K\), contradicting
Section 4.

Choose one root \(a_C\) from each sibling pair. Their classes in
\(M_0^*/M_0^{*p}\) are independent for every prime \(p\mid d\).
For \(p=2\), any nonempty product of representatives has mixed
signs: a bottom-child flip at one selected pair changes only one
selected sign. The preceding argument rules out a square.

For odd \(p\), suppose \(\prod_Ca_C^{e_C}=z^p\), with some
\(e_C\not\equiv0\pmod p\). Exchange the children of that pair
and fix every other leaf. This automorphism of \(K\) extends to
\(M_0\), since \(M_0/\mathbb Q\) is Galois. Dividing the
transformed relation by the original gives
\[
 (-1)^{e_C}a_C^{-2e_C}\in M_0^{*p}.
\]
Since \(-1\) is a \(p\)-th power and \(2e_C\) is coprime
to \(p\), this makes \(a_C\) a \(p\)-th power, impossible.

Kummer theory gives
\[
 [M_0(\sqrt[d]{a_C}:C):M_0]=d^{N/2}.
\]
Choose \(\beta_C^d=a_C\). Explicitly, its group is a subgroup of \((\mathbb Z/d)^{N/2}\)
surjecting modulo every prime dividing \(d\): its action on \(\beta_C^{d/p}\) is precisely the Kummer action on the \(p\)-th roots. Any proper subgroup
would be annihilated by a nonzero prime-order character of the ambient
group, contradicting one of these surjectivity statements.

## 6. Every cyclotomic intersection and its character

The maximal abelian subfield of \(K_r\) is
\[
 K_r^{\mathrm{ab}}=\mathbb Q(\sqrt{D_1},\ldots,\sqrt{D_r}),
\]
by \(W_r^{\mathrm{ab}}=C_2^r\) and the independent quadratic
classes \(A_2,\ldots,A_{r+1}\). Since \(F\) is abelian,
\(K_r\cap F\subseteq K_r^{\mathrm{ab}}\).

For every subset \(J\), the product \(\prod_{j\in J}D_j\)
is positive, squarefree and congruent to one modulo four. It is
therefore the fundamental discriminant of the associated quadratic
field. That field lies in \(\mathbb Q(\zeta_{2d})\) exactly
when its conductor \(\prod_{j\in J}D_j\) divides \(2d\).
Because the factors are odd and pairwise coprime, this is equivalent
to \(D_j\mid d\) for every selected index. Consequently
\[
 K_r\cap F=\mathbb Q(\sqrt{D_j}:j\in J_d),\qquad
 [K_r\cap F:\mathbb Q]=2^{s_d}.
\]

The action on \(\sqrt{D_j}\) is \(\chi_j\). To verify this,
use the discriminant identity
\[
 \operatorname{Disc}(f_j^-)
 =\prod_{a=1}^j A_{a+1}^{2^{j-a}}.
\]
The child quadratics \(Z^2-\alpha_i Z-1\) have discriminant
product \(A_{j+1}\). The resultant of two distinct child
quadratics is \(- (\alpha_i-\alpha_{i'})^2\), whose square
contributes \((\alpha_i-\alpha_{i'})^4\). Thus the child
discriminant is the square of the parent discriminant times
\(A_{j+1}\), proving the discriminant identity. Its square class is \(A_{j+1}\),
and the sign of the permutation of the level-j roots is exactly
the action on its discriminant square root.

The cyclotomic action \(\zeta_{2d}\mapsto\zeta_{2d}^u\)
acts on \(\sqrt{D_j}\) by \((D_j/u)\). Therefore
\(\operatorname{Gal}(K_rF/\mathbb Q)\) is precisely the fiber
product defined by the level-character equations, of order
\[
 |W_r|\varphi(2d)/2^{s_d}.
\]
The quadratic conductor and character assertions are the standard
quadratic character theorem: B. Conrad, *Quadratic characters associated
to quadratic fields*, Lemma 1.1 and Theorems 3.3--3.4:
<https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>.

## 7. Root normalization and exact equality

Let \(L\) be the splitting field of \(f_r^-(X^d)\). It contains
\(K_r\) and \(\mu_d\). If \(\beta_i^d=y_i\), a sibling
product has \(d\)-th power \(-1\), so it is an odd power of
\(\zeta_{2d}\). Together with \(\zeta_d\), it generates
\(\zeta_{2d}\), because that odd exponent and two are coprime.
Thus \(F\subseteq L\). Multiplying a radical in each pair by
a suitable \(d\)-th root of unity arranges
\[
 \beta_i\beta_{i'}=\zeta_{2d}
 \quad\text{in every sibling pair}.
\]
The other radical is \(\zeta_{2d}/\beta_i\), so the radical-degree and intersection formulas
prove
\[
 L=K_rF(\sqrt[d]{a_C}:C),\qquad
 [L:\mathbb Q]=|W_r|\varphi(2d)d^{N/2}/2^{s_d}.
\]
The root normalization gives the sibling-pair equations, and restriction to \(K_rF\)
gives the level-character equations. For each compatible pair \(\sigma,u\), there are \(d^{N/2}\) allowed rotation vectors. These parameters act faithfully: the leaf action and translations determine \(\sigma,v\), and the multiplier modulo \(d\) together with a sibling sum recovers \(u\) modulo \(2d\). The number of allowed permutations is exactly the proved field degree, establishing equality with the full stated group.

Its rotation kernel contains \((a,-a)\) in any sibling pair,
so acts transitively on the \(d\) roots above each leaf. Restriction
to \(K_r\) surjects onto the transitive group \(W_r\).
The full action is transitive, proving irreducibility. Multiplying
all roots by \(\zeta_{2d}\) gives the opposite sign, so both
signs have the same splitting field and conclusions.

## 8. Graph interpretation and precise predecessor comparison

Let \(B_0\) be a single rooted vertex, and form \(B_r\) by
joining a new root to the roots of \(B_0,\ldots,B_{r-1}\).
It is the binomial tree on \(2^r\) vertices. Its adjacency
characteristic polynomial is \(P_r\); deleting the root gives
\(Q_r\). This follows directly from the determinant ratio
\[
 \frac{p_B(X)}{p_{B-\mathrm{root}}(X)}
 =X-\sum_j\frac{p_{B_j-\mathrm{root}}(X)}{p_{B_j}(X)}
\]
and \(H^{\circ r}=X-\sum_{j<r}1/H^{\circ j}\).
Thus \(f_r^-\), \(f_r^+\) are the characteristic polynomials for
root potentials \(+1\), \(-1\). The graph recursion and spectral
substitution appear in Barrière--Comellas--Dalfó--Fiol, *On the spectra of hypertrees*, Linear Algebra Appl. 428 (2008), 1499--1510,
Sections 2--3:
<https://doi.org/10.1016/j.laa.2007.09.039>;
[author-hosted paper](https://upcommons.upc.edu/bitstreams/5ac0c1fa-3fb7-4a71-9352-ca9d993ab60f/download).

Theorem 1 is also a consequence of R. Jones and M. Manes, *Galois
theory of quadratic rational functions*, Comment. Math. Helv. 89
(2014), 173--213, Proposition 4.1 and Corollary 5.14:
<https://doi.org/10.4171/CMH/316>;
[publisher PDF](https://ems.press/content/serial-article-files/43345?nt=1).
Their case \(k=1\) gives the maximal centralizer for zero's preimage
tree under \(J=X+X^{-1}\). The conjugacy
\(H(\mathrm iX)=\mathrm iJ(X)\) identifies the level \(r+1\)
splitting field with \(K_r(\mathrm i)\). Its first-level field
is \(\mathbb Q(\mathrm i)\). Their Proposition 4.1 identifies
the kernel over that field with \(W_r\); since \(K_r\) is
totally real, it follows that \(\operatorname{Gal}(K_r/\mathbb Q)=W_r\).
Lemma 3 is the transitive form of their Lemma 3.6, which they explicitly
attribute to M. Stoll. The self-contained proofs above make this
particular graph specialization and its arbitrary-power radical extension explicit.

For the nested positive radicals, see the primary discussion
[Rational independence of higher golden ratios](https://mathoverflow.net/questions/483249/rational-independence-of-higher-golden-ratios/483263).
Joe Silverman's answer of 27 November 2024 identifies \(H\) at base
point one; John Doyle's answer of 29 November 2024 gives irreducibility
modulo two. These known predecessors are consistent with Theorem 1.
The proofs of the complete arbitrary-power input action and all sibling relations
are in Sections 4--7; no claim of historical priority is made for that
deduction either.

## 9. Examples and diagnostic scope

The first factors are
\[
 f_1^-=X^2-X-1,\qquad f_2^-=X^4-X^3-3X^2+X+1,
\]
and
\[
 f_3^-=X^8-X^7-7X^6+4X^5+13X^4-4X^3-7X^2+X+1.
\]
Their groups have orders \(2\), \(8\), and \(128\).

| Height \(r\) | Power \(d\) | Polynomial degree | Exact group order |
|---|---|---|---|
| 1 | 2 | 4 | 8 |
| 1 | 4 | 8 | 32 |
| 2 | 2 | 8 | 64 |
| 2 | 4 | 16 | 512 |
| 3 | 2 | 16 | 4096 |
| 3 | 4 | 32 | 131072 |
| 1 | 5 | 10 | 20 |
| 1 | 10 | 20 | 80 |
| 2 | 5 | 20 | 400 |
| 2 | 29 | 116 | 94192 |
| 2 | 145 | 580 | 4709600 |

The companion exact-check script checks recurrence and critical norm
identities, squarefreeness modulo two, finite-level factorizations,
and explicit permutation groups, Dickson identities, and cyclotomic intersections. Such checks diagnose formula errors;
the all-degree conclusions follow from the proofs, not finite samples.
