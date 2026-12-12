# Revised family group proofs

These 37 reviewed Markdown chapters are the editable sources for 33 separate polynomial-family proofs and four shared-method proofs. The [mathematical review](../../reviews/2026-12-12-family-groups.md) records the source correspondence, accepted scopes, corrections and computational dependencies.

`source-manifest.json` binds each Markdown chapter to its committed HTML input in `content/named-updates/2026-12-12-family-groups/`. The independent verifier compares all ordered mathematical expressions and checks file hashes, equation references and anchors:

```bash
python scripts/check-family-group-fidelity.py
python scripts/check-family-group-fidelity.py --self-test
```

After editing the Markdown, regenerate the HTML and its hashes from the repository root with Pandoc installed:

```bash
python scripts/render-family-groups.py
python scripts/check-family-group-fidelity.py
```

The build and release do not need Pandoc; they use the committed HTML and independently verify its agreement with the reviewed source. Mathematical changes require a review of the argument and its exact scope, not merely regeneration of hashes.

The finite certificate runners and their provenance are documented in [scripts/family_groups](../../../scripts/family_groups/README.md). Source files and certificates are repository build inputs. Only rendered proof pages enter the published website.
