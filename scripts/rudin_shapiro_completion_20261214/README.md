# Rudin–Shapiro: exact diagnostics and reproducible proof editions

The all-level rational factorization proof is symbolic. These scripts check its polynomial identities and short boundary cases using exact arithmetic.

## Run

~~~sh
python -m pip install -r scripts/rudin_shapiro_completion_20261214/requirements.txt
python -B scripts/rudin_shapiro_completion_20261214/verify_all.py
python -B scripts/rudin_shapiro_completion_20261214/render_sources.py --check
~~~

The renderer uses the repository's pinned Pandoc 3.1.11.1. The mathematical diagnostics use Python 3.12 and python-flint 0.9.0; the phase checker itself uses only the standard library. Optimized Python mode is rejected because it would disable assertions.

## Exact scope

- **check_phase_rigidity.py:** every normalized sign polynomial at lengths 1, 2, 4, 8, and 16, for both the sign-product and autocorrelation identities; all 511 relevant local binary blocks through length 4096, including zero-extended endpoints; 278 arbitrary half-length expansions; the binary and signed reversal identities through level 10.
- **verify_rudin_newton.py:** complete integer shifted Newton hulls for P and its reciprocal projection at levels 2 through 12; the symbolic vertex formulas, recurrence signs and exponents, simple forced roots, and exact rational root-valuation intersections.
- **verify_all.py:** replays those computations and compares every reported value with the committed deterministic reports.
- **render_sources.py:** assembles the complete manuscript, creates its LaTeX and web editions, compares all mathematical expressions in order, and records source hashes. It does not select excerpts.

The infinite argument is in the complete manuscript at literature/manuscripts/2026-12-14-rudin-shapiro-completion/. No finite computation substitutes for an unbounded induction or for the four-equation rigidity argument. The scripts are not a Lean formalization.

## Every input exponent

verify_binary_rigidity.py independently replays the finite binary factorizations and irreducibility checks with bit arithmetic, then enumerates every reciprocal allocation in 54 cases. The deterministic binary_rigidity_checks.json records 232,510 allocations and 88 characteristic-zero composition factorizations, with no skipped cases. verify_all.py reproduces and compares that report. These checks are diagnostics of the fully symbolic support theorem.
