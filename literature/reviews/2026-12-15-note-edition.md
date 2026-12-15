# Reading the family proofs

15 December 2026

The [Methods index](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/methods.html) and the [selected results](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/contributions.html#new-results) serve different purposes. A method explains a step that can recur in many problems. A result names a family, its coefficient field, the parameters that are free, and the action actually proved. The proofs now link both ways.

## Corrections to mathematical statements

### Restriction to a quadratic field

In [Taylor sections, `4](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/taylor-local-and-radical-tests.html#rational-seeds), take a nonempty list of distinct nonzero roots with splitting field \(L\). For \(\operatorname{Gal}(L/\mathbb Q)\) isomorphic to \(C_2\) or \(S_3\), the maximal abelian subextension \(F\) is quadratic. An automorphism of \(L\) and one of \(\mathbb Q(\zeta_d)\) extend to the compositum precisely when their restrictions agree on the intersection. When \(F\) has fundamental discriminant \(D\), the only possible condition occurs for \(|D|\mid d\). In that case compare the action on \(\sqrt D\) with the Kronecker character evaluated at the cyclotomic exponent.

The sign on the union of several orbits can lose that information. For \(\{\pm\sqrt2,\pm2\sqrt2\}\), conjugation is a product of two transpositions. Yet \(\zeta_8\mapsto\zeta_8^3\) negates \(\sqrt2\). The [abelian radical lemma](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/cubic-seed-radical-groups.html#abelian-radicals) also makes explicit that the radical and the chosen primitive root of unity are in the extension field.

See P. Moree, [On the density of primes in arithmetic progression having a prescribed primitive root](https://arxiv.org/pdf/math/9912252), Lemmas 1 and 2.

### Denominator reversal and quadratic descent

The [reciprocal denominator argument](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/denominator-reversal-hypergeometric-rational-compositions.html) uses a specialization in addition to generic degrees. Section 6.3 specifies a sufficient condition on \(P_n(Y;q^{1-n})\) and exhibits a reducible quadratic if one keeps only the generic degree assumptions. For the cleared polynomial \(H=V^n\mathcal E_n(U/V)\), the top coefficient in \(Z=B+D/B\) includes \(V^n\). The proof checks its valuation, the content in \(K(A)[X]\), and both possibilities for \(G(\infty)\).

The separate step from \(Z\) back to \(B\) uses the nonsquare parameter \(D\) and a squarefree reduction of full degree at \(Z^2-4D\). Full degree in the generic field alone does not suffice for that step. In the Askey–Wilson and \(q\)-Racah applications, each specialized spectral root varies with an independent parameter, so it avoids the finitely many critical values and the value at infinity of the fixed rational map. The degree of that map is written \(d_G\) to distinguish it from \(D\). See [DLMF `18.28](https://dlmf.nist.gov/18.28) for the polynomial conventions.

### Probability and parameter ranges

The [finite-support comparison](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/random-primitivity-and-symmetric-groups.html#thm-general-reduction) assumes a fixed nonconstant law for the interior coefficients, independent sampling, and an independent uniformly bounded nonzero constant coefficient. For the degenerate interior law at zero and constant coefficient \(-2\), the polynomial \(X^n-2\) is Eisenstein. Its splitting field is contained in \(\mathbb Q(2^{1/n},\zeta_n)\), of degree at most \(n\varphi(n)<n!\) for \(n\ge4\). The fair-sign limit uses an additional irreducibility theorem.

The [necklace factorization](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/necklace-2pq-complete.html#necklace-2pq-theorem) at index \(2pq\) assumes primes \(p>q\ge5\). The [octic proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/integer-reciprocal-octics-quartic-octic-complete-factorization.html) concerns \((X^4+1)^2-aX^6\), \(a\in\mathbb Z\). The headings now preserve these restrictions. All original fragment identifiers remain in place.

## Distinguishing the quotient and the lift

In the coordinate \(F_n(Y)=P_n^{(a,0)}(1-2Y)\), a Jacobi root gives two Zernike roots, up to the zero removed in the radial normalization. At \(a=4,n=3\), the cubic has discriminant \(504^2\). Its cyclic action on the three pairs is already exceptional. At \(a=6,n=4,10\), the Jacobi group is symmetric, but the squared Vandermonde product and the product of the roots have the same nonsquare class. This identifies the sign on the pairs with the parity of the number of flips. To determine the group one must also prove the lower bound for the kernel. The [Zernike proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/zernike-jacobi-six-eight-complete-groups.html) supplies it.

The classical identities are in [DLMF `18.5](https://dlmf.nist.gov/18.5) and [18.16.19](https://dlmf.nist.gov/18.16.E19). The Legendre and Kaneko–Zagier arguments are discussed in K.-H. Nguyen-Dang, [Arithmetic of Jacobi polynomials](https://arxiv.org/abs/2611.35364), ``2–5. The fixed numerical endpoint exceptions above are checked in their respective family notes. For the permutation-group step, compare G. A. Jones, [Primitive permutation groups containing a cycle](https://arxiv.org/pdf/1209.5169), Theorem 1.1 and Corollary 1.3.

## Reproduction and scope

- [Exact example checks](2026-12-15-note-checks.py) use rational arithmetic, polynomial identities, discriminants and finite-field factorizations. The [worked examples](2026-12-15-methods-examples.py) have their own checks.
- [Editorial corrections](../../content/note-corrections.json) pair each source passage with its revision. The build checks uniqueness before typesetting. The four original transcriptions and their source checks remain intact. The Littlewood overview and necklace title are generated from the updated renderers.
- [Note introductions](../../content/note-edition.json) are keyed by stable proof slug. On a page without a separate introduction, a method summary is eligible only for the one primary proof of a single selected result. A supporting proof links to the whole statement without inheriting its conclusion.
- [Publication tests](../../scripts/family-organization.test.mjs) check section links, the paired result and method links, the correspondence between source intervals and their published destinations, and the corrected passages. They test the edition. They cannot certify every mathematical argument in the archive.
