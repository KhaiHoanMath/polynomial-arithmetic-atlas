# Named polynomial families: proofs and certificates

**Khai-Hoan Nguyen-Dang**

Public edition of the Polynomial Arithmetic Atlas. The original exposition, arguments and certificates are authored by Khai-Hoan Nguyen-Dang; source theorems retain their original attribution.

6 December 2026

This archive accompanies the searchable index and the two print volumes. The catalogue contains 479 scoped entries. Each specifies its base field, polynomial or residual, and action on roots. The list in `catalogue/families.csv` opens in a spreadsheet. `catalogue/families.json` preserves LaTeX, complete source records and article links. The 617 distinct links cited in the entries and proof chapters are in `catalogue/sources.json`. Metadata retrieved from public DOI registries accompany the corresponding older records. This revision adds primary-source checks with precise theorem locators; it does not claim a fresh registry or endpoint audit of every source. The dated endpoint check is in `catalogue/source-retrieval.json`. An access refusal or temporary HTTP error records the direct server response at the time of checking. DOI links were reconciled with their registries. Publication metadata establish a source's identity and publication type. The mathematical hypotheses and proof scope are given in each entry.

The `proofs` directory contains the 47 chapters in print order and the descriptions of the ten supplied manuscripts. Assertions attributable to unpublished manuscripts retain that provenance. Exact computations establish the parameter ranges given in the corresponding chapters. The contribution register in `catalogue/contributions.json` distinguishes original contributions, proposed results, independent proofs, corollaries and finite certificates. Priority limits and earlier sources are stated there and in the notes. `catalogue/family-sources.csv` preserves each family's own reference labels and locators, including cases where several entries cite different theorems in the same paper. To locate a finite computation, `catalogue/certificate-tables.csv` lists the table paths, column names and record counts. The scope of each calculation is stated in its proof chapter.

## Current revision

Start with `proofs/publication-review.md` and `proofs/contributions.md` for the public edition. `REVIEW-2026-12-06.md` is the historical log of the earlier private review; its access and publication statements describe that earlier edition. The reports and portable checkers added in this pass are in `review/2026-12-06-publication`. The per-entry review coverage distinguishes newly audited work from records carried forward.

## Reproducing the computations

Python 3.11 and python-flint 0.9.0 suffice for the main finite-field routines. Some of the independent checks use SymPy, a C++ compiler or PARI/GP. Each subdirectory of `kits` has its own commands, dependencies and expected bounds. Run Python with assertions enabled. Use a fresh working copy when generating tables. The `verify` commands can be run on the included certificates.

From the `root` directory:

```sh
python -m pip install python-flint==0.9.0
python check_hermite.py
python check_taylor.py 1000000
python taylor_small.py
c++ -O2 -std=c++17 verify_taylor.cpp -o verify_taylor
./verify_taylor 1000000
python replay_bernoulli.py
python zernike_check.py verify zernike.csv
python zernike_exceptions.py
```

The Taylor sieve's digest and exceptions are in `taylor-million.txt`. Its independent compiled verifier uses modular polynomial arithmetic. The extra primes for small degrees are in `taylor-small.csv`. The Bernoulli, Nörlund and Eulerian certificate replay reconstructs their coefficients by alternative recurrences and checks the modular factorizations at the stored primes.

The final Zernike lookup table `root/zernike-case-groups.csv` gives the Galois group and rational factor degrees for every one of the 1,812 parameters. Its reconstruction is `root/zernike_group_table.py`. In that directory, `zernike.csv` records the initial full-signed-group test and folded factor degrees. Rows marked `undetermined` there mean that this particular test did not find a full-group witness. The explicit quadratic classification and `zernike_exceptions.py` determine all the remaining groups, including the ten Legendre specializations. The independent PARI and orbit computations are in `kits/pencils_discriminants`.

## Verification directories

