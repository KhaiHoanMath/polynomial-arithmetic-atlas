# Branch-intersection family completions

The five Markdown notes contain the complete proofs. Their exact scopes are:

- A shared geometric and arithmetic preservation lemma for branch sets
  meeting in at most one point; no separate polynomial catalogue row.
- Wall base \(Q>1\), all real spectral shifts \(B\le0\), every
  spectral power, and covers with nonpositive finite branch values.
- Ordinary q-Charlier base \(0<q<1\), all real shifts \(B\le0\),
  every spectral power, and covers with nonnegative finite branch values.
- Charlier at every \(B\le0\), all spectral powers, and positive
  finite branch values (nonnegative is enough for \(B<0\)).
- Laguerre at every \(B\le0\), all spectral powers, and nonnegative
  finite branch values.

Both basic hypergeometric families additionally allow arbitrary complex
scalings of pure parameter powers. Charlier and Laguerre retain their
explicit even-power quadratic factorizations, including the complete
arithmetic factor criterion and quadratic constants. Every cover statement
concerns a transcendental parameter.

`verify_wall_shift_identities.py` checks finite exact rational identities
for the normalizations, recurrences, collapse factors and q-Charlier
transfer. The saved `wall_shift_checks.json` records its successful replay.
These are diagnostic checks; the all-degree interlacing, valuation and
branch arguments are proved in the notes. Run:

```sh
python verify_wall_shift_identities.py
python build_assets.py
```

The renderer uses Pandoc and only updates the five named HTML/JSON
fragments in `content/named-updates/2026-12-13-galois-further-completions`.
It does not alter central chapter lists, site build scripts or deployment.
Its sources are the complete Markdown files in this directory.

The Charlier and Laguerre summaries were independently compared with the
baseline affine-action theorem, especially its Sections 7–8. Wall and
the branch argument received independent mathematical review. Standard
definitions, orthogonality, recurrence and field-theoretic inputs retain
their primary-source attribution. No historical-priority claim is made.

