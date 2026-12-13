# Perron results: source comparison and exact provenance

Research date: 13 December 2026. Comparison baseline:
`52a7071a37aeccc09d53c02aeffe228019e24516`.

## What is completed

The two new records are deliberately separate scopes.

1. **Cyclotomic dyadic range.** For nonzero `c` divisible by 16,
   `a=c/2^v2(c)`, `gcd(n,a)=1`, `v2(n)≤4`, and `v2(n)<v2(c)`,
   the group is `S_n` when `|c|≤192`, or when
   `n≥2(|c|+1) ceil(log2(|c|+1))+1`. In particular, coefficients
   `±32, ±64, ±128` are fully settled for `32∤n`.
2. **Common-sixteen degrees with large odd prime factors.** For
   `n=16m`, `gcd(m,83!)=1`, `c=16a`, `a` odd, `gcd(n,a)=1`,
   and the same coefficient-height alternatives, the group is `S_n`.
   In particular, coefficient `±16` is settled for every such `m`.

Both conclusions apply to the reciprocal polynomial as well. Each
record is proved for every parameter in its statement; neither record
uses a finite search to stand in for an infinite-family proof.

## Existing Atlas records retained

The broad Perron record remains partial. The existing complete records
below are preserved and are not relabeled as discoveries of this round.

| Existing record | Existing conclusion | Relationship to this work |
| --- | --- | --- |
| [Coefficient valuation three](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/perron-coefficient-valuation-three.html) | `c=8a`, `a` odd, `gcd(n,a)=1`: all degrees | New catalogue scopes require `16|c`, so this is not duplicated. |
| [Coefficient sixteen dyadic ranges](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/perron-coefficient-sixteen-dyadic-ranges.html) | `c=±16`, `v2(n)≠4` | The first new theorem overlaps a small part of this known result but is broader in coefficient. The second new theorem adds an infinite part of the omitted `v2(n)=4` class. |
| [Common prime powers](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/perron-common-prime-powers.html) | Previously stated common-prime scopes | The exact new degree and coefficient hypotheses are separately recorded; no blanket completion of all common prime powers is claimed. |

## Primary literature and use in the proofs

- [Osada, *The Galois groups of the polynomials x^n+ax^s+b, II*](https://www.jstage.jst.go.jp/article/tmj1949/39/3/39_3_437/_pdf/-char/en):
  the transposition subgroup and root-block method. The local odd-prime
  argument and group-theoretic reduction are reproduced in the proofs.
- [Harbater, *Galois groups with prescribed ramification*](https://www2.math.upenn.edu/~harbater/amsppre.pdf),
  Theorem 2.25: a Galois extension unramified outside two with degree
  below 272 has a 2-group as Galois group. This is used only by the
  cyclotomic theorem.
- [Jones, *Number fields unramified away from 2*](https://hobbes.la.asu.edu/papers/awayfrom2.pdf),
  Section 2 preliminary facts (2) and (3): the degree-at-most-eight
  normal-closure result and Harbater cutoff. Fact (2) is used in the
  common-sixteen theorem. Table 1 records the degree-88 bound.
- [Odlyzko, unconditional Table 2](https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.table2),
  row 88: every field of degree at least 88 has root discriminant
  greater than 16.032. The [table description](https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.tables.txt),
  items (i) and (ii), confirms that the bound is unconditional and
  applies to all signatures and every degree at least 88.
- [Garmi, *Galois groups of trinomials with small coefficients*](https://arxiv.org/pdf/2610.22764),
  Theorem 1.2 and Section 4: related recent use of subfield discriminants
  and embedding obstructions. This paper is not needed as an input to
  the new theorems and does not state the coefficient-32, 64 or 128
  conclusions proved here.

## Deductions supplied in this round

The following arguments are proved in full, rather than asserted as
black-box new general theories:

- A root-ball Hensel construction showing that, when `v2(c)>v2(n)`,
  dyadic splitting becomes cyclotomic after unramified base change.
- A positive quadratic-unit obstruction. A hypothetical factorization
  over `Q(√2)` forces its constant unit to be a positive power of
  `17+12√2`, not merely of `3+2√2`; the coefficient congruence and
  real-root parity are both needed.
- A closed coefficient-height inequality obtained from the integer
  gap `λ²+λ⁻²≡2 mod 4` and Bernoulli's inequality.
- In the common-sixteen case, the exact dyadic field-discriminant
  exponent `4n+1` and a resulting obstruction to every proper subfield
  of odd index. The obstruction is combined with the small degree
  classification only in the explicitly stated large-prime range.

These are research deductions in this session. No historical priority
claim is made. Existing theorem names and published inputs retain their
original attribution.

## Verification and limitations

The cyclotomic proof has passed independent complete mathematical
audits. Its exact verifier checks integer valuations, polynomial
congruences, Pell-unit parity, threshold inequalities and modular
Frobenius examples. These calculations are diagnostics, not proof
inputs for omitted finite cases. The common-sixteen proof has passed
two independent complete mathematical audits; its own diagnostic
record checks 2048 exact discriminants, 65600 shifted coefficients,
64 local discriminant sums, 328 odd-index obstructions, and seven
large-prime degree examples. No substantive gap was found in either
proof.

The unrestricted coefficient-sixteen class remains unclaimed when
`n=16m` and `m` has a prime divisor at most 83, apart from any
independently known individual degrees. Nothing here implies a
classification of all number fields unramified outside two with root
discriminant at most 16. The distinction between the root field and
its Galois closure is maintained throughout.
