# Signed root products and Galois groups under power substitution

<span id="taylor-signed-norm-groups-theorem"></span>

The group of \(f(X^d)\) acts on blocks of \(d\) roots above each root of \(f\).
When the group on the blocks contains the alternating group, a local valuation
or a Frobenius calculation often supplies all translations of sum zero. Two
arithmetic questions remain. Which sums occur, and how do they constrain the
permutation of the blocks? The answer depends on the **signed** product of
the roots and on cyclotomic intersections.

## 1. The permutation formula {#signed-norm-formula}

Let \(f\in\mathbb Q[Y]\) be monic, separable, of degree \(n\ge4\), with
nonzero roots \(x_i\), splitting field \(L\), discriminant \(\Delta\) and
group \(H\). Assume the following hypotheses.

* Either \(n\ge5\) and \(A_n\le H\le S_n\), or \(n=4\), \(H=S_4\)
  and \(\Delta\notin-3\mathbb Q^{\times2}\).
* For each prime \(p\mid d\), the group
  \[
  N_p=\operatorname{Gal}\bigl(L(\mu_p,x_1^{1/p},\ldots,x_n^{1/p})/
                      L(\mu_p)\bigr)\subseteq\mathbb F_p^n
  \]
  contains a vector with unequal coordinates. The \(i\)-th coordinate
  records the multiplier on \(x_i^{1/p}\) as a power of \(\zeta_p\).
* The root product \(\lambda=\prod_i x_i\) has \(|\lambda|\ne1\).

