# Exact diagnostics for the sparse and Stern families

Run from any directory:

```bash
python scripts/uniform_families/sparse/replay.py
```

The runner verifies the hashes of the preserved programs, copies them into a temporary directory, executes them, and compares each JSON result with the original recovered output. The periodic Stern and quadratic-trace programs use only the Python standard library. The integer quartic/octic program requires SymPy.

## What is checked

| Program | Exact checks | Scope |
|---|---|---|
| `verify_periodic_stern.py` | 26 word matrices; 312 transfer identities; 166 product and square-composition identities; 3 Rabin irreducibility certificates | Binary words of lengths at most four, selected finite repetition counts and trace orders |
| `verify_quadratic_trace_lucas.py` | 1,670 trace-norm, involution, exceptional-factor, Lucas, companion, Stern, and cubic-boundary checks | The explicit finite ranges written in the preserved source |
| `verify_integer_quartic_octic.py` | 1,001 quartic and 1,001 octic factorizations and products | `H_a=(X²+1)²−aX³` and `K_a=H_a(X²)`, for `−500≤a≤500` |

The third program checks the one-parameter quartic slice and its square composition. It does **not** sweep the full two-integer family `Q_(a,t)=X⁴−tX³+aX²+1`.

These diagnostics support exact identities and the specified finite examples. The unbounded irreducibility and complete factorization results depend on the norm arguments, relative-field arguments, and algebraic identities given in the proof chapters. A finite sweep is not used as a proof for every parameter.

The three source programs and their expected JSON files are unchanged copies from the recovered round-two archive. Their SHA-256 hashes and archive provenance are recorded in `provenance.json`. `replay-results.json` is the result of the current replay.
