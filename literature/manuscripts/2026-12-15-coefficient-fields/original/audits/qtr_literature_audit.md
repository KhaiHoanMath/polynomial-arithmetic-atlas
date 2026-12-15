# Literature audit: totally real strong factors

Research audit, 15 December 2026 in the user's timezone. The assertion checked is that each nonreciprocal rational irreducible factor of a Littlewood polynomial of length \(2^k\) stays irreducible over every totally real number field after every monomial input power. The analogous Newman assertion, with no length restriction, is proved in `newman_totally_real_extension.md`. No historical priority claim is made.

## Conclusion

No primary source stating either exact totally real extension assertion was located. The closest established ingredients are Filaseta's rational Newman composition theorem and autocorrelation proof, Schinzel's uniform factor bounds over totally real or CM fields, and the classical trace/AM–GM argument for algebraic integers. The manuscript can state and prove its corollary with this attribution. It should not call it the first such theorem or the solution of a named conjecture on the evidence of a search.

## Filaseta: exact antecedent and difference

Michael Filaseta, **On the factorization of polynomials with small Euclidean norm**, in *Number Theory in Progress*, Vol. 1 (1999), 143–163. DOI [10.1515/9783110285581.143](https://doi.org/10.1515/9783110285581.143). [Author PDF](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf).

Theorem 3 states that an irreducible nonreciprocal integer polynomial with coefficients in \(\{0,1\}\) and constant term one remains irreducible after every positive monomial input power. The field is \(\mathbb Q\); the equivalent binomial formulation uses \(\mathbb Q(\alpha)\). The theorem and its proof do not state preservation over arbitrary totally real fields.

Lemma 3 proves that integral autocorrelation mates of a Newman polynomial are Newman polynomials up to sign. The proof of Theorem 3 then uses positivity to force their exponents onto the input grid. These are direct antecedents of our argument. The added trace estimate permits coefficients initially in the ring of integers of a totally real field. Reduced denominators allow the chosen irreducible polynomial to be a factor of a possibly reducible Newman polynomial.

For Littlewood polynomials signs permit cancellation, so a different support argument is required. At dyadic length the characteristic-two weight and Hasse-derivative lemma supplies it. Trace equality again makes every coefficient of the descended mate \(\pm1\), allowing its reduced denominator to descend to \(\mathbb Q[X]\).

## Schinzel: field-uniform factor bounds

A. Schinzel, **On the product of the conjugates outside the unit circle of an algebraic number**, *Acta Arithmetica* **24** (1973), 385–399. [Primary scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa24/aa2445.pdf).

A. Schinzel, **Addendum to the paper “On the product of the conjugates outside the unit circle of an algebraic number”**, *Acta Arithmetica* **26** (1975), 329–331. DOI [10.4064/aa-26-3-329-331](https://doi.org/10.4064/aa-26-3-329-331). [Primary publisher record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/26/3/100610/addendum-to-the-paper-on-the-product-of-the-conjugates-outside-the-unit-circle-of-an-algebraic-number). The complete publisher scan was downloaded and all three printed pages were read.

Theorem 2′ of the addendum permits a totally real field or a totally imaginary quadratic extension of one and bounds a product of conjugate roots outside the unit circle for a polynomial not proportional to its conjugate reciprocal. Theorem 3′ bounds the number of irreducible factors of this type, with multiplicities, using coefficient norm and content. Corollary 2′ emphasizes that the bound is independent of the larger field when the coefficient field is fixed.

This is a substantial classical antecedent to working uniformly over totally real and CM fields. It is not an assertion that every rational nonreciprocal irreducible factor of a Newman or Littlewood polynomial remains irreducible over those fields. The inspected statements contain no dyadic-length phase-support hypothesis and no all-input-power mate bijection. The additional conclusion in our proof is descent of the actual factor, from equality in the trace estimate and uniqueness of a reduced denominator.

The original 1973 paper also contains a direct irreducibility precedent that should be credited: **Corollary 2, printed page 387**, treats \(X^n+\varepsilon X^m+\eta\), with \(n>m>0\) and \(\varepsilon,\eta\in\{1,-1\}\), over every totally real or CM field \(K\). After removing the maximal cyclotomic factor, its nonconstant remainder is irreducible over \(K\), except when \(\sqrt5\in K\) and the polynomial has the form \(X^{2m}\pm X^m-1\). The exception has the displayed golden-ratio binomial splitting. Thus some nonreciprocal sparse families already had this very strong extension-field irreducibility in 1973. In particular, the totally real part of the Newman theorem for trinomials overlaps a classical result. This corollary was read directly in the journal scan, together with its field hypotheses on printed page 385. It still does not state the general Newman-factor or dyadic Littlewood-factor theorem.

## The Littlewood probability theorem

Lior Bary-Soroker, David Hokken, Gady Kozma, and Bjorn Poonen, **Irreducibility of Littlewood polynomials of special degrees**, *International Mathematics Research Notices* **2025** (21), rnaf326. DOI [10.1093/imrn/rnaf326](https://doi.org/10.1093/imrn/rnaf326). [Primary author version](https://math.mit.edu/~poonen/papers/littlewood.pdf).

Theorem 1.2 gives the rational irreducibility probability estimate in degrees \(p^r-1\), including \(p=2\). It does not state irreducibility over \(\mathbb Q^{\mathrm{tr}}\), a deterministic individual-factor composition theorem, or a simultaneous result for all input powers. Those consequences require the independently proved mate descent. For dyadic lengths greater than two, irreducibility of the odd-degree polynomial implies nonreciprocity, so the deterministic result transfers the probability estimate without a union bound.

## Unit-circle scope

Pradipto Banerjee and Amit Kundu, **Factorization of composition of reciprocal polynomials with monomials**, *Journal of Number Theory* **256** (2024), 79–96. DOI [10.1016/j.jnt.2023.09.001](https://doi.org/10.1016/j.jnt.2023.09.001). [Primary publisher theorem statements](https://www.sciencedirect.com/science/article/abs/pii/S0022314X23001907).

Theorem 1 assumes that a monic irreducible rational polynomial has a root on the unit circle and concludes that every factor after any input power also has such a root, hence is reciprocal. Theorem 2 guarantees a reciprocal factor after odd input powers for an irreducible reciprocal polynomial. “Unimodular” here concerns a root, not coefficients.

For an irreducible \(A\) over a conjugation-stable field, with \(A^\dagger=X^{\deg A}\overline{A(1/X)}\), a unit-circle zero \(\alpha\) satisfies

\[
A^\dagger(\alpha)=\alpha^{\deg A}\overline{A(1/\bar\alpha)}
=\alpha^{\deg A}\overline{A(\alpha)}=0.
\]

Consequently \(A\) is proportional to \(A^\dagger\). Thus a non-Hermitian-reciprocal irreducible factor has no unit-circle root. The converse is false in general: \(X^2-3X+1\) is irreducible and reciprocal, with neither root on the unit circle. This example illustrates the general logical implication; it is not claimed to occur among the phase-polynomial factors.

The phase and totally real proofs assume no unit-circle root. They also do not prove that every reciprocal factor in the phase families has one. Reciprocal-factor preservation says only that every irreducible factor after substitution is reciprocal, not that the entire substituted polynomial stays irreducible.

Another exact antecedent is Michael Filaseta and Douglas B. Meade, **Irreducibility testing of lacunary 0,1-polynomials**, *Journal of Algorithms* **55** (2005), 21–28, DOI [10.1016/j.jalgor.2004.10.005](https://doi.org/10.1016/j.jalgor.2004.10.005); [primary author preprint](https://people.math.sc.edu/filaseta/papers/lac01papurl.pdf). Lemma 2 states that a reciprocal Newman polynomial has no nonreciprocal integer-polynomial divisor. Its elementary proof, read in full on preprint pages 2–3, compares the first unmatched exponents of two nonnegative autocorrelation mates. This gives reciprocal-factor preservation for entire reciprocal Newman polynomials and their input powers over \(\mathbb Q\). The paper explicitly takes irreducibility over the integers; it does not state the totally real coefficient-field version or the arbitrary dyadic Littlewood-factor theorem.

## Search and verification record

Both search engines were used for combinations of Littlewood, Newman, 0,1-polynomial, nonreciprocal/non-reciprocal, totally real field, CM field, irreducible over, strong irreducibility, and \(\mathbb Q^{\mathrm{tr}}\). The papers above and Banerjee–Kundu's 2024 *Integers* paper on the reciprocal Newman composition question were checked in primary versions. Unrelated hits on Littlewood's Diophantine approximation conjecture, the de Bruijn–Newman constant, and Littlewood–Richardson coefficients were excluded.

A December 2026 turnpike preprint supplied a pointer to Schinzel's addendum, but the assessment here is based on Schinzel's own scan. No unverified secondary claim is an input to our proof.

The independent arithmetic audit in `research/round3/arithmetic/cm_field_phase_descent_audit.md` approves the CM stable-prime argument and the totally real strengthening, including rationality of every descended mate and the reduced-denominator step. The companion Newman note supplies its proof in full.
