# Source reports and the rendered edition

The two source files in this directory reproduce the supplied reports byte for
byte. `source-manifest.json` records their sizes and SHA-256 digests. The files
are retained for reproducible rendering; they are not copied into the published
website. The public edition consists of the linked HTML proof chapters.

- `complete_irreducibility.tex`: the orthogonal-family report.
- `complete_polynomial_families.md`: the necklace, factorial, signed-divisor and
  Newman report.

The HTML rendering corrects historical descriptions of the Atlas's status,
expands three local TeX macros, adds navigation and verification links, and
identifies the current proof and Galois scopes. Mathematical statements in the
source reports retain their original theorem and equation numbering.

The `supplements` directory contains the additional Hahn and Zernike deductions
made by combining these reports with the earlier Atlas classifications, and an
elementary coefficient-gap proof of absolute indecomposability. These
are separate from the original source files and have their own explicit proofs,
normalizations, exceptional factors and source links.

## Regenerate the proof chapters

Use a temporary directory. Copy both source files there and compile
`complete_irreducibility.tex` to obtain its `.aux` labels. For example, with
Tectonic installed:

```sh
tectonic --keep-intermediates --outdir /path/to/temporary-directory \
  /path/to/temporary-directory/complete_irreducibility.tex
python scripts/render-whole-family-manuscripts.py /path/to/temporary-directory
```

Pandoc is needed for regeneration. The renderer preserves the reviewed JSON
catalogue entries and sources while rebuilding the 35 HTML fragments and chapter
anchor manifest. It adds the four supplementary proofs from this directory.
The ordinary website build consumes the checked HTML and JSON directly and does
not require Pandoc or a TeX engine.

The exact finite proofs are reproducible independently of the rendering. See
[`scripts/whole_families/README.md`](../../../scripts/whole_families/README.md)
for the pinned runtime, original certificate provenance and commands. That
collection preserves and validates the original bytes of all verifier inputs.
