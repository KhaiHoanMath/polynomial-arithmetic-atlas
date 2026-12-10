# Source provenance

The two LaTeX manuscripts in this directory are unmodified copies of the files
supplied with the Carlitz complete-proofs archive on 10 December 2026.
The website presents their complete mathematical arguments in two HTML
chapters. It adds linked equation labels, source-attribution clarifications,
a redrawn valuation-line figure, and explicit scope examples.

The generic theorem, the two-layer criterion, the algebraic-integer and
perturbation conclusions, and the restricted rational-base-change proposition
were rechecked separately from the bounded exact computations. The Galois
review includes both the independent pair flips and the coherent labeling
argument for the full symmetric action on pairs.

For the illustration in the archived Galois manuscript, run
`python make_valuation_figure.py` in this directory with Matplotlib and NumPy
installed before compiling the LaTeX. The website uses embedded vector art
and needs no separate figure file.

The original manuscripts are retained for provenance. The current website
contains the final editorial clarifications; its proof status is research notes.
See `literature/reviews/2026-12-10-carlitz-and-recheck.md` and the detailed
reviews in `literature/reviews/2026-12-10-carlitz/`.

These repository files are research/build inputs. The website build excludes
them from its public reading artifact and exposes no manuscript downloads.
