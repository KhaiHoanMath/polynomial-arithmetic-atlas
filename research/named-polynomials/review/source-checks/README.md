# Verification for binomial sections and prime-character Fekete polynomials

The proof chapters give the reductions. The scripts below perform integer and finite-field arithmetic on their exact parameters. The review used PARI/GP 2.17.2 and python-flint 0.9.0. The second sextic replay requires only Python 3.11 or newer. Run these commands from this directory with PARI/GP on the executable search path and python-flint installed.

```sh
python low_degree_thue.py
gp -q -f quintic_disc.gp
gp -q -f sextic_exceptional.gp
python sextic_thue.py
python sextic_pell.py --prime-bound 263
python sextic_replay.py
python fekete_replay.py
python fekete_signs.py
python fekete_trace_replay.py --workers 2
```

- The low-degree program regenerates the 19 quartic and 62 quintic auxiliary cubic equations, checks their complete PARI solution sets against the stored records, and refactors every exceptional reduction.
- The GP program computes the two resultants and irreducibility tests and solves each of the 64 quartic Thue equations with unconditional certification. Its two final lines for the Pell variable give 3 and 7 in absolute value.
- The sextic Thue program rebuilds coefficient pairs, residue sieves and 180 equations and checks all thirteen five-cycle witnesses. Both Thue programs accept an explicit path with `--gp`.
- The first sextic Pell program reproduces the finite-field sieve for all sixteen integer recurrences, with an assertion on the surviving indices in its default interval. The standard-library replay recomputes the prime periods, factor shapes, eliminations and four covers of infinite sequences from the saved output.
- The first Fekete program checks the four-prime certificates in the original table, including the replacement for the omitted prime 277. The signs program reconstructs the residual and trace polynomials and verifies the two discriminant characters for each of 248 primes below 1600.
- The trace replay uses the JSON file’s stated inclusive bound. It checks every reduction, the intersection of possible rational factor degrees, the long prime cycle, both discriminant characters, and direct evaluations relating the trace and reciprocal polynomial. The earlier four-prime table covers the smaller degrees where the prime-cycle criterion need not apply.
