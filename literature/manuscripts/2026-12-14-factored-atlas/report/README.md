# Joint Galois groups of factored Atlas families

Research date: 14 December 2026. Reference repository commit:
`684a27f6a021f1de66c8d5445e5537216de23592`.

The dossier gives complete proofs for eight explicitly stated infinite
scopes in five named families. These map to six of the sixteen catalogue
records combining proved factorization with “Not determined.” The sixteen
broader records are not declared fully solved. The JSON/CSV manifest
preserves this distinction and the original catalogue wording.

Every theorem states its coefficient field. Parameters are transcendental
unless explicitly specialized. Function-field groups do not assert that
every numerical specialization has the same group. Fixed and repeated
factors, exact constants, and field intersections are included as stated.

The proofs establish all unbounded ranges. Exact computations check
identities, branch loci, root actions and constant degrees. They are not
substitutes for proof; no proof-assistant verification is claimed.
Independent mathematical audit notes are included. Classical ingredients
and earlier Atlas results are credited. No historical-priority claim is made.

## Rebuilding

Use Python 3 with sympy, python-flint, PyMuPDF and pypdf, and tectonic on
PATH. Its TeX dependencies may need a first-run download. From the
extracted factor_research directory run:

```bash
python report/make_scope_manifest.py
python report/build_dossier.py --compile --output ./Factored_Atlas_Galois_groups_2026-12-14.pdf
```

Each article also compiles directly in its own directory. All local
Meixner appendices are included. The build script creates a page index,
bookmarks, continuous page numbers and validated internal PDF links.
Verifier files are named verify_*.py or audit_*.py; run each from its own
directory after reading its header. Source-comparison audit scripts may
refer to the separately cloned Atlas snapshot. Stored JSON certificates
and the SHA-256 manifest identify the reviewed files. Large generated
catalogue HTML and external papers are excluded from this archive.

Support of the Morningside Center of Mathematics, Chinese Academy of
Sciences, is gratefully acknowledged.
