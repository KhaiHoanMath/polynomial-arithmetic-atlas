# Exact group preservation from disjoint branch loci

Research continuation, 13 December 2026. The field-intersection and
Riemann--Hurwitz arguments are standard. The applications below isolate
explicit, unbounded parameter-cover families beyond the earlier cyclic,
genus-zero-normal-closure and perfect-monodromy scopes. No priority claim
is made.

## 1. The branch-intersection lemma {#parameter-branch-intersection-theorem}

Let \(k\) be an algebraically closed field of characteristic zero, and let
\(E/k(s)\) be a finite Galois extension. Let \(R(t)\in k(t)\) be
nonconstant, and let \(L/k(s)\) be the normal closure of
\(k(t)/k(s)\), with \(s=R(t)\). Write \(B_E,B_R\) for the branch
sets on the \(s\)-line. The normal closure has exactly the same branch
set as the original cover: a finite extension unramified at a place
remains unramified on taking its conjugates and their compositum.

**Lemma 1.** If \(|B_E\cap B_R|\le1\), then \(E\cap L=k(s)\).
Consequently base change by \(s=R(t)\) preserves the entire Galois
group, with its permutation action on any specified roots.

**Proof.** The intersection \(I=E\cap L\) is Galois over \(k(s)\)
and can ramify only in the intersection of the branch sets. There is no
nontrivial connected cover of the projective line in characteristic zero
with at most one branch point. Indeed, for its degree \(h>1\), the
ramification contribution over that point is at most \(h-1\), so
Riemann--Hurwitz would give
\[
 2g-2\le-2h+(h-1)=-h-1<-2,
\]
which is impossible. Thus \(I=k(s)\). Two finite Galois extensions
with trivial intersection are linearly disjoint. The same holds after
passing from \(L\) to its intermediate field \(k(t)\). \(\square\)

The lemma applies to the splitting field of the **entire composed
polynomial**, not merely its spectral seed. This is necessary when root
extraction introduces additional branch points.

**Corollary 2.** Suppose the splitting field of a separable polynomial
\(F(X,s)\in\mathbb C(s)[X]\) is unramified at every point of a real
set \(I\subset\mathbb R\). If every finite branch value of
\(R\in\mathbb R(t)\) lies in \(I\), then substitution \(s=R(t)\)
preserves the splitting group and every root orbit.

The only possible common branch point is infinity, so Lemma 1 applies.
In particular the original irreducible factors remain geometrically
irreducible after substitution.

## 2. Exact arithmetic transfer

Suppose now \(F\in\mathbb Q(s)[X]\), \(R\in\mathbb Q(t)\), and
the branch condition holds geometrically. Let \(G\) and \(A\) be the
original geometric and arithmetic groups and let \(C\) be the original
constant field. The new arithmetic splitting group embeds in \(A\).
Its geometric subgroup has unchanged order \(|G|\), by Lemma 1, and
its constants contain an isomorphic copy of \(C\), because the
embedding \(\mathbb Q(s)\hookrightarrow\mathbb Q(t)\) fixes
\(\mathbb Q\). Thus its order is at least
\(|G|[C:\mathbb Q]=|A|\), and at most \(|A|\). Equality proves:

**Theorem 3.** Under the geometric branch condition, the full arithmetic
permutation group, constant field, and arithmetic irreducible-factor
orbits are unchanged.

This argument also applies when the original polynomial is reducible:
one uses its joint splitting field and retains the action on all roots.
Repeated factors are first removed; their multiplicities are preserved
by the injective parameter substitution.

## 3. Explicit covers of arbitrary length

For integers \(m_j\ge1\) and real \(a_j\ge0\), set
\[
 R_0(t)=t,\qquad R_j(t)=R_{j-1}(t)^{m_j}+a_j.
\]
Every finite branch value of \(R_h\) is nonnegative. A branch value
introduced at step \(j\) is \(a_j\), subsequently mapped through
the outer maps \(x\mapsto x^{m_i}+a_i\), all of which preserve
\([0,\infty)\). If every \(a_j>0\), every finite branch value is
strictly positive. The same statement follows directly from the chain
rule; factors with \(m_j=1\) introduce no branch value.

For the negative half-line, define
\[
 S_0(t)=t,\qquad S_j(t)=-(-S_{j-1}(t))^{m_j}-a_j.
\]
All its finite branch values are nonpositive, and strictly negative if
all \(a_j>0\). These are polynomial covers of degree
\(m_1\cdots m_h\), with no restriction on the length or exponents.
All statements remain valid for rational \(a_j\), so they produce
arithmetic families over \(\mathbb Q(t)\).

A second explicit example is
\[
 P_b(t)=\prod_{j=0}^{b-1}(t-j),\qquad b\ge2.
\]
Every critical point lies in \((0,b-1)\), by Rolle's theorem, and at
each such point \(|P_b(t)|\le(b-1)^b<b^b\). Hence
\(P_b(t)-b^b\) has only negative finite branch values and
\(b^b-P_b(t)\) has only positive finite branch values.

These conclusions require no determination of the auxiliary cover's
monodromy. The target groups are nevertheless determined exactly.

## 4. Source and scope

The ingredients are elementary Galois intersection theory and
Riemann--Hurwitz in characteristic zero. For field theory, see
J. S. Milne, *Fields and Galois Theory*, version 5.10 (2022),
<https://www.jmilne.org/math/CourseNotes/FT.pdf>.
For the precise curve formula, see the Stacks Project,
[Section 53.12, Tag 0C1B](https://stacks.math.columbia.edu/tag/0C1B).
The branch-set condition is explicitly verified for each family in
the accompanying notes. It is not assumed for arbitrary rational
parameter maps, and it does not assert a group at every numerical
specialization of \(t\).
