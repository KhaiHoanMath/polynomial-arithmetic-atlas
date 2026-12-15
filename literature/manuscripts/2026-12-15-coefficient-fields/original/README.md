# Whole-family factorization research — 15 December 2026

## Complete results

The companion 26-page manuscript proves complete factorization of every Rudin–Shapiro polynomial P_k(X^r), Q_k(X^r), for all k>=0 and r>=1, over Q and over Q^tr, the field of all totally real algebraic numbers. The 8-page arithmetic supplement gives all primes above 2, the exact 2-primary generated-order index, signatures, and stated ideal identities for every residual root field after every input power.

The 12-page coefficient-field supplement proves:

1. Complete factorization over Q(i), for every k and r. The unique extra residual splitting is k=3, into the two explicitly displayed irreducible cubic factors; their every positive input power stays irreducible. All forced cyclotomic factors are split explicitly over Q(i).
2. The complete normalized Gaussian autocorrelation-mate list: one at k=0,1; four at k=3; two at every other k>=2. Substitution gives every mate at every input power.
3. Every nonreciprocal rational irreducible factor of every Newman polynomial is irreducible over every totally real number field after every positive input power. There is no Newman length restriction.
4. Integral Hermitian autocorrelation descent and both factor-preservation statements over every CM field with a conjugation-stable prime, for a p-power root-of-unity alphabet and length p^k.

These results are written proofs. The exact scripts check their finite algebraic inputs. They are not described as Lean formalizations or external human peer reviews, and no historical-priority claim is made.

## Main proofs and repository state

Published all-input-power revision:
https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/commit/0cdd7c9bf9493394b7c30534754d2999621cec9d

Prepared, fully checked totally real revision:
https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/commit/5a175fad1a90bed543326853910775ec32bd82d3

At packaging, the first revision was the public main head. Automatic approval review blocked moving main to the prepared totally real revision, requiring direct user confirmation despite recovered standing authorization. No alternate publication route was used. The Gaussian, Newman and general CM extensions are delivered in this source bundle and the separate 12-page supplement.

Editable main manuscript and arithmetic supplement are maintained in the repository under literature/manuscripts/2026-12-14-rudin-shapiro-completion. They are not duplicated here. The source-faithful render preserves 1012 mathematical expressions in the prepared main proof; the standalone extension conversion preserves 475.

## Contents and replay

- extensions/: complete combined Markdown and standalone LaTeX for the 12-page supplement.
- gaussian/: complete proof, exact standard-library checker, and its expected JSON result.
- methods/: complete Newman and CM-field arguments.
- audits/: independent proof audits and the primary-source literature comparison.
- remaining/: all 53 original Partial records, with their full parameter scope and exact unresolved boundary.
- external-zero-free/: the independent semantic audit, exact source/toolchain pins, incomplete execution status, and resume wrapper for a separate external formalization.

Run the Gaussian exact checker with ordinary Python 3:

    python gaussian/replay_gaussian_classification.py

It explicitly rejects Python optimization mode, which would disable assertions. It uses integer-pair Gaussian arithmetic and arithmetic modulo seven, with no computer algebra package. The period-48 certificate covers the entire remaining infinite sequence of indices; the proof also gives a symbolic matrix formula independent of that certificate.

The extension LaTeX can be compiled with Tectonic or a suitable XeLaTeX installation. The generated source is standalone; no unpublished source file is required.

## What remains unresolved

The Rudin–Shapiro original catalogue row had already been completed in the preceding round. This continuation substantially extends that theorem; it does not re-count it as a new original-row completion. All 53 original Partial records remain Partial. No Galois-group column is promoted by these factorization proofs.

The separate Dedekind-zeta formalization has a theorem whose exact semantic statement supplies the zero-free input used by five of these records. Two independent definition-and-quantifier audits found the match exact. The local compiler, pinned dependencies, and Mathlib cache were checked, but the large independent project build did not reach the target/comparator/transitive-kernel gates. Source scans and successful upstream CI are not substituted for local proof replay. The five probability statements therefore retain their explicit external-input boundary in this deliverable.

The partial investigations on Bateman, Fourier Bateman, Sylvester, Stern, Eulerian, reciprocal Newman and Lanneau–Thiffeault families are described in the 53-row audit. Their finite probes and restricted criteria are not presented as whole-family proofs.

## Attribution and support

The methods explicitly credit Filaseta's autocorrelation method, Schinzel's earlier work over totally real and CM fields, and the classical Hasse-derivative and trace arguments. Primary references and precise scope distinctions are in audits/qtr_literature_audit.md. No copyrighted third-party paper scans are included.

Prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences. Research and verification were assisted by AI. All finite checks and written arguments remain available for mathematical scrutiny.
