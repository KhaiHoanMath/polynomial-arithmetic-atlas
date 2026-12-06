# Exact arithmetic for principal Fekete and necklace polynomials

Tested with Python 3, SymPy 1.14.0 and python-flint 0.9.0. Install these with `python -m pip install sympy==1.14.0 python-flint==0.9.0`. From this directory, run the following commands with assertions enabled. The SHA-256 manifest can be checked with `sha256sum -c SHA256SUMS`.

```sh
python fekete_squarefree.py
python fekete_groups.py
python fekete_whole.py
python necklace6_fixed.py
python necklace6.py
python necklace6_whole.py --verify 768 necklace6_whole.json
python necklace2q_fixed.py
python necklace2q.py verify 5 127 necklace10_p127.json
python necklace2q.py verify 7 127 necklace14_p127.json
python necklace2q.py verify 11 127 necklace22_p127.json
python yv_local.py --check 50 30
```

The scripts reconstruct all defining polynomials, verify arithmetic in the indicated base rings, and check interval coverage in the machine-readable certificates. No external mathematical service is required. The resultant at $q=11$ and the 194 larger Fekete traces require more time than the small examples. For a shorter first run use `python fekete_squarefree.py 7`, `python fekete_groups.py fekete_groups.json 10001 10001`, and `python necklace6.py necklace6.json 19`. The Fekete primes range can be divided among processes using the optional lower and upper conductor arguments.

## Scope and files

| Files | Mathematical content |
|---|---|
| `fekete_necklace_notes.md`, `atlas_rows.json` | Fekete definitions and trace/group reductions, labeled provenance of manuscript claims, whole-polynomial cases, and atlas entries |
| `fekete_squarefree.py`, `fekete_squarefree_expected.txt` | Uniform squarefreeness for all $p>q$, for each prime $3\le q\le23$. Exact discriminant factorizations, recursive primality proofs, and 38 lifts are checked. |
| `fekete_groups.py`, `fekete_groups.json`, `modular_group.py` | Every odd squarefree semiprime strictly above 10,000 and at most 11,000. 732 good-prime factorizations across 194 conductors prove all 194 folded groups symmetric, 124 even-flip residual groups, and 70 full signed residual groups. Published verification below 10,000 is attributed to CMNT. |
| `fekete_whole.py`, `fekete_whole.json` | One additional quadratic-intersection certificate per radical, for all 2,126 odd squarefree semiprimes through 11,000. These give exact whole groups for every $N=p^i q^j$ with any of these radicals and arbitrary positive exponents. |
| `necklace6_proof.md`, `necklace6_fixed.py` | Strong irreducibility at every radical $6p$, $p\ge5$, and every power substitution. The fixed integer eliminant and both power sums are checked. |
| `necklace6.py`, `necklace6.json`, `necklace6_whole.py`, `necklace6_whole.json` | Residual symmetric groups and exact whole-polynomial groups at the 133 primes $5\le p\le768$, including noncube certificates needed by the all-prime proof. |
| `necklace2q_proof.md`, `necklace2q_fixed.py`, `necklace2q.py`, `necklace10_p127.json`, `necklace14_p127.json`, `necklace22_p127.json` | Strong irreducibility at $2qp$ for every $p>q$ and $q=5,7,11$. Exact groups of whole and residual polynomials at every prime $q<p\le127$ within each family. |
| `necklace_uniform.md` | Proof for arbitrary two odd primes $p>q\ge5$, $p>64q$, and a recursively extensible sufficient criterion with any prescribed number of distinct prime factors at least two |
| `taylor_classes.md` | Associated Taylor-section proof giving every-degree rational-twist classification in terms of two discriminant square classes |
| `yv_local.md`, `yv_local.py` | Associated Yablonskii–Vorob’ev proof giving complete folded factor degrees at 2 and cyclic local Galois group. The replay compares all point counts through extension degree 30 and every actual factor degree at indices through 50. |
| `source_checks.json` | HTTP responses for the public literature links in the atlas rows |

The universal principal-Fekete irreducibility and group conjectures, the all-index necklace residual irreducibility conjecture, and the all-prime arithmetic group conjectures in the listed three-prime necklace families remain open. Externally supplied manuscript statements are marked as claims where public verification was unavailable.
