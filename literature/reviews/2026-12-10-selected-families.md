# Selected polynomial families: revision and verification

10 December 2026 · Khai-Hoan Nguyen-Dang

## Source and scope

The supplied manuscript was compared byte-for-byte with the source in its
companion verification archive. The archive manifest matched every member.
The archive SHA-256 is
`2b740aaa40f041ddb00f06e3db51c0bbaeb6ebe8716c81216dc7dcaa4a974572`.
The accompanying pasted summary was treated as a description of the previous
work, not as a substitute for checking the proofs or running the programs.

Three separate mathematical reviews covered Sections 1–5, 6–11, and 12–15.
They examined the uniform arguments, checked the principal cited inputs, and
reran all required finite calculations. Additional exact symbolic calculations
checked the Boros–Moll identities and the Bateman contiguity and discriminant
formulas. No blocking mathematical defect was identified in those reviews.
This is a mathematical and computational review, not a theorem-prover
formalization of the complete arguments.

## Mathematical revisions

The main theorem statements keep their original parameter ranges and
exceptions. The principal proof revision is in Sections 14 and 15.
After the logarithmic bounds reduce the prime exponent to `p < 30000` or
`p < 65000`, respectively, the pure-power cases are written as
`X^p - 1 = B Z^p`.

- Perron: `B = (p-1)^(p-1)/4`.
- Mignotte: `B = 2(p-2)^(p-2)`.

Every prime divisor of either coefficient is smaller than `p`. Thus
`gcd(p, phi(rad(B))) = 1`. For `|Z| > 1`,
[Bartolomé–Mihăilescu, Theorem 1.2(A)](https://arxiv.org/pdf/1412.5798)
excludes these prime exponents; its exceptional exponent is three, while
the applications have `p >= 5`. Both signs are accounted for by replacing
`(X,Z)` with `(-X,-Z)` when needed. The published finite class-group
verification incorporated in that theorem is cited explicitly. It is not
recomputed by the repository programs, and no conjecture about all class
numbers is assumed.

The `|Z| = 1` cases have separate modular certificates. The added
`check_mignotte_pure_powers.py` checks both signs at all 6,491 relevant
prime exponents: 12,982 cases. The denominator cases remain checked by
`check_mignotte.py`; the revised text names that file explicitly.

Section 11 now uses a distinct symbol for the Legendre polynomial, avoiding
a collision with the transformed Bateman polynomial introduced in Section 10.
Three unused bibliography items were removed after shortening the pure-power
arguments. The revised manuscript has 48 bibliography entries.

## Catalogue decisions

| Family | Scope represented in the catalogue |
|---|---|
| Gutkin residuals | Every index `n >= 4`; irreducibility, coprimality at distinct indices, trace groups, and exact signed groups. The exceptional action at `n = 10` is retained. |
| Gegenbauer parameter two | Every residual `C_j^(2)(X)/X^(j mod 2)`, `j >= 2`; a separate complete record. Arbitrary positive integral parameter remains partial. |
| Boros–Moll | Every positive degree, irreducible with group `S_n`. |
| Gould–Hopper | Every residual irreducible over `Q(y)`. A separate complete group record has `m >= 65` and `2 <= d <= 3000`. The all-order eventual theorem has no numerical cutoff. The geometric group is diagonal `C_d`; the arithmetic and geometric statements are not conflated. |
| Middle derivatives | All orders `1 <= k <= d` for `S_(d+k)^(k)`. The combined binomial range uses Laishram–Yadav with its exact hypotheses. The unrestricted two-parameter record remains partial. |
| Second derivatives | Every `n >= 4`; `D_8` at `n = 7`, and explicit alternating/symmetric tests elsewhere. |
| Terminating Bateman | A separate complete record for `n = 2^e+j`, `e >= 1`, `j = 0,1,2`. Earlier cofactor and prime-offset families remain available; the unrestricted sequence remains partial. |
| Windmill | Every odd prime clique size and every degree `n >= 2`. Odd degrees always have `S_n`; one square test gives exactly the even-degree alternating cases. |
| Perron | Every prime degree and every integral dominant coefficient `|A| >= 3`; a separate complete record. General composite degrees remain partial. |
| Mignotte | Every odd prime degree and every integral parameter, with the pure-binomial case explicit; a separate complete record. General composite degrees remain partial. |

Six new scoped records are added. The Gutkin and Boros–Moll records move to
the whole-family results list. The complete subfamilies and the broader
partial records remain visibly separate.

## Exact verification

The full driver was rerun from the repository copy after adding the Mignotte
pure-power checker:

```sh
python -B scripts/selected_families/src/verify.py
```

All **19 Python programs and 4 C++ programs** passed. The driver also completed
all four C++ compilations and reproduced the middle-derivative certificate
file byte-for-byte. Representative finite coverage includes:

- 997 Gutkin trace indices and the exceptional signed action;
- Boros–Moll indices below `2^18` in the finite reduction;
- 1,300,005,973 primes through 30,000,001,001 in the Gould–Hopper interval check;
- 20,400,239 middle-derivative pairs, with all 420 surviving pairs closed by
  1,699 modular factor patterns;
- 1,368,123,236 windmill pairs, with no unresolved pair;
- all 12,982 added Mignotte pure-power sign cases.

The finite checks support the reductions described in the written proofs;
they do not independently establish every uniform mathematical implication.
The optional PARI comparison was not rerun and is excluded from these counts.
The [machine-readable result](../../scripts/selected_families/verification-results.json)
records source hashes, the environment, counts, and representative coverage.

Both validation and publication workflows now run the complete collection,
and Pages deployment depends on its success.

## Attribution and presentation

References that used Polynomial Arithmetic Atlas as the author now name
Khai-Hoan Nguyen-Dang. The website title and venue remain Polynomial
Arithmetic Atlas. The requested descriptors were removed from the authored
and checked notes; bibliographic categories such as research manuscript and
preprint remain accurate. Third-party source attribution is preserved.

Fifteen proof chapters and an overview are generated from the revised
manuscript, retaining its theorem numbers, equation numbers, cross-references,
and 48 bibliography entries. The HTML conversion now separates individually
numbered rows in multi-line displays, so equations (5.2), (5.5), and (10.5)
remain visible at their linked targets. Standalone chapters receive the
notation needed to read them directly. Older mixed chapters receive targeted
continuation notices, without replacing unrelated results.

The revised edition contains **511 scoped catalogue entries, 146 proof
chapters, 474 bibliography records, and 252 HTML pages**. Website publication
continues to contain rendered pages and display assets. Verification source
and authored build inputs remain in the repository.
