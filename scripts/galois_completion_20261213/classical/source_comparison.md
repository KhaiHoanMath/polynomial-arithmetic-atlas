# Perron coefficient valuation three: source and scope comparison

Prepared 13 December 2026. This record distinguishes existing ingredients
from the scoped deduction in perron_common_eight.md. It does not assert
historical priority.

## Exact theorem added

For every integer n >= 2 and every odd integer a with gcd(n,a)=1,
the polynomial X^n+8aX+1 is irreducible over Q with Galois group S_n.
The normalized reciprocal X^n+8aX^(n-1)+1 has the same splitting field
and action. There are no exceptions, degree cutoffs, coefficient-height
cutoffs, or computational assumptions.

The substantial additional case is gcd(n,8a)=8. The smaller degree
valuations are proved directly in Section 5, so the all-degree statement
uses no finite bridge. The constant-minus-one family in exactly this
scope is already covered by the retained common-divisor results.

## Exact earlier Atlas scope

| Earlier file | Stated result | Relation to this theorem |
|---|---|---|
| content/named-updates/2026-12-08-seventh/sparse-perron-four.html | Common divisor four: all minus signs, plus signs when v2(c)=2, and further plus-sign inert-prime criteria | Does not supply the common-eight plus-sign range; the present small-degree proof also covers v2(n)=2, v2(c)=3 directly |
| content/named-updates/2026-12-08-seventh/sparse-perron-eight-sixteen.html | Common divisors eight and sixteen for constant minus one | Its distance partitions and local ramification method motivate the present calculation; no plus-sign theorem is stated there |
| content/named-updates/2026-12-12-galois-ii/perron-mignotte-specializations.html, Proposition 5 | A real quadratic root subfield is excluded for relevant even-degree Perron trinomials when 16 does not divide c | The new note reproduces the required elementary norm obstruction; it does not claim this obstruction as a new result |
| content/named-updates/2026-12-13-galois-iii/perron-coefficient-eight.html | Coefficients c=±8, both constant signs, every degree | The present theorem allows every odd c/8 coprime to the degree, so it is not a repetition of the fixed-coefficient completion |
| content/named-updates/2026-12-08/sparse-perron-higher-valuations.html | Complete common-prime-two range, with arbitrary coefficient valuation | Supplies part of the retained minus-sign consequence; the new plus-sign small cases are independently proved |

The unrestricted dominant-coefficient Perron row remains Partial.
In particular this note does not settle gcd(n,c)=8 with
v2(n)=3<v2(c), nor cases with a common odd prime factor.

## Primary sources inspected

| Source | Exact input | Inspection |
|---|---|---|
| H. Osada, The Galois groups of the polynomials x^n+ax^s+b, II, Tohoku Math. J. 39 (1987), 437–445 | Lemmas 6–7 and the proof of Theorem 1: the transposition subgroup and equally sized root orbits | Publisher PDF directly inspected at p. 440; https://www.jstage.jst.go.jp/article/tmj1949/39/3/39_3_437/_pdf/-char/en |
| D. Harbater, Galois groups with prescribed ramification, Contemporary Mathematics 174 (1994), 35–60 | Theorem 2.25: degree 272 is the smallest order of a non-2-group occurring as a Galois group over Q unramified outside two | The author's indexed preprint, page 23, theorem and surrounding proof; https://www2.math.upenn.edu/~harbater/amsppre.pdf#page=23 |
| J. W. Jones, Number fields unramified away from 2, Journal of Number Theory 130 (2010), 1282–1291 | Proposition 1.2 on composita; Section 2 preliminary fact (3); unconditional Table 1 bounds 16.032 at degree 88, 18.788 at 240, and 19.742 at 400 | Author PDF directly inspected, especially printed pages 3 and 6; https://hobbes.la.asu.edu/papers/awayfrom2.pdf |
| J.-P. Serre, Local Fields, GTM 67 (1979), Chapters III and IV | Standard different and ramification formalism, with explicit formulas derived in this proof | Publisher bibliographic record and chapter headings verified; this is a standard background reference, not a claim to have independently audited every theorem in the book; https://doi.org/10.1007/978-1-4757-5673-9 |

Jones attributes the numerical table to Odlyzko's unconditional bounds.
The note retains that indirect provenance and uses precisely the values
printed in Jones, rather than assigning unchecked locators to Odlyzko.

## Deductions supplied in the new proof

The proof derives the plus-sign Eisenstein residue clusters in every
dyadic degree, every root-difference polygon, the invariant distance
blocks and associated intermediate fields, their relative differents,
the tame normal-closure degree q−1 when e>3, and its unique wild break.
The conjugate-compositum construction explicitly precedes each
Herbrand base descent, so no unjustified normality of the quartic
intermediate field is assumed.

A short root-discriminant lemma combines the explicit local bounds with
Harbater's theorem and Jones's table. The transposition quotient is then
a 2-group. The previously known quadratic norm obstruction is supplied
with its complete modulo-four and modulo-sixteen proof.

The resulting all-degree theorem is a completion of this precise
subfamily. It is not a general algorithmic restatement of the problem.

## Independent verification

A separate mathematical audit checked the complete main proof, including
the tame closure, the odd-uniformizer difference computation and the
Herbrand descent. The standalone standard-library verifier checks:

- 8,128 exact binomial valuations;
- 96 exact root-difference polygons, including the small dyadic cases;
- 392 translated Eisenstein-cluster diagnostics;
- 64 different towers and 16 displayed Herbrand identities;
- the three strict global rational-power inequalities;
- the final modulo-sixteen obstruction;
- six independent finite symmetric-group certificates, with every one
  of their 36 modular factors checked by the Rabin irreducibility test
  and exact multiplication.

The six examples are (n,c)=(8,24),(16,24),(24,40),(40,24),(56,24),(64,40).
Their witness factorizations are stored with coefficients in increasing
order in perron_common_eight_examples.json.

Run from the repository root:

    python scripts/galois_completion_20261213/classical/verify_perron_common_eight.py

The finite diagnostics supplement the unbounded written proof.

