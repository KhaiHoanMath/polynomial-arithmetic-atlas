# Euler, Stern, Rudin–Shapiro and combinatorial polynomial checks

All replay programs use Python 3.10 or later with its standard library. Run them from this directory. The complete finite computation has 538 indexed rows, comprising 331 Euler/Touchard/Stern/Narayana rows, 198 Fubini/Stern/falling-factorial rows, and 9 Rudin–Shapiro levels. A row can certify an irreducible quotient and its full group, a paired quotient and all independent flips, or a stated exceptional case. The three included logs give the independently replayed counts and primes.

```sh
python3 atlas4_euler_verify.py atlas4_eulercert_*.csv
python3 atlas4_seq_verify.py atlas4_seqcert_Fubini.csv atlas4_seqcert_SternMinus3.csv atlas4_seqcert_StirlingPlus.csv atlas4_seqcert_StirlingMinus.csv
python3 atlas4_rudin_verify.py atlas4_seqcert_Rudin.csv atlas4_rudin_shapes.json
```

For the first two commands, the verifiers reconstruct polynomial coefficients from definitions independently of the original FLINT witness search. They compute the gcd with $X^{p^j}-X$ to certify factor degrees. The third command computes the same finite-field checks with faster polynomial division and uses the binary coefficient formula for the Rudin–Shapiro sequence. It validates the entire claimed modular factor degrees, including the 1023-degree case. All these checks use exact integer and prime-field arithmetic. The group-theoretic implications are proved in the notes.

The files use prefix `atlas4_eulercert` for residual Euler, Narayana A/B, Stern at $2^k+1$ and Touchard families. Their witnesses occur in columns `transitive`, `two_transitive`, `transposition` and (for paired roots) `flip`. The `atlas4_seqcert` files abbreviate these columns as `cyc`, `twotrans`, `transp` and `flip`. A blank denotes a condition not required in that degree or handled by an exceptional-case proof. For Rudin levels, `n` is the recursion depth and `degree` is the residual rational degree. Odd levels have one known rational root.

## Proofs

* **atlas4_touchard_two.md** gives every mod-two factor degree and splitting field, a rational irreducibility criterion and the discriminant modulo eight for every Touchard polynomial.
* **atlas4_euler.md** gives the source review, Euler prime criteria, finite-field congruences, Stern factorization at $2^k+1$ and Jacobsthal indices, Touchard prime-power reductions, variable-level falling-factorial monodromy, exceptional degree-six Schur group, and q-combinatorial factorizations.
* **atlas4_stern_plus_group.md** proves alternating containment at every Stern index $2^k+1$, gives an integer square test for the exact group and identifies six full-symmetric congruence classes modulo eight.
* **atlas4_stern_proof.md** proves the full symmetric group at every Stern index $2^k-3$ using dyadic differents and odd inertia. The finite SternMinus3 certificates independently check initial cases.
* **atlas4_rudin_newton.md** gives all Newton polygons at two for Rudin–Shapiro, the level-three wreath group, and the finite symmetric-group witnesses.
* **atlas4_graph_monodromy.md** gives the even-dimensional determinant obstruction for random hopping, two numerical examples, and the exact generic group of each connected bipartite graph with independent symmetric edge variables.
* **atlas4_random_notes.md** sets out the probabilistic hypotheses, arithmetic fields, 2026 source claims, and deterministic Littlewood calculation.

## Stern all-degree decision and finite sweep

The additional Stern congruence sweep checks 999,997 exponents and is separate from the 538 CSV rows. Use `--index k` in the first command below for an individual index. The second command searches for nonsquare discriminant witnesses in odd prime fields, and the third checks the sweep with an independent quadratic power-sum formula.

```sh
python3 atlas4_stern_group.py --index 125 --branch plus
python3 atlas4_stern_group.py --verify-through 1000000 --prime-limit 251
python3 atlas4_stern_sweep_verify.py 1000000
```

The complete Touchard factor-degree and sign formulas have a second finite-field check using binary polynomial arithmetic.

```sh
python3 atlas4_touchard_verify.py 512
```
