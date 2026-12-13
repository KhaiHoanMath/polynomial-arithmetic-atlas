# Exact checks for the omitted-family review

Run from the repository root with Python 3 and SymPy:

```sh
python scripts/omitted_families/run_checks.py
```

The same replay is included in the validation and publication workflows.
Each script checks explicit finite identities or examples; none infers a
theorem about an infinite parameter range from sampled data. The full proofs
and their source dependencies are in
[`content/named-updates/2026-12-13-omitted-families`](../../content/named-updates/2026-12-13-omitted-families/).
The [review](../../literature/reviews/2026-12-13-omitted-families.md) distinguishes
new catalogue scopes, published inputs, existing-family refinements and the
remaining Daubechies group question.

| Script | Exact scope |
| --- | --- |
| `check_omitted_elimination_examples.py` | 450 assertions: hyperdeterminant quartic, 28 circuit trinomials, 36 sparse binomial resultants, four Moore formats, six nonzero levels, and the order-eight arithmetic group over F₂ at q=4. |
| `check_daubechies_prime_degree_examples.py` | 130 exact assertions: shifted Newton coefficients, prime-degree base cases, the degree-five finite-field certificate, and a non-coprime two-cycle warning. |
| `verify_analysis_dynamics.py` | 17 beta cases, 13 Daubechies identities, eight Pell solutions, figure-eight identities, 13 torus root actions, and six finite Mahler products. |
| `verify_combinatorics_omissions.py` | 75 graphs, 225 Potts identities, 46 nonzero edge-cover factorizations, 114 face systems, 729 zero-Ising contractions, and five discriminant identities, including the tetrahedral zero-Ising example. |
| `verify_beta_audit.py` | Six discriminants, six product discriminants, 81 cycle-group orders, 1,521 squareclass cases and 18 sign-constraint rank checks. |
| `check_semaev_hafnians.py` | Generic Semaev discriminant, explicit irreducible V₄ quartic and radical norm, every graph on four vertices for perfect-matching factors, and the normalized order-four hyperpfaffian on eight vertices. |
| `verify_rational_torus_thue_audit.py` | Independent torus action kernels and factor orbits for 576 parameter pairs; 180 rational and 720 positive-characteristic Mahler multiplicity identities. |

The adjacent JSON reports retain the checked finite cases and outputs. A
successful replay is exact symbolic/combinatorial verification of those inputs;
it is not Lean formalization or external peer review.
