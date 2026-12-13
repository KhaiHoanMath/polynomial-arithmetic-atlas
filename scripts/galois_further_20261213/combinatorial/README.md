# Cubic quadratic-seed Stern completion

The complete theorem is in `stern_cubic_all_powers.md`. It determines
the arithmetic group of every

\[
pX^{3u}+(2p-c)X^{2u}+(p+2-c)X^u+1,
\qquad p\ge3\text{ prime},\quad1\le c\le p-2,\quad u\ge1.
\]

It covers the entire cubic slice of the existing quadratic-seed
Stern family, including cyclic seeds. Higher-degree slices are not
declared completed.

## Proof and provenance

The proof is self-contained apart from explicitly identified standard
Kummer and cyclotomic-conductor facts. Its contributions within the
Atlas are the exhaustive square-class exception
\(p=t^2+1,c=(t-1)^2\), the shifted-root Smith matrix quotient, and the
complete three-case arithmetic root action. The cyclic conductor is
computed by an exact Eisenstein cube reduction retaining the unit,
and the cubic character by finite Frobenius residue calculations.

Classical antecedents remain attributed: Cardano's resolvent,
Kummer theory, Kronecker–Weber, cubic conductor theory and quadratic
characters. The existing full-family strong irreducibility theorem
is reused and reproved in the cubic slice. No historical-priority
assertion is made. Full primary-source links and the exact division
between established inputs and deductions appear in Section 7.

## Reproduce exact diagnostics

Run, from this directory:

```sh
python verify_stern_cubic.py
python build_assets.py
```

The verifier requires Python and SymPy; presentation generation uses
Pandoc. The JSON log records finite exact diagnostics, not a finite
computational substitute for the uniform proof. It checks algebraic
identities, all small cyclic conductor computations including
nontrivial indices, oriented residue characters against finite-field
factorization, the exceptional Smith image, and seven independent
sextic Galois computations. All arithmetic is exact.

The generated manifest contains a new fully proved cubic row and a
separate partial-status update for the encompassing family.

