# Complete families and remaining Galois problems

Research report prepared for Khai-Hoan Nguyen-Dang, 13 December 2026.

## Main deliverables

- `atlas_complete_families_2026-12-13.pdf`: the full report, proofs, references and linked inventory of all 150 selected catalogue records.
- `atlas_complete_families_2026-12-13.tex`: a self-contained LaTeX source. It has no external bibliography or section files.
- `atlas_remaining_inventory_2026-12-13.csv`: titles, identifiers, topics, source links, both recorded statuses and full recorded scopes for all selected records.
- `atlas_audit_metadata_2026-12-13.json`: source snapshot, selection rule and counts.

The current source contains 689 records. Exactly 150 records have at least one irreducibility or Galois label among Partial, Open, Claimed and Not determined. This is a status audit, not independent certification of all prior proofs. Different records often cover overlapping scopes. The CSV preserves the source labels and does not automatically change them in response to this report.

## Completed mathematical scopes

1. **Weighted-divisor quintics.** Every signed squarefree coprime pair a,b with |a|,|b|>=2, and every u>=1: irreducibility of ab X^(5u)-b X^(2u)-a X^u+1 over Q and its exact root-permutation group, including all quadratic/cyclotomic compatibilities. This is the entire step sector (2,3), not arbitrary step tuples.
2. **Meixner.** Every positive real shape, every degree, every positive power of either free parameter coordinate: geometric and arithmetic S_n. Includes the positive-shape Meixner–Pollaczek corollary and full wreath products for the specified affine spectral shifts and all coordinate powers.
3. **Wilson.** Every fixed positive real pair a,c, free b,d, every degree and every native coordinate power: full geometric wreath product. A larger real range has S_n seed groups and full wreath groups for the specified translated powers. Rational fixed parameters have the stated exact semilinear arithmetic group and cyclotomic constants.
4. **Continuous dual Hahn.** Every rational pair on 54 specified sum lines, every degree and every specified translated power; one reducible quadratic exception is completely classified. Balanced native powers are classified on those lines, and the two additional entire balanced families a=c=1/6 and a=c=5/6 are also completed.

The report does not resolve all outstanding atlas families, arbitrary polynomial/rational compositions, or every numerical parameter specialization. Full proofs establish the exact displayed scopes. No historical-priority claim is made.

## Reproducing the checks

The verification scripts use Python, SymPy and mpmath. The recorded environment was Python 3.12.16, SymPy 1.14.0 and mpmath 1.3.0. Requirements are listed in `verification/requirements.txt`.

From this directory, run the scripts individually:

```sh
python verification/verify_weighted_divisor_quintic.py
python verification/verify_meixner_positive.py
python verification/verify_hahn_wilson.py
python verification/verify_balanced_extra.py
```

The Meixner and Wilson/Hahn scripts also write their JSON results beside the script. The other two print JSON to standard output. Recorded output files are supplied for all four.

The weighted-divisor script verifies the discriminant and the two exact completely split-prime certificates used to close the finite exceptional set of weights. The Meixner script checks 56 exact polynomial identities, 6 exact normalization identities, 6 high-precision integrals, and 5 representative double roots. The Wilson/Hahn script records 543 exact checks. The balanced addendum has 15 polynomial-identity checks and an exact cubic discriminant/modular irreducibility certificate. Finite checks verify identities and explicit finite certificates; the all-degree assertions use the written proofs.

## Building the PDF

The source uses standard LaTeX/AMS packages. For example:

```sh
tectonic atlas_complete_families_2026-12-13.tex
```

Alternatively use XeLaTeX through `latexmk -xelatex`. The delivered PDF has been compiled, checked for unresolved references and layout warnings, and visually inspected. All references are in the same source file.

`SHA256SUMS.json` records the hashes of the other files in the bundle.
