# Supplementary checks for the 9 December 2026 method review

These programs supplement the proof and predecessor comparisons in the
[review](../2026-12-09-methods.md). They do not establish historical priority.

## Corrected mixed-content support criterion

Run:

    python literature/reviews/2026-12-09-methods/check_supersymmetric_support.py

The program directly enumerates hook tableaux and compares their contents with
the mixed row–column inequalities in Hiep–Nguyen-Dang,
[arXiv:2507.22528v3](https://arxiv.org/abs/2507.22528v3), Theorem 3.1.
It does not use the network or partition-splitting proof. It checks partition
sizes 0 through 7 and both alphabet sizes independently from 0 through 3:
52,377 content checks over 676 shape–alphabet inputs. The adjacent JSON file
records the completed output. Only Python's standard library is needed.

## Cubic-trinomial rational certificates

Run:

    python literature/reviews/2026-12-09-methods/check_cubic_trinomial_certificates.py

This program reconstructs the Legendre-recurrence connection in rational
coordinates and checks both entries of the certificate pair, (49) and (50), on
both curves in Nguyen-Dang,
[Hexagon:2610.00644v1](https://hexagonmath.org/2610.00644v1), Appendix A.
Each row has four components, giving 16 exact identities over Q(a).
The stored JSON records zero residuals. SymPy is required; the completed check
used SymPy 1.14.0 and python-flint 0.9.0 for exact rational arithmetic.

The test does not certify analytic continuation, endpoint asymptotics or
historical novelty. Those questions are treated separately in the review.
The two nonzero transverse identities receive result-level credit; the review
does not add a separate method card because of the earlier satellite and
holonomic-factor constructions.
