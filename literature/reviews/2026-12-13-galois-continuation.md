# Complete Galois groups: arithmetic and parameter-cover continuation

**Review date:** 13 December 2026. The starting point is the live Atlas and the
repository through commit `009b90e`, including the preceding Galois-completion
edition and the concurrently published omitted-family edition. Those results
and their attribution are preserved. This edition adds ten complete proof
chapters and thirteen separately scoped catalogue records.

The resulting catalogue has 758 scoped records. Its current inventory contains
77 records with proved irreducibility or factorization and Galois status
Partial, Not determined, or Open: 32 are irreducible scopes and 45 are
factorization scopes. Records marked Not applicable are excluded. These
records are retained in the JSON and CSV candidate inventories beside the
proofs. Broad parent records remain partial when their scope is wider than
the completed subfamilies.

## What is completed

1. **Perron trinomials over the rational numbers.** For
   \(f=X^n+cX+1\), put \(C=|c|\), \(r=v_2(c)\), \(a=c/2^r\),
   and \(e=v_2(n)\). If \(16\mid c\ne0\), \(\gcd(n,a)=1\),
   \(e\le4\), \(e<r\), and either \(C\le192\) or
   \(n\ge2(C+1)\lceil\log_2(C+1)\rceil+1\), then the group is
   exactly \(S_n\). In particular coefficients \(\pm32,\pm64,\pm128\)
   are completed in every degree not divisible by \(32\).
2. **The omitted common-sixteen degree class.** If
   \(n=16m\), \(\gcd(m,83!)=1\), \(c=16a\) with \(a\) odd and
   \(\gcd(n,a)=1\), the same coefficient-size or degree hypothesis gives
   \(S_n\). For \(c=\pm16\), this supplies an infinite portion of the
   formerly omitted class \(n\equiv16\pmod{32}\).
3. **Binomial-tree root potentials over function fields.** Every real shift,
   every input power and every real two-point cyclic potential cover has an
   explicit geometric group. The binary-tree permutation part and all
   rotation relations are evaluated. Every rational instance has its exact
   arithmetic action and constant field.
4. **Binomial-tree unit potentials over the rational numbers.** The critical
   norm sequence proves the full binary-tree group in every depth. The
   separate input-power theorem treats every positive integer exponent
   and evaluates the full arithmetic permutation group, including every
   sibling-pair relation and cyclotomic constraint.
5. **Laguerre under every cyclic rational parameter cover.** Every rational
   multiplier and nonrational branch pair is included. The seven exceptional
   low-degree rows have exact arithmetic constants and actions. For degree
   at least six, every rational map whose geometric Galois closure has genus
   zero preserves the full wreath group.
6. **Laguerre under natural Chebyshev parameter covers.** Every seed degree,
   input power and Chebyshev index is classified. Every member is irreducible
   over \(\mathbb Q(t)\); the exact geometric exceptions have constant
   field \(\mathbb Q(\zeta_d,\sqrt2)\).
7. **Continuous big q-Hermite quadratic seeds.** Every nonzero rational base
   other than \(1\), every rational shift and both powers are classified.
   The sole exceptional mechanisms are a binomial degeneration and the
   explicit square-norm curve \(B^2=4q/(q-1)\).
8. **Continuous big q-Hermite at base minus one.** Every seed degree is
   factored completely, including multiplicities. The joint group of the
   repeated quadratic block and residual is evaluated, with one common
   arithmetic cyclotomic multiplier.
9. **Higher-order Eulerian polynomials.** From index four onward, every
   rational order map with genus-zero geometric Galois closure preserves
   the full wreath group. Every natural Chebyshev order is included in all
   positive degrees. Every cyclic rational order map has a complete
   low-index exception table and explicit arithmetic constants.

10. **Perfect-monodromy parameter covers.** A common-quotient argument
    preserves the full geometric and arithmetic groups whenever the parameter
    map has perfect geometric monodromy. The classical degree-eight
    level-seven modular map gives explicit families for every Laguerre degree,
    every positive Eulerian degree, every input power and every rational
    source and target Möbius change. Its normal closure has positive genus,
    so this also goes beyond the genus-zero theorem.

