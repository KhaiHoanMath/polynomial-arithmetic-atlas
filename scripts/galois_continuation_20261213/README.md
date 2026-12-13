# Complete Galois-group continuation

Ten independently reviewed proof chapters are stored here as Markdown sources.
Their public HTML and catalogue declarations are in
`content/named-updates/2026-12-13-galois-continuation/`.

The complete proofs determine their exact stated scopes. Bounded computations
corroborate identities, group actions and examples; they are not extrapolated
to prove the infinite assertions. Arithmetic number-field results and generic
function-field results are explicitly distinguished.

Install the pinned dependencies and replay the exact diagnostics:

```sh
python -m pip install -r scripts/galois_continuation_20261213/requirements.txt
python -B scripts/galois_continuation_20261213/run_checks.py
```

The source comparisons identify the classical inputs and previous Atlas results.
The unpowered binomial-tree unit-potential theorem is a consequence of
Jones–Manes (2014); its complete input-power classification is proved separately.
No historical-priority claim is made.

The optional report builder requires Pandoc and XeLaTeX. Both the website and the
report retain complete proofs, explicit exceptional cases and exact constants.
