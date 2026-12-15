# Independent audit of the CM-field phase extension

Audited 15 December 2026 (Asia/Shanghai), against `research/round3/combinatorial/cm_field_phase_descent.md`.

**Conclusion: no mathematical gap found.** This covers the stable-prime hypothesis, residue involution, trace equality, and both factor consequences. It does not assert historical novelty or another catalogue-row completion.

The stable-prime hypothesis makes reduction commute with Hermitian reciprocation. The residue involution may be nontrivial: multiplicities at 1 still agree, and the Hasse/Pascal matrix remains invertible over the larger field. An extension of the involution to the algebraic closure need not have order two there. This is harmless: the only required assertion is that reciprocal multiplicity is the original multiplicity at another nonzero root, and all such multiplicities are bounded by D.

Canonical CM conjugation commutes with complex embeddings; all embeddings of a totally real field are real. Hence the trace argument is positive in every embedding, and the norm product is the positive integer Norm(a)^2. The integral endpoint product is a unit, so both endpoints survive reduction. Equality forces all conjugate absolute values to be one, allowing Kronecker's theorem. The kernel of reduction on roots of unity is the p-primary subgroup, by the geometric-sum argument for prime-to-p orders.

The strong-irreducibility argument uses integral closedness, substituted Bezout identities, and uniqueness of reduced rational-function denominators; no UFD or Galois hypothesis is needed.

The reciprocal-factor assertion is valid too. A nonreciprocal irreducible factor V of a composed reciprocal factor could be reversed inside the whole composed polynomial. Support descent gives V-dagger/V in K(X^r). Coprimality then forces V=cB(X^r), giving a nonconstant proper factor B of the original irreducible factor. The only full-degree case is itself reciprocal. Thus no such V exists.

## Added audit: every totally real extension

Section 5 was independently checked after it was added. Its stronger corollary is valid: a rational irreducible nonreciprocal factor A of a Littlewood polynomial of length 2^k has A(X^r) irreducible over every totally real number field, hence over the field of all totally real algebraic numbers.

The extra point is descent of the entire phase mate to Q. Over a totally real field every root of unity is plus or minus one. Trace equality therefore makes the mate H rational, even though the proposed factor V originally has coefficients in the larger field. Thus V*/V=H(X^r)/F(X^r) lies in Q(X^r), and uniqueness of the reduced denominator over the larger field forces V to be a scalar multiple of a rational polynomial c(X^r). Substitution preserves coprimality of the rational reduced numerator and denominator, by Bezout. The resulting c properly divides the rational irreducible polynomial A, a contradiction. No assumption that A is initially irreducible over the larger field has entered.

The final passage to the infinite totally real field is justified because finitely many totally real algebraic coefficients generate a finite totally real field. The optional compatible CM-extension version with no new roots of unity has the same valid coefficient-descent argument.

## Integrated manuscript check

The root-owned `atlas/literature/manuscripts/2026-12-14-rudin-shapiro-completion/phase-alphabets.md` was read after integration. Theorems W1--W4 retain the audited hypotheses and arguments correctly. The root-field linear-disjointness assertion is exactly the unchanged minimal-polynomial degree over each finite totally real extension; the manuscript correctly refrains from asserting it for the entire splitting field.

Corollary W5's displayed factorizations of X^r+1 and X^r-1 have correct parity exponents and product ranges, including r=1 and r=2. Every paired angle lies strictly between 0 and pi, so the quadratic discriminant is negative at the identity real embedding and the quadratic is irreducible over Q^tr. The k=0 and k=1 cases and the sign for Q_1 are correct. No transcription or logical defect was found in this integrated section.