## Proof mechanisms

The arithmetic Perron argument combines a local cyclotomic splitting lemma,
an exact dyadic different calculation, the quotient by the subgroup generated
by transpositions, unconditional small-discriminant bounds and a positive
Pell-unit obstruction. The common-sixteen theorem also proves that its root
field has no proper subfield of odd index.

For rational parameter covers, the decisive invariant is the branch support
of a cyclic character. A nontrivial intersection with a rational Galois
closure would have a cyclic quotient with rational source. Such a cyclic
cover has exactly two branch points. Showing that every nontrivial character
needs at least three branch points therefore proves disjointness. The small
indices are treated by computing every possible character separately.

For binomial trees, disjoint critical orbits give the full binary-tree seed
group. Valuation vectors recover the full radical relation module; arithmetic
norm constants determine the final semilinear action. At numerical unit
potentials, pairwise coprime critical norms give the full arithmetic tower,
and real signatures control its radical extensions.

## Literature and attribution

The underlying families and standard inputs retain their original attribution.
The source comparisons in the proof directories record precise theorem or
equation numbers. In particular:

- Jones–Manes, *Galois theory of quadratic rational functions*, Commentarii
  Mathematici Helvetici 89 (2014), 173–213, supplies the arithmetic arboreal
  context, Stoll's invariant-module lemma (Lemma 3.6), and a published route
  to the unpowered binomial-tree arithmetic theorem (Proposition 4.1 and
  Corollary 5.14).
- Jones, *Number fields unramified away from 2*, Section 2, records the
  degree-at-most-eight normal-closure classification and Harbater's
  degree-less-than-272 Galois bound.
- Odlyzko's unconditional discriminant Table 2, degree 88, gives the
  all-signature lower bound 16.032 used in the Perron proofs.
- Hajir (2005) records Schur's Laguerre discriminant formula; Koekoek–Swarttouw
  gives the continuous big q-Hermite recurrence; Haglund–Visontai (2012),
  Section 3.2, gives the higher-order Eulerian family.
- Kilford–McMurdy (2012), printed page 115, equations (3)–(4), supplies
  the classical degree-eight modular parameter map and its square identity.
- Kummer theory, Lüroth's theorem, Riemann–Hurwitz and the conductor character
  of a quadratic field are applied with their hypotheses checked in the proofs.

The combination of these inputs with the explicitly proved local, norm,
branch-support and radical-independence arguments is the contribution of
these notes. No claim of historical priority or external peer review is made.

## Scope discipline and remaining questions

Each displayed theorem gives a complete group throughout its stated scope.
The broad Perron family, all remaining coefficient-sixteen degrees, general
rational order maps beyond the genus-zero and perfect-monodromy scopes, fixed numerical Eulerian
orders, higher nonexceptional big q-Hermite seeds, and arbitrary graph
potentials are not declared solved by these results. Generic function-field
groups do not assert the same group at every rational specialization.

The earlier Yamamura, Schur, Mignotte and higher-derivative records retain
their existing unresolved scopes. The methods here do not remove a missing
arithmetic input by assuming it.

## Verification

Every chapter received a separate mathematical review. Exact scripts check
the local coefficient identities, finite group actions, recurrence identities,
Sturm counts, discriminant identities and explicit small examples. These
bounded diagnostics support the written proofs and are labelled accordingly.

Reproduce them with
`python -B scripts/galois_continuation_20261213/run_checks.py` after installing
the pinned requirements. The public site build validates formula rendering,
proof links, family ownership, the preservation of existing records and the
new catalogue declarations. The corresponding continuous-integration job is
a prerequisite for publication.

**Acknowledgement.** Khai-Hoan Nguyen-Dang acknowledges support from the
Morningside Center of Mathematics, Chinese Academy of Sciences.
