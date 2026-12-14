## From the finite seeds to every substitution power {#necklace-2pq-capelli}

We prove a general criterion and then apply it to all 53 remaining pairs. Let \(R\in\mathbb Z[X]\) be monic, irreducible and nonreciprocal, of odd degree, constant coefficient \(1\), and Mahler measure at most \(\sqrt8\). A single noncube witness of the kind below proves that \(R(X^s)\) is irreducible for every positive integer \(s\).

In the application, write \(P=P_{2pq}\), \(F=P/X=C_{2pq}R_{2pq}\), and abbreviate \(R=R_{2pq}\). The seed irreducibility is provided by the preceding uniform or finite proofs; the noncube test is not being used circularly to prove it.

### The residual has odd degree, constant \(1\), and norm \(-1\)

Both \(1\) and \(-1\) are roots of \(P\). Direct differentiation gives

\[
P'(1)=(p-1)(q-1),\qquad
P'(-1)=-3(p-1)(q-1),
\]

so \(\Phi_1\) and \(\Phi_2\) occur exactly once. Every other cyclotomic polynomial has even degree and constant term \(1\), irrespective of multiplicity. Consequently, \(C\) has even degree and constant term \(-1\). Since \(F\) is monic of odd degree \(2pq-1\) and has constant term \(-1\), the residual \(R\) is monic with odd degree \(d\) and constant term \(1\).

Thus, once \(R\) is irreducible and \(\alpha\) is a root,

\[
N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)=(-1)^dR(0)=-1.
\tag{K1}
\]

The cyclotomic multiplicities have already been determined by the explicit classification.

### All prime powers other than cubes are excluded

Let \(K=\mathbb Q(\alpha)\), with \(R\) irreducible and nonreciprocal.

If \(\alpha=\beta^\ell\) for a prime \(\ell\) and \(\beta\in K\), then

\[
\mathbb Q(\alpha)\subseteq\mathbb Q(\beta)\subseteq K,
\]

so \(\mathbb Q(\beta)=K\). Also \(\beta\) is an algebraic integer, by transitivity of integrality applied to \(T^\ell-\alpha\). It is nonreciprocal: an embedding taking \(\beta\) to \(\beta^{-1}\) would take \(\alpha\) to \(\alpha^{-1}\), contrary to nonreciprocity of \(R\).

Smyth's theorem therefore gives \(M(\beta)\ge\theta\), where \(\theta>1\) is the real root of \(T^3-T-1\). Since the two elements generate the same degree-\(d\) field,

\[
M(\alpha)=M(\beta)^\ell\ge\theta^\ell.
\tag{K2}
\]

The complete cyclotomic part has Mahler measure \(1\), while the eight coefficients of \(F\) are \(\pm1\). Jensen's inequality and Parseval's identity give

\[
M(\alpha)=M(R)=M(F)\le\left(\sum_iF_i^2\right)^{1/2}=\sqrt8.
\tag{K3}
\]

As \(\theta>13/10\) and \((13/10)^5>\sqrt8\), (K2)–(K3) exclude every prime \(\ell\ge5\).

For \(\ell=2\), equation (K1) excludes a square: the norm of a square in \(K\) is a square in \(\mathbb Q\), hence cannot equal \(-1\).

The exceptional binomial obstruction \(\alpha=-4\beta^4\) is excluded as well. Taking norms gives

\[
-1=(-4)^dN(\beta)^4,
\]

and hence \(2d+4v_2(N(\beta))=0\). This is impossible for odd \(d\), because \(v_2(N(\beta))\) is an integer.

It remains only to exclude cubes in \(K\).

Primary source for the bound: Chris Smyth, *The Mahler measure of algebraic numbers: a survey*, §5.1, equation (15), <https://webhomes.maths.ed.ac.uk/~chris/papers/Smyth240707.pdf>; this is the original theorem's author, giving the precise nonreciprocal bound. Original paper: *On the product of the conjugates outside the unit circle of an algebraic integer*, Bull. London Math. Soc. 3 (1971), 169–175, DOI 10.1112/BLMS/3.2.169.

### The simple-root certificates exclude cubes without a discriminant hypothesis

Each certificate gives a prime \(\ell\equiv1\pmod3\) and \(a\in\mathbb F_\ell^\times\) satisfying

\[
P(a)=0,\qquad P'(a)\ne0,\qquad P(a^{-1})\ne0,\qquad
a^{(\ell-1)/3}\ne1.
\tag{K4}
\]

Because every cyclotomic polynomial is reciprocal up to a sign, \(C(a)=0\) would imply \(C(a^{-1})=0\) and therefore \(P(a^{-1})=0\). Hence \(C(a)\ne0\). Since \(a\ne0\), the first condition in (K4) gives \(R(a)=0\), and differentiation of \(P=XCR\) shows that \(R'(a)\ne0\).

Hensel's lemma lifts \(a\) to a root \(r\in\mathbb Z_\ell^\times\) of \(R\). Irreducibility of \(R\) yields an embedding

\[
K=\mathbb Q(\alpha)\hookrightarrow\mathbb Q_\ell,\qquad \alpha\longmapsto r.
\]

If \(\alpha=\beta^3\) in \(K\), then the image \(b\) of \(\beta\) satisfies \(b^3=r\). Its \(\ell\)-adic valuation is zero, so reduction gives \(a=\bar b^3\) in \(\mathbb F_\ell^\times\). This contradicts the last condition in (K4).

The argument does not require \(\ell\) to avoid the discriminant of the whole residual, or a Dedekind factorization theorem hypothesis. A single simple linear root is sufficient.

Independent audit recomputed all conditions (K4), and every stored derivative, inverse, inverse-value, and cube-test residue, for all 53 records in the supplied cube certificate file. All passed.

### Capelli gives every positive substitution exponent

Capelli's composition theorem states that, for irreducible \(R\),

\[
R(X^s)\text{ is irreducible over }\mathbb Q
\quad\Longleftrightarrow\quad
X^s-\alpha\text{ is irreducible over }K.
\]

The binomial criterion says that \(X^s-\alpha\) is irreducible in characteristic zero if and only if \(\alpha\notin K^\ell\) for every prime \(\ell\mid s\), and, when \(4\mid s\), \(\alpha\notin-4K^4\).

The preceding norm, Mahler-measure and local arguments exclude all these obstructions. Thus \(R(X^s)\) is irreducible for every \(s\ge1\).

Primary reference read directly: N. H. Guersenzvaig, *Elementary criteria for irreducibility of \(f(X^n)\)*, §3, Capelli's Theorems 1–2, <https://arxiv.org/pdf/1303.5333>. The paper uses \(Q\) for an arbitrary fraction field, so its statements apply to the number field \(K\), not just to \(\mathbb Q\).
