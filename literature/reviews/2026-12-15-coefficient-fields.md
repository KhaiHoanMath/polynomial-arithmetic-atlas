# Coefficient fields, complete factors and family organization

Review date: 15 December 2026. Author: Khai-Hoan Nguyen-Dang.

## Outcome and scope

The two supplied summaries were compared with the current repository and with
the complete accompanying research bundle. The previously prepared totally real
extension was reviewed and integrated into the current main branch without
replacing the intervening Galois continuation or catalogue interface work.
The source archive contains 24 unchanged payload files and their original
manifest. Archived publication and verification statements remain dated source
records; this review and the edited notes describe the present edition.

The mathematical review supports the full stated factorization and preservation
theorems. It also establishes a strengthening of the supplied Newman result:
the coefficient field may be any CM number field, without a stable-prime
hypothesis. Complete proofs, rather than finite numerical extrapolations, are
given in the seven edited notes.

## Rudin–Shapiro: all levels, powers and three coefficient fields

For the standard recurrence, write

\[
F_k=P_k/(X+1)^{k\bmod2},\qquad
G_k=Q_k/(X-1)^{k\bmod2}\qquad(k\ge2).
\]

Every \(F_k(X^r)\) and \(G_k(X^r)\), \(r\ge1\), is irreducible over
\(\mathbb Q\) and over \(\mathbb Q^{\mathrm{tr}}\). The latter means the
field of algebraic numbers all of whose rational conjugates are real, not all
real algebraic numbers. The forced factors are explicitly decomposed into
rational cyclotomic factors, or into real linear and irreducible quadratic
factors over the totally real field. Levels zero and one and their unit signs
are treated separately.

Over \(\mathbb Q(i)\), the only extra residual splitting occurs at level
\(k=3\). Each residual then has two explicitly displayed irreducible factors
of degree \(3r\), for every positive input power. The proof uses the integral
polynomial norm obstruction, an exact evaluation at minus one, and a uniform
recurrence modulo seven. Its finite period certificate verifies the recurrence
identities; the written argument covers the infinite sequence of remaining
indices. The Gaussian cyclotomic factors and all normalized autocorrelation
mates, including the companion transport, are stated separately.

The root-field arithmetic chapter concerns \(\mathbb Q(\beta)\), for a root
of a rational residual composition. It determines every prime above two,
ramification and residue degrees, the two-part of the generated-order index,
and the signature. The principal-ideal statements apply to the indicated
\(P\)-residual fields. The negative base discriminants are not asserted for
every input power; even powers have different real-root counts for the two
companions. The full splitting-field Galois classification remains Partial.

## General factor theorems and their distinct hypotheses

| Family | Hypotheses that must remain explicit | Complete conclusion |
| --- | --- | --- |
| Littlewood | Length a power of two; rational nonreciprocal irreducible factor; totally real target field | Every positive input power remains irreducible, including over the union field \(\mathbb Q^{\mathrm{tr}}\). |
| Newman | Coefficients zero or one, constant term one; rational nonreciprocal irreducible factor | Every positive input power remains irreducible over every totally real or CM field, and over \(\mathbb Q^{\mathrm{tr}}(i)\). No stable prime or length restriction is required. |
| Prime-power phase | One prime controls length and coefficient orders; the target field is totally real or CM with a conjugation-stable prime above that prime; the starting factor is irreducible over that field | Non-Hermitian-reciprocal factors preserve irreducibility under every input power. Hermitian-reciprocal factors compose only into Hermitian-reciprocal irreducible factors. |

The Littlewood proof includes a length-seven counterexample to removing its
length hypothesis. The Newman proof includes the reciprocal example
\(\Phi_5\), which splits over \(\mathbb Q(\sqrt5)\). The phase proof uses
the Gaussian splitting of \(F_3\) to show why rational base irreducibility
cannot silently be substituted for irreducibility over the stated CM field.
General CM mate coefficients occupy a common coset of the field's full
prime-primary roots of unity; they need not stay in an arbitrarily smaller
input alphabet.

The common method note isolates the integral factor swap and a proved
reduced-denominator proposition, distinguishing the base field from the target
field. It does not assume preservation under scalar extension in the course of
proving it. The root-field disjointness consequences concern one root field;
they do not identify its normal closure or assert the same disjointness for
the entire splitting field.

