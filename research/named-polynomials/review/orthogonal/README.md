# Orthogonal-polynomial certificates

The proof notes treat the infinite families. The CSV files record exact checks of the stated rational specializations, with one row per case.

| Files | Cases |
|---|---:|
| LommelHalf, LommelOne, LommelThreeHalves | 350 indices at each of three fixed orders |
| Bateman, BatemanZ | 350 indices in each of the two classical Bateman families |
| BorosMoll, CesaroOne, Secant, Sylvester, TypeB | 350 indices in each family |
| TypeRI | 350 indices at q = 2, c = 3 |
| ABC | 3,428 coprime triples with 3 ≤ a = b + c ≤ 150, counted up to interchanging b and c |

The 7,278 rows include constant or linear residuals. W, S and A mean the full signed, symmetric and alternating permutation group, respectively. For W the degree column counts the pairs. For S and A it counts the roots. PGL2(5) denotes the degree-six projective action. A unit is a constant residual. The files for order-one Cesàro and abc overlap where their definitions coincide.

Run the following commands in this directory with Python assertions enabled, python-flint 0.9.0 and SymPy 1.14.0.

    python certify.py verify Bateman.csv BatemanZ.csv BorosMoll.csv CesaroOne.csv LommelHalf.csv LommelOne.csv LommelThreeHalves.csv Secant.csv Sylvester.csv TypeB.csv
    python type_ri.py verify TypeRI.csv
    python abc_cases.py verify ABC.csv
    python polynomial_checks.py

The first three commands refactor at the recorded good primes and replay the permutation-group criteria in the final section of the proof notes. The last recomputes all four cyclotomic exclusions for the basic Bateman proof, verifies the small fixed-sum Jacobi cases and checks independent recurrences, discriminants and complete ranges. The two sextics are resolved by SymPy’s exact degree-six Galois algorithm. The auxiliary prime-interval check uses an Eratosthenes sieve.

The new index entries are in rows.json. The existing entry IDs and their strengthened group text are in updates.json. Their geometric groups use the earlier arithmetic groups and limits from the Askey chapter together with the new arguments in proofs.md.
