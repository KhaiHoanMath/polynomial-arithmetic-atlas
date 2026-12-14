# Review of the Littlewood manuscript

**Review date:** 14 December 2026.  
**Author of the manuscript:** Khai-Hoan Nguyen-Dang.  
**Source:** the uploaded LaTeX text headed *Irreducibility and symmetric Galois groups of random Littlewood polynomials*, dated 7 November 2026.  
**Immutable source:** `literature/manuscripts/2026-12-14-factorization/littlewood-submitted.tex`.  
**SHA-256:** `317ad4da54f50e96305bd21ea91da217788329ad0a2fe31cdda866bb0e853cb8`.

## Conclusion and exact scope

I found no mathematical gap in the supplied proofs of the all-degree Littlewood theorem, the inertia theorem, or the finite-support Galois comparison after reading their arguments and checking the load-bearing published statements. The mathematical conclusions supported by this review are as follows.

1. For a monic degree-\(n\) polynomial with independent fair signs in all nonleading positions, the probability of reducibility is at most \(Cn^{-c}\), for absolute positive constants. Its Galois group is \(S_n\) with probability tending to one through **all** positive integer degrees.
2. If the interior coefficients have a fixed, nonconstant, finitely supported integer law and the independent constant coefficient is nonzero and uniformly bounded, then
   \[
   \Pr(\text{irreducible and }G\ne S_n)=o(1).
   \]
   The constant coefficient may have a degree-dependent law. Equivalently, \(\Pr(G=S_n)=\Pr(\text{irreducible})+o(1)\). A conditional probability tending to one follows when the irreducibility probabilities have a positive lower limit.
3. For independent bounded integer coefficients with a fixed positive nonconcentration bound at every interior position, a prime dividing the discriminant exactly once exists outside an event of probability \(O_{H,\eta}(1/\log\log(n+3))\). The interior laws may vary with the index and the degree.

These are probability theorems. They do not classify the exceptional sign polynomials one by one. The comparison theorem alone does not prove asymptotic irreducibility for every fixed finite-support law. None of these arguments automatically extends to unbounded coefficient laws.

**The proofs do not use the Cureton–Thorner zero-free claim.** That claim appears only in the concluding discussion of a sharper \(O(n^{-1/2})\) error. The more precise cyclotomic asymptotics from the separately uploaded factorization bundle retain their explicit analytic hypothesis.

This is an independent mathematical audit and a source-faithful web edition, not a claim of peer review or a Lean formalization. Finite computations can check the algebraic implementation of individual lemmas; the unbounded conclusions rest on the written proofs and the cited theorems.

## Primary literature checked

The following primary sources were opened and the specified statements checked. Secondary search summaries were used only to locate them.