| Directory | Main subject |
|:--|:--|
| `classfield_modular` | Finite fields, modular equations, trinomial reductions and number-field calculations |
| `classical_expand` | Mirimanoff and Nanninga polynomials, Ramanujan polynomials, Jones polynomials and classical families |
| `euler_stern` | Euler, Stern, Touchard and Rudin–Shapiro, weighted graphs and random-polynomial hypotheses |
| `necklace_fekete` | Principal Fekete conductors, necklace residuals, local and global group certificates |
| `pencils_discriminants` | Pencils, discriminants, graph and matrix families, independent Zernike checks |
| `special_conjectures` | Meixner, Gegenbauer, Gutkin, Painlevé families and exact exceptional groups |

## Revised family chapters and certificates

The numbered chapters in `proofs` give the results of this edition. Notes in the earlier `kits` directories describe the bounds proved by those particular certificate files. Updated bounds and their additional certificates appear in `review`. The additional calculations are in the following directories. Run each command in the indicated directory. For regenerated files, use a working copy of the archive.

| Directory | What to run |
|:--|:--|
| `review/core` | For Brioschi’s quintic run `python verify_brioschi.py check` and `python verify_brioschi_heights.py`. `verify_fano.py` checks the Fano-plane example. `verify_periods.py`, `verify_weight_packets.py` and `verify_kloosterman.py quick` check character sums. `verify_codes.py` and `verify_reed_muller.py` check the code weight enumerators. Run each with Python. |
| `review/watch` | The local README gives the independent logarithmic-polynomial sieves and the cofactor checks. |
| `review/arithmetic` | `python verify_lanneau_thiffeault.py` replays the reciprocal-polynomial certificates. The four PARI/GP scripts check the quadrinomials, quintics, unit groups and small splitting fields. |
| `review/geometry` | `python verify.py`, `python verify_classical.py` and `python verify_riley.py` reproduce the tangent-sphere, classical-curve and knot tables. |
| `review/combinatorial` | The local README gives the reciprocal, Stirling-permutation and factorial verification commands. |
| `review/orthogonal` | The local README gives the exact replays for Lommel, Bateman, Boros–Moll, Cesàro and related families. |
| `review/moduli` | Follow `verification.md` for the elliptic, multiplier, Bluher and Hesse checks. |
| `review/guide` | The local README and scripts cover Euler–Frobenius, Gauss–Radau and Heun polynomials. |
| `review/source-checks` | `python sextic_replay.py` replays the bounded Pell calculations. `low_degree_thue.py` and `sextic_thue.py` also use PARI/GP. `python fekete_replay.py` replays the published-range witnesses. The trace and sign scripts with the Fekete tables cover the extended range in the proof. |

The supplementary notes in `review/source-checks` are `fekete-supplement.md` for further prime conductors, `ore-inertia.md` for linearized pencils in every rank with a nonzero first Frobenius coefficient, and `riley-discriminants.md` for the discriminant and field arithmetic of the twist-knot polynomials. `registry-notes.md` explains the additional identifiers recovered for sources cited by author-page, journal-page, or repository links.

`SHA256SUMS` verifies every other file in this archive. From its top directory run `sha256sum -c SHA256SUMS`.

## Rebuilding the reader editions

The HTML and PDFs can be regenerated from the chapter manuscripts, family records and edition templates. The public build uses Pandoc, a local XeLaTeX engine (TeX Live 2026), and KaTeX 0.19.1. From the archive root, install the HTML typesetter with `npm install --prefix edition --ignore-scripts`, then run `python edition/rebuild.py html`. For the PDFs, install Pandoc and a local XeLaTeX distribution and run `python edition/rebuild.py pdf`. Both commands write to `rebuilt`. The catalogue’s companion-page references are recalculated from the freshly compiled proof volume.

The optional index interaction check uses Node 24 and the pinned jsdom development dependency. After rebuilding, run `node edition/check_index.mjs rebuilt/named-polynomial-index.html`. It checks independent filters, aliases, saved queries, history navigation, deferred proof expansion, and every internal anchor.
