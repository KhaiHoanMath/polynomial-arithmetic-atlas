# Necklace polynomials at every index 2pq

Complete rational factorization for distinct odd primes p > q ≥ 5, every positive power substitution, and every index with radical 2pq.

## Files

- `necklace-completion.md`: complete assembled mathematical manuscript.
- `necklace-completion.tex`: complete LaTeX edition, generated from the same source.
- The nine section files listed in `scripts/necklace_completion_20261214/render_sources.py`: editable mathematical sources. The generated Markdown, LaTeX and public HTML retain their complete content and every mathematical expression in order.
- `pdf-header.tex`: typography only; it chooses the supported equivalent set-difference glyph and a line-breaking tolerance.
- `remaining-partial-scopes.json` and `.csv`: the exact 54 catalogue IDs that remain Partial after this one whole-scope completion. Question summaries are explicitly carried forward from the earlier scope audit.

The 53-pair certificate appendix is included in the manuscript. Complete exact proof inputs and checkers are in `scripts/necklace_completion_20261214/`; its README distinguishes the finite proof obligations from the written infinite-range arguments.

## Rebuild

From the repository root, with the pinned Pandoc 3.1.11.1 installed:

```sh
python -B scripts/necklace_completion_20261214/render_sources.py
python -B scripts/necklace_completion_20261214/render_sources.py --check
tectonic literature/manuscripts/2026-12-14-necklace-completion/necklace-completion.tex
```

The renderer checks exact ordered mathematical-expression equality in both the web and LaTeX editions, and records hashes in the edition's `source-map.json`. The PDF was compiled and visually reviewed; the repository keeps its reproducible source.

## Scope

The theorem completes the original catalogue record `necklace-at-twice-a-product-of-two-odd-primes`. Its Galois-group column remains Partial. Arbitrary squarefree necklace indices are outside the theorem. The proof is computer-assisted and is not a Lean formalization or an external human peer review.