| Source | Checked statement and role |
| --- | --- |
| [Bary-Soroker–Koukoulopoulos–Kozma, *Irreducibility of random polynomials: general measures*](https://dms.umontreal.ca/~koukoulo/documents/publications/irreducible.pdf) | Theorem 2 supplies the polynomial small-factor bound. Proposition 2.3 requires its Fourier hypotheses only at the interior coefficient positions. Lemmas 8.2, 8.3, and 9.3 supply the sieve, Euler-product, and simultaneous smooth-part bounds used in the new fixed-cutoff argument. Lemma 9.4 was compared with the adaptation; its original \(\log n\) losses are not silently discarded. |
| [Breuillard–Varjú, *Irreducibility of random polynomials of large degree*](https://arxiv.org/pdf/1810.13360) | Proposition 34 and the preceding model convention permit different endpoint laws and arbitrary deterministic nonnegative weights bounded by \(2e^{-u}\) on \([X/2,X]\). This second-moment proposition is unconditional. Definitions 14–15 give exactly the exceptional-polynomial/admissible-residue convention used here. The conditional root-field prime-counting results in their Section 4 are not used in the new bounded-subfield proof. |
| [Pazuki–Widmer, *Bertini and Northcott*](https://www.ma.rhul.ac.uk/mwidmer/Publications/Bertini-Northcott.pdf) | Lemma 7.1 provides an **integral** primitive generator of a degree-\(t\) number field with logarithmic height at most \(t^{-1}\log D_K\). This suffices for a polynomially sized deterministic list of candidate defining polynomials. |
| [Thorner–Zaman, *A unified and improved Chebotarev density theorem*](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf) | Equations (1-2) and (1-4) supply the quoted unconditional Chebotarev estimate, including the possible exceptional-zero term, and the effective lower bound on its distance from one. The manuscript retains that term rather than assuming its absence. |
| [Kogler, *The Odlyzko–Poonen conjecture on irreducibility of random polynomials*, v2](https://arxiv.org/html/2609.26771v2) | Theorem 1.1 is for the monic binary model with constant term one. Its role here is the binary corollary. Its twin-factorization argument motivates the sign proof, but the sign proof is reproduced independently and does not import a binary conclusion into the sign model. |
| [Blachar–Breuillard–Kozma, *Galois groups of random polynomials of large degree*](https://arxiv.org/abs/2609.40123) | The primary abstract confirms that the stated nonsquare-discriminant theorem has the entropy restriction \(H_2(\mu)>12\). It therefore does not directly cover signs. The present manuscript supplies its own local discriminant and mixing proofs. The BBK full text was not needed to justify those reproduced arguments. |

The literature checks concern the inputs actually used, not the status of every statement in each cited paper. In particular, citing the unconditional Proposition 34 of Breuillard–Varjú is different from assuming their main GRH-dependent irreducibility theorem.

## 1. Factor reversal and the sign model

### 1.1 Counting the correct sample space

Set \(N=n+1\) and \(\Sigma_n=1+X+\cdots+X^n\) over \(\mathbb F_2\). Every monic sign polynomial has this reduction. For an ordered reduction factorization \(\Sigma_n=ab\), of degrees \(d,e>0\), the manuscript uses all \(2^{d+e}=2^n\) monic lift pairs modulo four.

Each lift pair determines a unique monic sign polynomial by its product modulo four. This map need not be uniform or injective. The needed comparison is in the correct direction: each actual integral factorization has a lift pair, and one lift pair determines only one sign polynomial. Thus the number of sign polynomials satisfying the factorization event is no larger than the number of admissible lift pairs. Division by the same \(2^n\) is legitimate.

For an actual integral factorization \(F=AB\), both constant coefficients are units. The normalized reversal \(Q=B(0)AB^*\) is monic, has the same constant coefficient as \(F\), and satisfies \(QQ^*=FF^*\). Its coefficient norm is therefore \(N\). The source explicitly avoids the false assertion that \(Q\) must itself have sign coefficients.

### 1.2 The large parity-defect case

Write \(q=ab^*\), and let \(E\) consist of the zero coefficients of \(q\). If \(z=|E|\), the odd coefficients of an actual \(Q\) already consume \(N-z\) units of squared norm. Every coefficient equal to two modulo four consumes at least four more. The second-bit vector on \(E\) must consequently have weight at most \(z/4\).

The nontrivial point is the distribution of those bits. The linear map is
\[
L(A_1,B_1)=b^*A_1+aB_1^*.
\]
Here \(B_1^*\) is reversed in formal degree \(e\), so its constant coefficient vanishes. If \(H=\gcd(a,b^*)\), of degree \(h\), the kernel consists of
\[
A_1=(a/H)C,\qquad B_1^*=(b^*/H)C,
\quad \deg C<h,\quad C(0)=0.
\]
For \(z>0\), one has \(h\ge1\): otherwise reciprocity of \(\Sigma_n\) forces both \(a\) and \(b\) reciprocal and gives \(z=0\). The image has dimension \(N-h\), hence equals all degree-less-than-\(N\) multiples of \(H\).

This is the cyclic code \(\mathcal C=(H)\) in \(\mathbb F_2[X]/(X^N-1)\). Since \(H\mid a\) and \(H^*\mid b\), one has \(HH^*\mid\Sigma_n\). Therefore \(\mathcal C^\perp\subseteq\mathcal C\). No squarefreeness of \(X^N-1\) is assumed. The displayed cyclic dual formula remains valid with repeated factors.

The dual of the projection onto \(E\), extended by zero outside \(E\), is a subspace of \(\mathcal C^\perp\). It is self-orthogonal. The MacWilliams/Cauchy–Schwarz argument for such a code is sound: after writing a systematic generator \([I\mid A]\), self-orthogonality gives \(AA^{\mathsf T}=I\), so \(x\mapsto xA\) is injective. The exponential moment bound then gives the claimed \(\exp(-\kappa z)\) low-weight probability, including arbitrary affine translates.

### 1.3 The small parity-defect case

The norm identity leaves total excess exactly \(z\). An odd coefficient with absolute value at least three uses at least eight units of excess, so the additional exceptional set \(J\) has size at most \(z/8\). The exponential-weight count for the possible values on \(E\cup J\), and the entropy bound for choosing \(J\), give the displayed prefactor. Endpoints are units and therefore are never exceptional for an actual factorization.

At step \(k\), with \(2k<d,e\), four distinct unrevealed lift bits occur in the four outer product/reversal coefficients. Their linear combinations have rank three, with exactly one parity relation. Earlier carries and the normalization term are measurable in the existing filtration. The four resulting signs are thus uniform on an affine parity hyperplane.

For such a sign vector, the largest atom of its signed sum is \(6/8=3/4\). The autocorrelation equation has a right-hand side already determined by previous steps. Prescribing exceptional values in advance avoids conditioning the fresh-bit distribution on those values. Since the pairs \(\{k,n-k\}\) are disjoint, at most \(|E\cup J|\) steps are omitted. Iterated conditioning yields the product bound in the source.

For balanced degrees, there are linearly many steps. Choosing a sufficiently small fixed threshold for \(z/N\) makes either this estimate or the code estimate exponential in \(-n\). The number of reduction divisors is \(\exp(O(n/\log n))\), including repeated factors. The union bound therefore remains exponential. Combining this balanced-factor bound with BSKK Theorem 2 proves the stated all-degree irreducibility estimate.

## 2. Inertia transpositions

### 2.1 Why the mixing lemma permits varying laws

All primes in this argument exceed \(2H\). Any nonzero difference of two possible coefficient values is then a unit modulo the product of their squares. In a monic polynomial quotient with unit constant term, any consecutive block of the appropriate number of powers of \(X\) spans the additive group. A nontrivial additive character must therefore be nontrivial at some power in each block.

The collision bound \(\sum_a\mu_j(a)^2\le1-\eta\) supplies the uniform Fourier contraction. This uses independence and the fixed \(H,\eta\), not identical distribution. The possibly deterministic constant and leading terms cannot increase the absolute value of a Fourier coefficient. Fourier inversion gives the pointwise version without an extra factor depending on the quotient size; Plancherel gives the displayed total-variation version.

### 2.2 The high-degree repeated-factor tail

Conditioning on the coefficients at indices not divisible by \(p\) fixes the derivative modulo \(p\). Unless it is zero, its irreducible factors of degree greater than \(L\) leave at most \(n/(L+1)\) candidates. The zero-derivative event has the stated exponentially small bound.

The coefficients at positive multiples of \(p\) remain independent. For a nonzero degree-\(d\) root \(\alpha\), the first \(\min(d,\lfloor(n-1)/p\rfloor)\) powers of \(\alpha^p\) are linearly independent. The remaining equation determines those coefficients modulo \(p\); reduction is injective on their supports. This proves the derivative tail bound. Applying the pointwise mixing estimate to squares of intermediate-degree irreducibles supplies the stronger fixed-cutoff tail used in the local limit.

### 2.3 The local criterion and limiting density

For odd \(p\), a reduction consisting of one double nonzero linear factor and otherwise simple factors has a ramified quadratic Hensel factor precisely when the value at the double root has valuation one. The discriminant product formula proves the forward implication. Conversely, valuation one of the resultant forces the reduced derivative multiplication map to have corank one, hence exactly that factor pattern. Inertia transposes the two ramified roots and fixes the unramified roots.

The quotient-ring Chinese remainder calculation gives
\[
c_p=\frac{(p-1)^2}{p(p+1)^2}=\frac1p-\frac4{(p+1)^2}.
\]
The factor \(X\) is excluded throughout because the bounded constant coefficient is nonzero. The two removed Euler factors correspond to \(X\) and the selected double root. Joint independence is obtained first at a fixed finite prime set and fixed degree cutoff, then the repeated-factor tail removes the cutoff.

For the quantitative version, \(B=K=\lfloor\log n/(100\log\log n)\rfloor\) and \(L\asymp_\eta\log n\) satisfy the necessary bounds. The largest polynomial modulus has degree at most \(6n^{1/100}\), the fourth power of the prime product is at most \(n^{1/25}\), and the joint Fourier error is exponentially small in a positive power of \(n\). The truncation errors are negligible compared with \(1/\log B\). Finally the finite Euler product is bounded using the harmonic sum. This validates the advertised \(O_{H,\eta}(1/\log\log(n+3))\) error.

## 3. Primitivity: all three block ranges

### 3.1 A simple local root detects a block size

On the irreducibility event, a \(\mathbb Q_p\)-root is fixed by a decomposition group. The block containing it is stable under that group, so its root product defines a monic degree-\(b\) polynomial over \(\mathbb Q_p\). Integrality puts it in \(\mathbb Z_p[X]\); reduction supplies the degree-\(b\) divisor. No assumption that \(p\) is unramified in the full splitting field is used.

For bounded block sizes, the local pattern with exactly one simple nonzero linear factor and no other factors through degree \(K\) forbids every divisor degree from two to \(K\). Its limiting density is positive. Independence at increasingly many fixed primes makes its absence arbitrarily unlikely.

### 3.2 The fixed lower cutoff in the four-prime sieve

This is a substantive adaptation of the published sieve, rather than a direct quotation of BSKK Lemma 9.4. Taking four fixed primes above \(2H\) makes the Fourier grid nondegenerate for every nonconstant finite-support law. A fixed large convolution power gives the hypotheses of Proposition 2.3. Shrinking the linear degree range leaves room for the sublinear buffer \(n^{9/10}\).

The manuscript explicitly redoes the sieve with
\[
m=\left\lfloor\frac{k^{9/10}}{8\log k}\right\rfloor.
\]
Because \(X\) never divides a reduction, no random \(X\)-power cutoff and no resulting \(\log n\) loss are needed. On the simultaneous smooth-part event, write a possible divisor as its smooth and rough parts. The least common multiple with the full smooth part has degree at most \(k+7m\log m\). The sieve remainder is bounded by \(m^{24}\) times the joint discrepancy: for a fixed modulus, its smooth part determines the sieve factor once the full smooth divisor is selected, and the rough part of the candidate divisor is fixed.

The main term is bounded by
\[
8^4m^{-4(1-(1+\epsilon)\log2)}.
\]
With \(\epsilon=1/100\), the weaker exponent used in the manuscript is
\[
a=4(9/10)(1-\log2-1/100)>1.
\]
Thus the degree-by-degree bound is summable over all \(k\ge K\). The simultaneous smooth-part error is also a negative power of \(K\). All thresholds on \(n\) depend on the fixed law and fixed prime set; the lower thresholds on \(k\) are absorbed into \(K_0\). This gives the required estimate uniformly for \(K_0\le K\le\theta n\).

Groups of four primes are used without conditioning the polynomial distribution on having roots. If a group has four simple roots and an intermediate block size exists, it forces the common-divisor event. The union bound consequently preserves the previously proved probability estimate. The limiting order—first degree, then cutoff, then number of groups—is explicit.

### 3.3 Bounded numbers of blocks and bounded-degree subfields

If there are \(t\) blocks, the fixed field of the block stabilizer is a degree-\(t\) subfield of a root field. The tower discriminant formula and the coefficient-norm discriminant bound give \(D_K\le[n(1+nH^2)]^t\). The checked integral-generator theorem yields polynomially bounded coefficients for a defining polynomial \(T\). For fixed \(H,t\), there are only polynomially many candidates.

The splitting-field discriminant estimate is valid even though the selected monomial basis need not be an integral basis: its integral lattice has finite index in the full integer ring, and its discriminant is the field discriminant times an integer square. Hadamard bounds that lattice discriminant. The splitting-field degree is at most \(t!\), so both degree and discriminant are controlled in the form needed for Chebotarev.

Each irreducible candidate has a derangement conjugacy class. For \(X=\sqrt n/\log n\) and primes in \([e^{X/2},2e^{X/2}]\), the unconditional Chebotarev range is satisfied uniformly. The exceptional zero is retained. Its effective distance bound gives a polynomially small lower bound for the available prime mass; the exponentially smaller error cannot swallow it.

The weight selecting these primes is deterministic once \(T\) is fixed, and no conditioning on the occurrence of \(K\) is performed. It is admissible for BV Proposition 34. If \(T\) actually generates a subfield of the root field, a simple root modulo such a prime would produce a forbidden \(\mathbb Q_p\)-root of \(T\). Therefore only primes dividing the random polynomial discriminant can contribute to the restricted root count. Their total contribution is at most \(O_H(n^2\log n\,e^{-X/2})\).

The unconditional variance estimate is \(O_\mu(e^{-c_\mu X})\). Chebyshev's inequality, the polynomial lower bound on prime mass, and the polynomial candidate count give \(O_{\mu,H,t}(e^{-c_{\mu,H,t}\sqrt n/\log n})\). This establishes the last block range with no common zero-free assumption.

## 4. Combining the proofs and retaining the boundaries

A primitive group containing a transposition is symmetric: the edges corresponding to its conjugate transpositions form a graph whose components are a block system; primitivity makes the graph connected, and edge transpositions generate the full symmetric group. Combining the inertia and primitivity estimates gives the additive Galois comparison. Combining that comparison with the independently proved sign irreducibility estimate gives the all-degree Littlewood result.

The fixed-endpoint binary corollary additionally uses Kogler's binary irreducibility theorem. The interval-law corollary additionally uses the corresponding BSKK irreducibility theorem. The random Eisenstein corollary has deterministic irreducibility by Eisenstein and then applies the comparison. These deductions should not be conflated with a proof of asymptotic irreducibility for every finite-support law.

The integer phase-retrieval corollary is valid with competitors supported on the specified \(n+1\) coordinates. Formal degree-\(n\) reversal makes the difference of reciprocal products have degree at most \(2n\). Its vanishing at \(2n+1\) distinct roots of unity forces equality; the endpoint product then forces both endpoints to be units and the competitor to have degree \(n\). Unique factorization gives only the signed polynomial or signed reversal on the irreducibility event. No stability claim is made.

The normal-closure and intermediate-field statements follow from the point stabilizer in \(S_n\), and the quantitative discussion keeps the strengths of the estimates separate. The full symmetric-group conclusion is qualitative because the intermediate-block argument takes successive limits. The manuscript does not claim the sharper analytic reducibility asymptotic from this direct proof.

## Recommended Atlas treatment

- Publish the complete uploaded proof in separate Littlewood and shared-method notes, with the author's credit and primary citations.
- The original fair-sign probability scope can record the all-degree irreducibility theorem and the full symmetric-group limit. Do not imply that every sign polynomial is irreducible.
- Keep the unrestricted Kac irreducibility scope partial. Record the full finite-support Galois comparison with its exact conditioning statement and bounded constant-term hypothesis.
- Keep the precise cyclotomic asymptotics in a separate note headed by their explicit zero-free hypothesis.
- The full all-degree Littlewood result is a substantial family result suitable for the grouped first-glance view. Individual technical lemmas, the phase-retrieval consequence, and the additive Kac comparison should not become a collection of separate first-glance cards.
- Preserve the uploaded source and record the editorial split. Source fidelity and strict mathematical rendering should be checked independently of the mathematical audit.

## Web edition and reproducibility checks

The four notes live in `content/named-updates/2026-12-14-littlewood/`:

| Note | Retained proof scope | Mathematical expressions in the HTML |
|---|---|---:|
| `littlewood-factor-reversal.html` | Complete source Section 2 and the phase-retrieval consequence | 349 |
| `random-inertia-transpositions.html` | Uniform theorem and complete source Section 3 | 257 |
| `random-primitivity-and-symmetric-groups.html` | Exact general model, comparison theorem, complete Section 4, Eisenstein and interval consequences | 454 |
| `littlewood-full-symmetric-groups.html` | Exact sign model, main theorem, complete deduction and source boundaries | 27 |

The renderer `scripts/littlewood_20261214/render_sources.py` uses the immutable original manuscript, retained numbering compiled from its counters, and explicit section boundaries. For every complete retained section, it compares the full ordered list of inline and displayed mathematical expressions before and after splitting. It also checks source hashes, duplicate anchors, references, control characters, and accidental literal backslash-n sequences outside mathematics. Original theorem, equation, and section numbers are preserved across the four linked notes. Two counter-neutral typography substitutions were used only in a temporary numbering compilation; the retained source and rendered mathematical tokens are unchanged.

On 14 December 2026, `python -B scripts/littlewood_20261214/render_sources.py --check` reproduced all four notes exactly. A separate strict KaTeX pass accepted all 1,107 mathematical expressions in the HTML and manifests, and 116 internal and cross-note anchor references were checked. These are source-preservation and publication checks; they are not a substitute for the mathematical argument or a claim of formal verification.

Final attribution addition: the interval corollary also credits Blachar–Breuillard–Kozma, Corollary 1.2, for the prior full-group result at fixed interval lengths greater than exp(12), with its sharper logarithmic error. These three added mathematical expressions pass strict KaTeX; the source manuscript remains byte-for-byte unchanged. The final full-site build validates the complete integrated edition.
