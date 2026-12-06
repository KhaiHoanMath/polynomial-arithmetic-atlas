# Arithmetic certificates for the special-polynomial supplement

The scripts run locally on Python 3.11 or later. Install the two dependencies and choose an individual section or run all sections.

```sh
python -m pip install -r requirements.txt
python verify_special.py small elliptic
python verify_special.py painleve4
python verify_special.py gutkin gegenbauer
python verify_special.py yv
python verify_special.py meixner
```

With no arguments the driver verifies all seven sections. The largest tables require sustained CPU time. The small calculations and the Painlevé IV rectangle usually finish first. The adjacent `atlas4_special.md` explains the group criteria, exceptional cases and the difference between finite certificates and all-index theorems.

| Data | Scope |
|---|---|
| `atlas4_yv100.json` | Yablonskii–Vorob'ev polynomials, indices 3–100. The index-2 cubic appears in the written proof. |
| `atlas4_gut1000.json` | Gutkin polynomials, every index 4–1000 including the exceptional index 10. |
| `atlas4_gegen998.json` | Gegenbauer polynomials of parameter two for every degree 2–998, supplementing the trace-group proofs in the Gutkin file. |
| `atlas4_meix300.csv` | Both half-parameter Meixner families through 300, including the exceptional quartic. |
| `atlas4_meix1000b1.json`, `atlas4_meix1000b2.json` | Jordan certificates through 1000. The driver checks that these data and the preceding CSV cover every nonconstant nonlinear residual. |
| `atlas4_pivgroup12.json` | The 144 generalized Hermite and 169 generalized Okamoto polynomials in the stated rectangles. |

For a squarefree reduction, a factor-degree list gives the cycle lengths of Frobenius. The programs compute from the defining polynomials over the integers. One verifier recovers degrees from successive finite-field gcds with Frobenius powers. The faster verifier checks the product of modular factors and proves each factor irreducible with Rabin’s test using modular composition. The cubic or quartic lifting certificates also evaluate residue-field characters on the norm of each individual factor. No numeric approximation to a root or Galois-group heuristic enters these checks.

In the Painlevé IV file, `zero` is the removed multiplicity and `e` is the power in the remaining composition. The pair or quartet degree is `d`. A square trace discriminant registers as `A` and a nonsquare one as `S`; the `exception` field overrides that label for the two degree-six projective groups. A kernel recorded as `even` satisfies sum of rotations modulo two equal to `sg` times permutation parity plus `chi` times complex conjugation of the primitive fourth root of unity. The trace-field intersection with the fourth cyclotomic field is specified in the proof and is detected directly by the discriminant class. Zero-degree cases have no remaining roots.

The rational function-field proofs for all qualifying degrees, including Meixner, Charlier and Adler–Moser, appear in the corresponding sections of the proof document. The Yablonskii–Vorob’ev full-group certificates are unconditional only at indices 2–100. The factor correspondence, dyadic elliptic identity, discriminant character and implication from a folded symmetric group have all-index proofs.

The programs grouped by family include the search modes used to assemble the tables. Replaying the stored witnesses only requires `verify_special.py` and its neighboring Python files. Each routine reads local data and performs exact arithmetic.
