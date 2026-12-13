# Verification record and executable classifications

## What the calculations establish

The proofs have two distinct uses of computation. The arithmetic monodromy arguments reduce an infinite family to a finite, explicitly bounded range. For that finite bridge, the accompanying certificates record exact finite-field factorizations or Frobenius gcd data. The verifiers check the defining integer polynomial, the primality of the witness prime, squarefreeness, the factor degrees, and the group-theoretic witness specified by the proof. Where factors are supplied, irreducibility is checked by Rabin's criterion using polynomial arithmetic modulo the witness prime. These are exact proof certificates.

The Carlitz identities, finite permutation examples, conductor tests, and small-degree symbolic Galois calculations have a different role: they check formulas and boundary cases. The uniform Carlitz proofs use rational parametrizations, critical values, valuations, and Kummer theory; they do not extrapolate the group from a finite set of specializations.

The finite bridge for the odd-partner Jones theorem was rechecked from the earlier source rather than being accepted from its status label. The standard-library replay verified every supplied factor. The small-field input for the Perron theorem uses published complete enumerations. The source bundle includes the retrieved primary tables and an exact checker for every numerical inequality used here; it does not claim to rerun the original exhaustive number-field enumeration.

The odd-thickness cycle and prime-power logarithmic-Taylor theorems use uniform ramification and valuation arguments. Neither depends on a finite computational bridge. In the logarithmic-Taylor argument, the exceptional prime eleven is treated for every exponent, including valuations in ramified cyclotomic extensions.

## Completed checks

| Proof or formula | Exact verification completed |
|---|---|
| Uniform-matroid Tutte theorem | 190 parameter pairs for both differential identities and the hyperbola identity; 45 squarefree discriminants with the asserted degree; the proof is uniform |
| Perron coefficients \(3,4,5\) | 588 signed polynomial cases through degree 50; 3,190 modular irreducible factors |
| Perron coefficient \(8\) | 396 signed polynomial cases through degree 100; 2,276 modular irreducible factors; exact seven-coefficient obstruction tree and rational cutoff inequalities |
| Jones winding five, even partners | All 86 admissible degrees through 217; 342 modular irreducible factors |
| Jones winding five, odd partners | All 398 seed indices from 3 through 400; 1,852 modular irreducible factors; largest witness prime 151 |
| Seven prime-leading families | 3,254 finite witnesses; all rational discriminant-cutoff comparisons; 693 critical-cubic and resultant identities |
| Standalone Stern offset eleven | 299 resultant identities and all stated congruences through index 300; ten independent small group checks |
| Carlitz index three | Eight symbolic identities; 1,596 signed primitive critical-value pairs; 1,104 parameter-degree checks |
| Carlitz index four residual | Seven symbolic identities; 400 finite permutation closure, order, and annihilator checks |
| Full Carlitz index four | 3,600 native residual order comparisons; 128 full native permutation-image comparisons; 4,096 linear-congruence tests against brute force |
| Executable arithmetic classifier | 50,000 conductor-containment checks; 700 prime-leading discriminants; Jones discriminants through partner 200; independent small Perron groups and Carlitz boundary cases |
| Independent prime-leading selector | 24,000 conductor tests; 1,140 parameter tuples and 14,926 character evaluations compared with the main implementation |

For the prime-leading proof the witness counts, by \(p=3,5,7,11,13,17,19\), are respectively
\[
169,\quad169,\quad169,\quad191,\quad374,\quad647,\quad1535.
\]
These cover every \(n\) from 2 through the respective cutoffs
\[
170,\quad170,\quad170,\quad192,\quad375,\quad648,\quad1536.
\]
No assumption of the generalized Riemann hypothesis is used. The discriminant inequalities are unconditional, and the report identifies which published tables supply the small-degree field exclusions.

## Using the source bundle

The bundle has a one-file TeX source, the component proofs, the catalogue audit, certificate data, exact verifiers, and executable group selectors. The tested environment is Python 3.12 with SymPy 1.14.0 and python-flint 0.9.0. The finite factor replays for Perron and Jones use the Python standard library. The prime-leading replay uses FLINT polynomial arithmetic but does not call a polynomial factorization routine to verify its witnesses.

After extracting the bundle, the following commands run the classifier:

```text
python programs/classify_groups.py tutte --r 3 --N 4 --u 2 --v 2
python programs/classify_groups.py perron --n 100 --a 8 --b -1
python programs/classify_groups.py jones5 --b 22
python programs/classify_groups.py prime-leading --n 101 --p 19 --u 6
python programs/classify_groups.py carlitz3 --A 6 --B 1 --C 2 --D 1
python programs/classify_groups.py carlitz4 --a 10 --b 0 --c -6 --d 1
python programs/classify_groups.py carlitz4 --a 10 --b 0 --c -6 --d 1 --raw
```

The Carlitz-three command uses the model
\[
1+2X^AQ^B+2X^CQ^D+X^{A+C}Q^{B+D}.
\]
For the original substitution \(T=X^\alpha Q^\beta\), \(q=X^\gamma Q^\delta\), enter
\[
(A,B,C,D)=(\alpha+\gamma,\beta+\delta,\alpha+2\gamma,\beta+2\delta).
\]
The Carlitz-four command uses the original \((a,b,c,d)\) substitution directly. Its `--raw` option includes the binomial companion and computes the exact joint field.

The prime-leading command defaults to cyclotomic modulus \(M=u\), the splitting field of the residual power substitution alone. To include the forced factor \(X^u+1\) when \(n\) is even, pass `--modulus` equal to \(2u\). The output gives the permutation conditions, the quadratic characters actually needed, the exact order, and the seed discriminant. Large discriminants are abbreviated in the printed output once they exceed 12,000 binary digits; the square test itself still uses the full exact integer.

The catalogue audit is a self-contained HTML file with searchable mathematical scopes and filters for the old status, irreducibility scope, and the records advanced here. The corresponding CSV and JSON preserve every extracted field. The audit is tied to the stated repository snapshot and is not presented as an independent reproof of the other catalogue results.

## Reproducing the proofs and checks

The root `README.md` gives the exact verification commands and dependency versions. The one-file `Galois_groups_III.tex` compiles with Tectonic or a current XeLaTeX installation with the listed fonts. All references are included in that source; no external bibliography database is required. The SHA-256 manifest identifies every bundled proof, certificate, and program.

These deliverables are research proofs with exact computational certificates. They are not Lean formalizations. The unresolved family scopes listed in the opening chapter and in the full audit remain unresolved by this report.