The [quadratic and cubic cases](#small-descent) below give sufficient
replacements for the first two hypotheses in degrees two and three.
Write
\[
\begin{gathered}
h=\gcd_{q\ {\rm prime}}|v_q(\lambda)|,\qquad
\lambda=(-1)^s v^h,\qquad v>0,\quad s\in\{0,1\},\\
g=\gcd(d,h),\qquad e=d/g,\qquad h'=h/g,\qquad M=2d .
\end{gathered}
\]
Here \(v\) is rational and its prime valuations have gcd one. In particular,
\(h=1\) for a primitive norm, and \(h=2\) is allowed.

For \(a\in\mathbb Q^\times\), let \(D(a)\) be the fundamental discriminant
of \(\mathbb Q(\sqrt a)\), taking \(D(a)=1\) for a square. If
\(|D(a)|\mid M\), write \(\chi_a(z)=(D(a)/z)\) for its Kronecker
character on \(U_M=(\mathbb Z/M\mathbb Z)^\times\).

**Norm test.** Use \(\varepsilon=2\) when \(2\mid e\) and \(D(v)\mid M\).
Otherwise use \(\varepsilon=1\). Set
\[
 \mathcal T=\left\{(t,z)\in\mathbb Z/e\mathbb Z\times U_M:
        (-1)^t=\chi_v(z)\ \text{if }\varepsilon=2\right\}.
\]

**Sign test.** If \(H=A_n\) with \(n\ge5\), put \(J=1\).
For \(H=S_n\), apply the first applicable line of the following table.

| Condition | \(J\) | Required sign \(\ell(t,z)\) |
|:--|:--:|:--|
| \(\lvert D(\Delta)\rvert\mid M\) | \(2\) | \(\chi_\Delta(z)\) |
| \(2\mid e\) and \(\lvert D(\Delta v)\rvert\mid M\) | \(2\) | \((-1)^t\chi_{\Delta v}(z)\) |
| Neither condition | \(1\) | unrestricted |

**Theorem.** Use all tuples \((b,\sigma,t,z)\) with
\(b\in(\mathbb Z/d\mathbb Z)^n\), \(\sigma\in H\) and
\((t,z)\in\mathcal T\) satisfying
\[
 \sum_i b_i\equiv gh't+s\frac{z-1}{2}\pmod d,\qquad
 \operatorname{sgn}\sigma=\ell(t,z)\quad\text{if }J=2.
 \tag{1}
\]
The expression \((z-1)/2\) is well defined modulo \(d\). The Galois
group over \(\mathbb Q\) is their image on the roots, with
\[
\begin{aligned}
 (i,j)&\longmapsto(\sigma(i),zj+b_i),\qquad j\in\mathbb Z/d\mathbb Z,\\
 |G|&=\frac{|H|d^{\,n-1}e\,\varphi(2d)}{\varepsilon J\kappa}.
\end{aligned}\tag{2}
\]
In particular \(f(X^d)\) is irreducible.

For odd \(d\), put \(\kappa=1\). For even \(d\), the only possible
extra element in the kernel of the root action has
\[
 b=0,\qquad \sigma=1,\qquad z=1+d,\qquad
 t=\begin{cases}0&s=0,\\ e/2&s=1,\ e\text{ even}.\end{cases}
\]
It does not exist if \(s=1\) and \(e\) is odd. Set \(\kappa=2\) exactly
when the indicated tuple exists and passes both tests and (1). In all
other cases \(\kappa=1\).

**Positive primitive product.** If \(s=0\), \(h=1\), one can use
\(M=d\) from the outset, take \(t=\sum_i b_i\) in the tests, and use
\(|H|d^n\varphi(d)/(\varepsilon J)\) as the order. No image correction
then remains.

## 2. The kernel after adjoining the norm radical {#augmentation-descent}

We first allow **any** multiple \(M\) of \(d\). Put
\[
 K=\mathbb Q(\mu_M)\operatorname{Spl}_{\mathbb Q}(X^d-\lambda),
 \qquad E=LK,\qquad
 V_{r,m}=\left\{b\in(\mathbb Z/m\mathbb Z)^r:\sum_i b_i=0\right\}.
\]
Here \(\operatorname{Spl}_{\mathbb Q}\) denotes a splitting field. We prove
\[
 \operatorname{Gal}\bigl(E(x_i^{1/d}:1\le i\le n)/E\bigr)=V_{n,d}.
 \tag{3}
\]

For \(p\mid d\), identify \(V_{n,p}\) with the augmentation subspace of
\(\mathbb F_p^n\). The space \(N_p\) is stable under \(H\). Conjugating
an automorphism permutes its coordinates and multiplies them by a common
nonzero cyclotomic scalar, which preserves the vector space. For \(S_n\),
subtracting a transposition of unequal entries yields a nonzero multiple
of a coordinate difference. For \(A_n\), \(n\ge5\), first subtract a
three-cycle conjugate to get a nonzero vector supported on at most three
coordinates. Move one nonzero entry through two coordinates outside that
support by a three-cycle and subtract again. Conjugation gives every
difference. Thus \(V_{n,p}\subseteq N_p\) in either case.

The group of \(K/\mathbb Q\) has cyclic translation kernel over the
cyclotomic field and abelian quotient. In particular it is solvable and
its commutator is cyclic. For \(n\ge5\) the perfect group \(A_n\) acts
trivially on \(L\cap K\). At \(n=4\), the only possible nonabelian
quotients of \(S_4\) are \(S_4\) and \(S_3\). A cyclic commutator
excludes \(S_4\). In any quotient \(S_3\) of the binomial group the
translations must map onto its normal cubic subgroup. This forces
\(3\mid d\), and conjugation on that subgroup is reduction of the
cyclotomic character modulo three. Its quadratic field would therefore
be \(\mathbb Q(\sqrt{-3})\), different from the discriminant field by
hypothesis. Thus \(A_4\) also acts trivially on \(L\cap K\).

For precision, put \(P=L(\mu_p,x_i^{1/p}:1\le i\le n)\) and
\(F=L(\mu_p)\). The quotient
\(\operatorname{Gal}(P\cap E/F)\) of \(N_p\) has trivial \(A_n\)-action.
Indeed, each \(\sigma\in A_n\) lifts to \((\sigma,1)\) on \(LK\),
and these lifts commute with every element of
\(\operatorname{Gal}(E/F)\). They fix \(\mu_p\), so their conjugation
action on \(N_p\) is the ordinary permutation action. This proves the
assertion by restriction to \(P\cap E\).

The only trivial quotient of \(V_{n,p}\) as an \(A_n\)-module is zero.
Double transitivity identifies the classes of all ordered differences
in such a quotient. The relation
\((e_i-e_j)+(e_j-e_k)=e_i-e_k\) for three distinct indices then kills
that class. Thus \(V_{n,p}\) survives in \(\operatorname{Gal}(PE/E)\).
Conversely the norm is a \(p\)-th power in \(E\), so this group is
exactly \(V_{n,p}\).

**Lifting the exponents.** The annihilator of \(V_{n,p}\) consists of
the constant vectors. Suppose
\(\prod_i x_i^{u_i}=y^d\), with \(y\in E^\times\). The preceding
argument gives \(u_i\equiv c\pmod p\) for every \(i\).
Write \(u_i=c+p u'_i\) and \(\lambda=\delta^d\) in \(E\). Then
\[
 \prod_i x_i^{u'_i}=\xi(y/\delta^c)^{d/p},\qquad \xi\in\mu_p .
\]
Since \(\mu_d\subseteq E\), the factor \(\xi\) is a \((d/p)\)-th
power in \(E\). Induction on the divisor \(d/p\) in this same field
shows that all \(u'_i\) are equal modulo \(d/p\). Hence all \(u_i\)
are equal modulo \(d\), and conversely every such vector is a relation.
Kummer duality proves (3). This argument also works for any other
transitive permutation action once its relative prime kernels have
been proved to be the full augmentation.

## 3. Recovering the arithmetic action {#signed-norm-proof}

Take \(M=2d\), \(C=\mathbb Q(\mu_M)\) and \(\theta=v^{1/e}>0\).
Since \(\gcd(e,h')=1\) and a \(d\)-th root of \(\lambda\) is
\(\zeta_{2d}^s\theta^{h'}\), we have \(K=C(\theta)\).

In any abelian extension of \(\mathbb Q\), a real root of a positive
rational number has rational square. Indeed, all its conjugates must
be real, so they differ only by signs. For any integer \(k\), the
rationality of \(\theta^{2k}\) forces \(e\mid2k\) by the primitive
valuation vector of \(v\). The only possible extra relation over \(C\)
is therefore \(\theta^{e/2}=\sqrt v\) when \(e\) is even. The quadratic
conductor criterion gives \([K:C]=e/\varepsilon\), and the possible
actions on \((\theta,\zeta_M)\) are precisely
\((\zeta_e^t\theta,\zeta_M^z)\) for \((t,z)\in\mathcal T\).
Here and throughout, roots of unity are chosen compatibly.

The maximal abelian subfield of \(K\) is \(C\) for odd \(e\), and
\(C(\sqrt v)\) for even \(e\). In fact, after adjoining \(C\) to any
abelian subfield, the cyclic correspondence for \(K/C\) expresses the
compositum as \(C(\theta^k)\). The preceding real-radical argument applies
again. The intersection \(L\cap K\) is rational or the discriminant
quadratic field by Section 2. The latter occurs precisely if
\(\sqrt\Delta\in C\), or if \(e\) is even and
\(\sqrt{\Delta v}\in C\). In the second case
\(\sqrt\Delta=\sqrt{\Delta v}/\sqrt v\) up to sign. These are exactly
the two ordered character tests for \(J\).

Choose \(\beta_i^d=x_i\) with
\(\prod_i\beta_i=\zeta_{2d}^s\theta^{h'}\), and label the roots
\(\zeta_d^j\beta_i\) by \((i,j)\). If \(N\) splits \(f(X^d)\), then
\(NC=E(\beta_1,\ldots,\beta_n)\) by the product identity. Applying an
automorphism to that identity gives (1). Compatibility on \(L\cap K\)
is exactly the sign test. For each compatible action on \(E\), (3)
gives \(d^{n-1}\) lifts, just the number of allowed shifts, proving
that every tuple occurs. The order before passage to the image is
\[
 [NC:\mathbb Q]=d^{n-1}[L:\mathbb Q][K:\mathbb Q]/J
               =|H|d^{n-1}e\varphi(2d)/(\varepsilon J).
\]
An element fixing all roots has \(\sigma=1\), \(b=0\), and
\(z\equiv1\pmod d\). The two possibilities modulo \(2d\), together
with \(\gcd(e,h')=1\) in (1), give exactly the stated test for
\(\kappa\). For a positive primitive product we may omit \(\zeta_{2d}\)
altogether since \(N\) contains \(\mu_d\) from ratios in one root block.

Finally the group projects onto the transitive seed group and (3)
translates any one block transitively by compensating with an opposite
shift in a second block. The full root action is transitive.

## 4. Two lower-degree criteria {#small-descent}

Here are precise replacements for the degree hypotheses used in
Sections 2 and 3. They are useful for the Catalan, central-binomial
and reflected Taylor sequences.

**Cubics.** Suppose \(H=S_3\), \(\Delta\notin-3\mathbb Q^{\times2}\),
\(N_p\) has an unequal pair of coordinates at each \(p\mid d\), and
\(N_3=\mathbb F_3^3\) if \(3\mid d\). The exclusion of the \(S_3\)
intersection is the same as in Section 2. The augmentation has zero
\(A_3\)-coinvariants for \(p\ne3\), since a three-cycle minus the
identity is invertible on that plane. At \(p=3\) use the **whole**
module \(N_3\). Its commutators with a three-cycle span all coordinate
differences, so its augmentation survives as required. If \(\lambda\notin L(\mu_3)^{\times3}\), the product of the
three radicals shows that the coordinate sum has nonzero image.
Together with the augmentation this implies the last hypothesis.

**Quadratics.** Suppose \(H=S_2\),
\(\mu(L)=\{\pm1\}\), and the classes of \(\Delta,\lambda\) are
independent in \(\mathbb Q^\times/\mathbb Q^{\times2}\). Assume also
that their span omits \(-1\), and \(x_1/x_2\) is not a \(p\)-th power
in \(L\) for any odd prime \(p\mid d\).

Write \(C'=L\mathbb Q(\mu_{2d})\), \(E'=C'(\theta)\) with
\(\theta=v^{1/e}>0\). We prove the prime kernel statement over this
field. For either sign of the product, \(\zeta_{2d}^s\theta^{h'}\) is a
\(d\)-th root of \(\lambda\), so this field contains the norm radical.
The proof works unchanged if \(\mu_{2d}\) is enlarged by more
cyclotomic constants. A result over a larger field containing the
norm radical also gives the same result over a smaller one containing
that radical and \(\mu_d\), since the latter group is bounded above
by the same augmentation.

For odd \(p\mid d\), the ratio \(R=x_1/x_2\) remains a nonpower in
\(C'\) by the [abelian radical lemma](cubic-seed-radical-groups.html#abelian-radicals)
applied over \(L\), where \(\mu_p(L)=1\). If it acquired a \(p\)-th
root in \(E'\), the cyclic extension \(E'/C'\) would contain its
degree-\(p\) field. This forces \(p\mid e\). The unique such subfield
is \(C'(v^{1/p})\), since a positive primitive \(p\)-th radical cannot
be abelian over \(\mathbb Q\). Kummer duality gives
\(R=v^j\) modulo \(C'^{\times p}\). Conjugating by the involution
of \(L/\mathbb Q\), extended to \(C'\), fixes \(v\) and inverts \(R\).
This would make \(R^2\), hence \(R\), a \(p\)-th power in \(C'\).
Thus the prime kernel is nonzero and fills the one-dimensional
augmentation.

For \(2\mid d\), the classes of \(x_1,x_2\) in \(L^\times/L^{\times2}\)
are independent. Neither can be a square because its rational norm is
\(\lambda\), and their product is nonsquare even in \(L\).
Consequently \(S=L(\sqrt{x_1},\sqrt{x_2})\) has dihedral group of
order eight. Its three quadratic subfields have classes
\(\Delta,\lambda,\Delta\lambda\), so \(i\notin S\).

We claim that every quotient of \(\operatorname{Gal}(E'/\mathbb Q)\)
isomorphic to this dihedral group would instead have \(i\) in its field.
Represent automorphisms by their action on \(C'\) and a phase
\(t\in\mathbb Z/e\mathbb Z\) on \(\theta\). Every phase occurs, since
\(\theta\) has degree \(e\) over \(\mathbb Q\) by the primitive
valuation argument. Indeed, taking rational norms in \(\theta^e=v\) forces
\(e\mid[\mathbb Q(\theta):\mathbb Q]\). Complex conjugation fixes \(\theta\) and inverts
the phases. Its commutators supply all translations \(2t\).
The commutator subgroup of a dihedral group of order eight has order
two, so all translations \(4t\) map to the identity. If \(4\nmid e\),
these include all even translations and hence every commutator, a
contradiction. If \(4\mid e\), the elements fixing \(i\) act on
\(\mu_e\) by exponents \(1\bmod4\). Their mutual commutators have
translation divisible by four, since the action on \(C'\) is abelian.
Thus the subgroup fixing \(i\) has abelian image. Its index is two,
so it contains the kernel of any surjection onto the nonabelian
dihedral group. This proves the claim.

It follows that \(S\not\subseteq E'\). Since \(\lambda\) is a square
in \(E'\), adjoining both square roots has degree exactly two there.
This proves (3) at the prime two, and lifting as in Section 2 completes
the quadratic case. Its seed field is already quadratic, so the sign
test in Section 3 applies without any further intersection.

## 5. Rational changes of scale {#rational-rescaling}

Suppose an application has root product \(\lambda\) of valuation gcd \(h\), and
degree \(n\ge2\). Replacing \(f(Y)\) by its monic normalization at
\(cY\), \(c\in\mathbb Q^\times\), multiplies the root product by
\(c^{-n}\) and the discriminant by \(c^{-n(n-1)}\). The new valuation
vector cannot vanish if \(n\nmid h\), in particular whenever the old one is primitive. Recompute
\(h,v,s\) from the new product. An unequal-coordinate witness in
\(N_p\) remains such a witness. Indeed, extend the corresponding
automorphism over \(L(\mu_p)\) to the field also containing
\(c^{1/p}\), then restrict to the new radicals \(x_i^{1/p}/c^{1/p}\).
This subtracts the same phase in every coordinate. The cubic noncube
test at three is unchanged. In degree two the square classes and the
ratio in Section 4 are unchanged. Thus under those hypotheses, with \(n\nmid h\), (1)–(2)
apply to every \(f(cX^d)\).

The two standard field-theoretic ingredients are the perfect Kummer
pairing over fields containing the required roots of unity and the
quadratic conductor criterion
\(\mathbb Q(\sqrt a)\subseteq\mathbb Q(\mu_m)\iff |D(a)|\mid m\).
In the latter field the action on \(\sqrt a\) is given by the primitive
quadratic character of discriminant \(D(a)\). All extra intersection
and permutation conditions used above were proved explicitly.

For the pairing and its compatibility with conjugation see
[P. Stevenhagen, *Local Fields*, Theorem 6.3](https://websites.math.leidenuniv.nl/algebra/localfields.pdf)
in the September 2026 version. The conductor and character statements
are [P. Moree, Lemmas 1 and 2](https://arxiv.org/pdf/math/9912252).
These two elementary lemmas are unconditional.