## Primary literature and attribution

Filaseta, *On the factorization of polynomials with small Euclidean norm*
(1999), [author PDF](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf),
Theorem 3, proves all-power irreducibility over the rationals when the Newman
polynomial itself is irreducible and nonreciprocal. Lemma 3 and the subsequent
proof provide the autocorrelation, evaluation-at-one and positivity mechanism.
The new note credits that mechanism, adds trace and common-phase descent over
the larger fields, and treats individual rational nonreciprocal factors.

Schinzel, *On the product of the conjugates outside the unit circle of an
algebraic number*, Acta Arithmetica 24 (1973), 385–399,
[original scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa24/aa2445.pdf), supplies an
earlier totally real and CM coefficient-field theorem for trinomials. The
original scan, rather than its defective extracted exponents, determines the
statement: Corollary 2 treats general exponents, while the relation between
the exponents belongs to the golden-ratio exception. The proof notes make no
claim that the coefficient-field phenomenon has no classical antecedent.

Bary-Soroker, Hokken, Kozma and Poonen,
[*Irreducibility of Littlewood polynomials of special degrees*](https://math.mit.edu/~poonen/papers/littlewood.pdf),
Theorem 1.2 and Remark 1.4, provide the dyadic-degree probability estimate.
For odd degree at least three, irreducibility excludes reciprocity. The new
deterministic theorem therefore gives an exact equality of the base
irreducibility event and the simultaneous all-power, totally real event.
There is no infinite union bound and no stronger numerical decay constant is
claimed.

Erdélyi's [author manuscript](https://people.tamu.edu/~terdelyi/papers-online/RS17_rev.pdf),
Problem 2.13, is the exact unit-circle zero question addressed by the reciprocal
gcd theorem. Its adjacent attribution of the one-real-zero result to Brillhart
is retained. Standard cyclotomic and Hasse-derivative ingredients have their
own primary references in the dedicated proofs.

## Organization and verification

The edition adds five exact scoped records and seven focused notes. The old
mixed Rudin–Shapiro proof is partitioned among the Rudin–Shapiro, Littlewood and
phase families. Its 1,012 mathematical expressions are retained exactly in
their owning intervals, including shared source context; old section URLs
continue to resolve. The seven edited notes contain 1,372 ordered mathematical
expressions and 63 unique heading anchors.

The complete build has 888 scoped records, 294 family guides, 1,076 proof
chapters, 71 related-family collections, and 176 selected substantial results.
Every new record has one family owner. All 53 original Partial factorization
records are preserved. None of the new records claims a complete splitting-field
group, so none is added to the completed-result highlights.

The exact Gaussian replay matches its supplied expected output. Exhaustive
support checks over GF(4) and GF(9), with nontrivial residue involutions, examine
8,418 candidates in nine cases and obtain exactly the 30 expected scalar-grid
solutions. The existing Rudin–Shapiro verifier also passes its 511 local blocks,
278 recurrence expansions, complete Newton hulls through level 12, 54 binary
composition cases with 232,510 factor allocations, and 88 characteristic-zero
composition checks. These finite checks corroborate identities; they are not
substitutes for the unbounded proofs.

Nine independent maximal-order computations also pass, including degrees 15
and 21, the first nonzero two-adic index, and the opposite signatures of the
squared \(P_2\) and \(Q_2\) residuals. Exact Gaussian-integer identities verify
the companion-mate transport at levels zero through four. These computations
have a pinned, read-only replay with hard timeouts and failure exits; an
additional degree-30 exploratory calculation that timed out is not included
in the passing certificate or used in any proof.

The full website check passes for 1,760 pages, 88,328 local links and assets,
all citation keys, and rendered mathematics. Source fidelity, catalogue status,
family ownership, compatibility routes and proof partitions are checked by the
build and edition tests. Both repository validation and publication require the
new verification job; all preceding publication gates are retained.

This review records independent readings within an AI-assisted research process,
not external peer review or a Lean formalization. The separate archived
zero-free formalization retains its stated external verification boundary.
Support of the Morningside Center of Mathematics, Chinese Academy of Sciences,
is gratefully acknowledged.
